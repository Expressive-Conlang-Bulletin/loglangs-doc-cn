"""Inspect and provision GitHub settings using an administrator's token."""
import argparse
import json
import os
import subprocess
import sys

from review import (ACTIONS_APP, COMMUNITY, EMPTY, ENVIRONMENT, QUEUE_POLICY, STATE, STATUS,
                    GitHub, HTTPFailure, Stop, encode, oid, settings)

APPROVAL = {"type": "pull_request", "parameters": {
    "dismiss_stale_reviews_on_push": False, "require_code_owner_review": False,
    "require_last_push_approval": False, "required_approving_review_count": 0,
    "required_review_thread_resolution": False, "allowed_merge_methods": ["merge"],
}}
HISTORY = [{"type": "deletion"}, {"type": "non_fast_forward"}]
ADMIN_PR = [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}]


def rulesets():
    official = ["~DEFAULT_BRANCH", "refs/heads/main", "refs/heads/master"]
    def rule(name, branches, rules, bypass=()):
        return {
            "name": "Community review / " + name,
            "target": "branch", "enforcement": "active",
            "conditions": {"ref_name": {"include": branches, "exclude": []}},
            "rules": rules, "bypass_actors": list(bypass),
        }

    return [
        rule("history", [*official, f"refs/heads/{COMMUNITY}", f"refs/heads/{STATE}"], HISTORY),
        rule("official access", official, [{"type": "update", "parameters": {"update_allows_fetch_and_merge": False}},
                                          APPROVAL], ADMIN_PR),
        rule("queue", [f"refs/heads/{COMMUNITY}"], [
            APPROVAL,
            {"type": "merge_queue", "parameters": QUEUE_POLICY},
            {"type": "required_status_checks", "parameters": {
                "strict_required_status_checks_policy": False,
                "do_not_enforce_on_create": False,
                "required_status_checks": [{"context": STATUS, "integration_id": ACTIONS_APP}],
            }},
        ], ADMIN_PR),
    ]


def admin_token():
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        return token
    try:
        result = subprocess.run(["gh", "auth", "token", "--hostname", "github.com"],
                                capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        raise Stop("Authenticate the GitHub CLI as a repository admin, or supply GH_TOKEN securely.") from None
    return result.stdout.strip()


def audit(gh, repo, policy):
    if not repo.get("permissions", {}).get("admin"):
        raise Stop("GitHub repository administration permission is required.")
    if repo["private"] or repo["owner"]["type"] != "Organization":
        raise Stop("This setup requires a public organization repository with GitHub merge queues.")
    if repo.get("has_pull_requests") is False or repo.get("pull_request_creation_policy") == "collaborators_only":
        raise Stop("Allow pull request creation by everyone before enabling community reviews.")
    if repo["default_branch"] not in ("main", "master") or repo.get("allow_merge_commit") is not True:
        raise Stop("Enable merge commits and keep main or master as the default branch.")
    if repo.get("has_pages") or gh.call("/hooks?per_page=1"):
        raise Stop("Audit the existing GitHub Pages or webhook configuration before applying settings.")
    enabled = gh.call("/actions/permissions")
    if enabled["enabled"] is not True:
        raise Stop("Enable GitHub Actions for this repository first.")
    for endpoint in ("secrets", "organization-secrets"):
        if gh.call(f"/actions/{endpoint}?per_page=1")["total_count"]:
            raise Stop("Repository-wide Actions secrets are available. Move credentials to branch-restricted environments.")
    workflows = gh.call("/actions/workflows?per_page=100")
    if workflows["total_count"] != len(workflows["workflows"]) or any(
        item["state"] == "active" and item["path"] not in policy["audited_workflows"]
        for item in workflows["workflows"]
    ):
        raise Stop("Audit the existing active workflows before enabling community merges.")


def equivalent(actual, expected):
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            return False
        # GitHub omits the entire update rule parameters on readback when
        # fork syncing is disabled, even if false was explicitly submitted.
        if actual.get("type") == "update" and "parameters" not in actual:
            actual = {**actual, "parameters": {"update_allows_fetch_and_merge": False}}
        return all(key in actual and equivalent(actual[key], value) for key, value in expected.items())
    if isinstance(expected, list):
        return isinstance(actual, list) and len(actual) == len(expected) and all(
            any(equivalent(candidate, item) for candidate in actual) for item in expected)
    return actual == expected


def reconcile(gh, apply):
    repo = gh.call()
    policy = settings()
    audit(gh, repo, policy)
    official = repo["default_branch"]
    gh.tip(COMMUNITY)
    environment_path = f"/environments/{ENVIRONMENT}"
    environments = gh.call("/environments?per_page=100")
    if environments["total_count"] != len(environments["environments"]):
        raise Stop("The environment inventory is incomplete.")
    if any(item["name"] != ENVIRONMENT for item in environments["environments"]):
        raise Stop("Review the existing deployment environments before applying settings.")

    environment = next(iter(environments["environments"]), None)
    branch_policy = {"protected_branches": False, "custom_branch_policies": True}
    if environment:
        if environment["deployment_branch_policy"] != branch_policy or any(
            rule["type"] != "branch_policy" for rule in environment["protection_rules"]
        ):
            raise Stop("Existing community-review environment differs from the expected protection.")
        branches = gh.call(environment_path + "/deployment-branch-policies")["branch_policies"]
        if branches and [(branch["type"], branch["name"]) for branch in branches] != [("branch", official)]:
            raise Stop("Existing community-review environment is restricted to different refs.")
    else:
        branches = []

    existing = gh.call("/rulesets?includes_parents=true&per_page=100")
    if len(existing) == 100:
        raise Stop("The ruleset inventory is incomplete.")
    pending = []
    for rule in rulesets():
        matches = [item for item in existing if item["name"] == rule["name"]]
        if not matches:
            pending.append(rule)
        elif len(matches) != 1 or matches[0]["source_type"] != "Repository" or not equivalent(
            gh.call(f"/rulesets/{int(matches[0]['id'])}"), rule
        ):
            raise Stop("An existing ruleset with a managed name differs. Inspect it in GitHub.")
    try:
        ledger = gh.tip(STATE)
    except HTTPFailure as exc:
        if exc.status != 404:
            raise
        ledger = None

    if ledger:
        gh.call(f"/contents/state.json?ref={ledger}")
    if not apply:
        print(json.dumps({"mode": "inspect", "official": official, "create_rulesets": pending,
                          "create_state": not ledger, "create_environment": not environment,
                          "restrict_environment_to": official, "other_existing_rulesets": [
                              item["name"] for item in existing if item["name"] not in
                              {rule["name"] for rule in rulesets()}]}, ensure_ascii=False, indent=2))
        return

    # All existing settings were read before any mutation. Never replace them.
    if not ledger:
        tree = gh.call("/git/trees", "POST", {"tree": [
            {"path": "state.json", "mode": "100644", "type": "blob", "content": encode(EMPTY).decode()}]})
        commit = gh.call("/git/commits", "POST", {"tree": oid(tree["sha"]), "parents": [],
                                                  "message": "Initialize community review quotas"})
        gh.call("/git/refs", "POST", {"ref": f"refs/heads/{STATE}", "sha": oid(commit["sha"])})
    for rule in pending:
        gh.call("/rulesets", "POST", rule)
    if not environment:
        gh.call(environment_path, "PUT", {"deployment_branch_policy": branch_policy})
    if not branches:
        gh.call(environment_path + "/deployment-branch-policies", "POST", {"name": official, "type": "branch"})
    mode_path = "/actions/variables/COMMUNITY_REVIEW_MODE"
    try:
        gh.call(mode_path)
    except HTTPFailure as exc:
        if exc.status != 404:
            raise
        gh.call("/actions/variables", "POST", {"name": "COMMUNITY_REVIEW_MODE", "value": "off"})
    print("GitHub settings applied. Verifying the rulesets, state branch and environment.")
    reconcile(gh, False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repository", help="OWNER/REPO on GitHub.com")
    parser.add_argument("--apply", action="store_true", help="create missing settings after inspection")
    args = parser.parse_args()
    try:
        reconcile(GitHub(args.repository, admin_token()), args.apply)
    except (Stop, KeyError, TypeError, ValueError) as exc:
        print(str(exc) if isinstance(exc, Stop) else "GitHub returned unexpected setup data.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
