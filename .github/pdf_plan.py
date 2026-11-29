"""Decide which trusted update or community merge needs PDFs."""
import json
import os
import re
import subprocess
from pathlib import Path

COMMUNITY = "community"
DEFAULT_BRANCHES = {"main", "master", "base"}
SOURCES = ":(glob)books/*/manuscript/**/*.md"
BOOK_FILE = re.compile(r"books/([a-z0-9][a-z0-9-]*)/manuscript/[^/]+\.md")
RELEASE_RECIPE = re.compile(r"release-([a-z0-9]+(?:-[a-z0-9]+)*)(?::.*)?")


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def sha(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Expected a complete commit ID.")
    return value


def checkout_plan(event_name, event, ref, current, repo, community_merge):
    official = event["repository"]["default_branch"]
    if official not in DEFAULT_BRANCHES:
        return None
    if event_name == "push" and event["ref"] == f"refs/heads/{official}" and not event.get("deleted"):
        if sha(event["after"]) != current:
            raise ValueError("The push and checkout point to different commits.")
        before = sha(event["before"])
        return (None if before == "0" * 40 else before), current, True
    if event_name == "pull_request":
        pr = event["pull_request"]
        if pr["head"]["repo"]["full_name"] == repo and pr["base"]["ref"] == official:
            return sha(pr["base"]["sha"]), current, False
    if event_name == "workflow_dispatch" and ref == f"refs/heads/{official}":
        number = event.get("inputs", {}).get("community_pr", "")
        if re.fullmatch(r"[1-9][0-9]{0,8}", number):
            target = sha(community_merge(repo, int(number)))
            subprocess.run(["git", "merge-base", "--is-ancestor", target, "refs/remotes/origin/community"],
                           check=True)
            return sha(git("rev-parse", target + "^1").strip()), target, False
    return None


def merged_community_commit(repo, number):
    owner, name = repo.split("/")
    query = """query($owner:String!, $name:String!, $number:Int!) {
      repository(owner:$owner, name:$name) {
        pullRequest(number:$number) { merged baseRefName mergeCommit { oid } }
      }
    }"""
    answer = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={query}", "-f", f"owner={owner}",
         "-f", f"name={name}", "-F", f"number={number}"], text=True)
    pr = json.loads(answer)["data"]["repository"]["pullRequest"]
    if not pr or not pr["merged"] or pr["baseRefName"] != COMMUNITY or not pr["mergeCommit"]:
        raise ValueError("The build request must refer to a merged community PR.")
    return pr["mergeCommit"]["oid"]


def release_recipe(message):
    subject = message.partition("\n")[0].removesuffix("\r")
    if subject.startswith("release:"):
        return "standard"
    match = RELEASE_RECIPE.fullmatch(subject)
    return match[1] if match else None


def plan(before, target, official_push):
    release = release_recipe(git("show", "-s", "--format=%B", target)) if official_push else None
    if release:
        recipes = json.loads(git("show", f"{target}:tools/layout/recipes.json"))
        if release not in recipes:
            raise ValueError(f"Unknown release recipe: {release}.")
    recipe = release or "standard"
    if before is None:
        source_changed = any(BOOK_FILE.fullmatch(path) for path in files_at(target))
    else:
        result = subprocess.run(["git", "diff", "--no-ext-diff", "--no-textconv", "--quiet", before, target, "--", SOURCES])
        if result.returncode not in (0, 1):
            result.check_returncode()
        source_changed = result.returncode == 1
    messages = git("log", "-z", "--format=%B", f"{before}..{target}" if before else target)
    rebuild = any(message.startswith("rebuild:") for message in messages.split("\0"))
    if not (release or source_changed or rebuild):
        return [], recipe
    books = sorted({match[1] for path in files_at(target) if (match := BOOK_FILE.fullmatch(path))})
    if not books:
        raise ValueError("The selected commit contains no books to build.")
    return books, recipe


def files_at(target):
    return git("ls-tree", "-r", "--name-only", "-z", target, "--", "books").split("\0")


def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    selection = checkout_plan(os.environ["GITHUB_EVENT_NAME"], event, os.environ["GITHUB_REF"],
                              sha(os.environ["GITHUB_SHA"]), os.environ["GITHUB_REPOSITORY"],
                              merged_community_commit)
    if selection is None:
        return
    before, target, official_push = selection
    books, recipe = plan(before, target, official_push)
    if books:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            suffix = "" if recipe == "standard" else f"-{recipe}"
            output.write(f"target={target}\nbooks={json.dumps(books)}\nrecipe={recipe}\nsuffix={suffix}\n")
        print(f"Building {len(books)} books from {target} with the {recipe} recipe.")
    else:
        print("No manuscript or build marker changed.")


if __name__ == "__main__":
    main()
