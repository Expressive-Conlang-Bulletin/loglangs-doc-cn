"""Build the Typst and LuaLaTeX editions from each book's Markdown."""
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from markdown_it.rules_block.table import escapedSplit

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "books"
DIST = ROOT / "dist"
LAYOUT = Path(__file__).resolve().parent
RECIPES = LAYOUT / "layout" / "recipes.json"
MARKDOWN = MarkdownIt("commonmark").enable(["table", "strikethrough"])
ANCHOR = re.compile(r'<a (?:id|name)="([a-zA-Z][\w.-]*)"></a>', re.ASCII)
COMMENT = re.compile(r"<!--(?:(?!-->).)*-->", re.DOTALL)
INLINE_TAGS = {"<sub>": "sub", "<sup>": "sup", '<span lang="und-fonipa">': "span"}
CONTENTS = "book-contents"


def fail(path: Path, line: int, message: str) -> None:
    raise ValueError(f"{path.relative_to(ROOT)}:{line}: {message}")


def check_table(path: Path, lines: list[str], start: int, end: int) -> None:
    def count(line: str) -> int:
        cells = escapedSplit(line.strip())
        return len(cells) - (not cells[0]) - (not cells[-1])

    lengths = [count(line) for line in lines[start:end]]
    for index, cells in enumerate(lengths, start + 1):
        if cells != lengths[0]:
            fail(path, index, f"表格有 {cells} 格，表头有 {lengths[0]} 格")


def read_source(path: Path) -> tuple[dict[str, int], list[int], list[tuple[int, str, bool]], str]:
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    anchors = {}
    headings = []
    references = []
    first_heading = ""
    start = end = 0
    for token in MARKDOWN.parse(source):
        if token.map:
            start, end = token.map
        if token.type == "table_open":
            check_table(path, lines, start, end)
        if token.type == "heading_open":
            headings.append(int(token.tag[1]))
        if token.type in {"html_block", "inline"}:
            html = token.content.strip()
            anchor = ANCHOR.fullmatch(html)
            if anchor:
                if anchor[1] in anchors:
                    fail(path, start + 1, f"重复的锚点：{anchor[1]}")
                anchors[anchor[1]] = start + 1
                continue
            if token.type == "html_block" and not COMMENT.fullmatch(html):
                fail(path, start + 1, f"未注册的块级 HTML：{html.splitlines()[0]}")
        if token.type != "inline":
            continue
        if headings and not first_heading:
            first_heading = token.content
        tags = []
        for inline in token.children or []:
            if inline.type in {"link_open", "image"}:
                image = inline.type == "image"
                target = inline.attrGet("src" if image else "href")
                references.append((start + 1, target, image))
            if inline.type != "html_inline":
                continue
            tag = inline.content
            if tag in INLINE_TAGS:
                tags.append(INLINE_TAGS[tag])
            elif tags and tag == f"</{tags[-1]}>":
                tags.pop()
            elif not COMMENT.fullmatch(tag):
                fail(path, start + 1, f"未注册或未配对的行内 HTML：{tag}")
        if tags:
            fail(path, start + 1, f"未闭合的 <{tags[-1]}>")
    return anchors, headings, references, first_heading


def describe_book(book: Path) -> dict:
    files = sorted((book / "manuscript").glob("*.md"))
    if not files:
        raise ValueError(f"{book.name}: 找不到 Markdown 源稿")

    parsed = {path: read_source(path) for path in files}
    first_levels, title = parsed[files[0]][1], parsed[files[0]][3]
    if not first_levels or first_levels[0] != 1:
        fail(files[0], 1, "卷首需要一级标题")
    chapter_ids = {path: f"chapter-{path.stem}" for path in files}
    used = {CONTENTS, *chapter_ids.values()}
    for path, (ids, _, _, _) in parsed.items():
        for anchor, line in ids.items():
            if anchor in used:
                fail(path, line, f"重复或保留的锚点：{anchor}")
            used.add(anchor)

    links = {}
    images = {}
    levels = []
    for path, (_, headings, references, _) in parsed.items():
        if path != files[0]:
            levels.extend(headings)
        for line, target, image in references:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                if image:
                    fail(path, line, f"插图需要使用书内的相对路径：{target}")
                continue

            dest = (path.parent / unquote(url.path)).resolve() if url.path else path
            fragment = unquote(url.fragment)
            if image:
                figures = book / "figures"
                if not dest.is_file() or not dest.is_relative_to(figures):
                    fail(path, line, f"插图路径无效：{target}")
                images[target] = dest.relative_to(book).as_posix()
            elif dest == book / "README.md" and not fragment:
                links[target] = CONTENTS
            elif dest in parsed and (not fragment or fragment in parsed[dest][0]):
                links[target] = fragment or chapter_ids[dest]
            else:
                fail(path, line, f"找不到书内链接目标：{target}")

    return {
        "title": title,
        "body_shift": 1 - min(levels, default=1),
        "chapters": [
            {"file": path.relative_to(book).as_posix(), "id": chapter_ids[path]}
            for path in files
        ],
        "links": links,
        "images": images,
    }


def tex_literal(value: str) -> str:
    return re.sub(r"[^a-zA-Z0-9./_-]", lambda ch: rf"\BookChar{{{ord(ch[0])}}}", value)


def latex_driver(book: dict, images: dict[str, str]) -> Iterator[str]:
    recipe = book["recipe"]
    yield "% 此文件由 tools/build.py 生成。"
    yield r"\documentclass[UTF8,fontset=ubuntu,a4paper,12pt]{ctexart}"
    if recipe["body_pt"] != 12:
        yield rf"\usepackage[fontsize={recipe['body_pt']}pt,parindent=2\ccwd]{{fontsize}}"
    yield r"\input{layout.tex}"
    margin = recipe["margin"]
    unit = "mm" if margin["unit"] == "mm" else "bp"
    geometry = [f"hmargin={margin['x']}{unit}", f"vmargin={margin['y']}{unit}"]
    if "footer_skip_pt" in recipe:
        geometry.append(f"footskip={recipe['footer_skip_pt']}bp")
    yield rf"\geometry{{{','.join(geometry)}}}"
    for url, label in book["links"].items():
        yield rf"\BookLinkTarget{{{tex_literal(url)}}}{{{label}}}"
    for url, image in images.items():
        yield rf"\BookImageTarget{{{tex_literal(url)}}}{{{tex_literal(image)}}}"
    yield r"\begin{document}"
    front, *chapters = book["chapters"]
    yield rf"\BookFront{{{front['id']}}}{{{tex_literal(front['file'])}}}"
    yield rf"\BookContents{{{CONTENTS}}}"
    for chapter in chapters:
        yield rf"\BookChapter{{{chapter['id']}}}{{{book['body_shift']}}}{{{tex_literal(chapter['file'])}}}"
    yield r"\end{document}"


def run(command: list[str], cwd: Path, env: dict[str, str]) -> None:
    try:
        subprocess.run(command, cwd=cwd, env=env, check=True)
    except FileNotFoundError as exc:
        raise ValueError(f"缺少构建工具：{command[0]}") from exc


def compile_latex(slug: str, staging: Path, env: dict[str, str]) -> None:
    job = f"{slug}-latex"
    aux_files = [staging / f"{job}.{ext}" for ext in ("aux", "toc", "out")]
    previous = None
    for _ in range(5):
        try:
            run(["lualatex", "-no-shell-escape", "-interaction=batchmode",
                 "-halt-on-error", f"-jobname={job}", f"{slug}.tex"], staging, env)
        except subprocess.CalledProcessError:
            log = staging / f"{job}.log"
            if log.exists():
                print("\n".join(log.read_text(errors="replace").splitlines()[-35:]))
            raise
        state = tuple(path.read_bytes() for path in aux_files if path.exists())
        if state == previous:
            return
        previous = state
    raise ValueError(f"{slug}：LaTeX 的目录和书签在五次编译后仍有变化")


def build(book: Path, description: dict, output: Path, env: dict[str, str]) -> None:
    print(f"排版 {book.name}", flush=True)
    with tempfile.TemporaryDirectory(prefix=f".{book.name}-", dir=output) as temporary:
        staging = Path(temporary) / "edition"
        tex = staging / "tex"
        typst = staging / "typst"
        for directory in (tex, typst):
            directory.mkdir(parents=True)
        for folder in ("manuscript", "figures"):
            if (book / folder).exists():
                shutil.copytree(book / folder, typst / folder)
                shutil.copytree(typst / folder, tex / folder)
        for engine, entry, directory in (
            ("latex", "layout.tex", tex),
            ("typst", "layout.typ", typst),
        ):
            shutil.copyfile(LAYOUT / entry, directory / entry)
            shutil.copytree(LAYOUT / "layout" / engine, directory / "layout" / engine)
        (typst / "book.json").write_text(
            json.dumps(description, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        tex_images = description["images"].copy()
        imagemagick = "magick"
        if os.name != "nt" and not shutil.which(imagemagick):
            imagemagick = shutil.which("convert") or imagemagick
        for url, image in tex_images.items():
            if Path(image).suffix.lower() == ".gif":
                png = Path(image).with_suffix(".gif.png").as_posix()
                run([imagemagick, f"{image}[0]", png], tex, env)
                tex_images[url] = png
        slug = book.name
        (tex / f"{slug}.tex").write_text(
            "\n".join(latex_driver(description, tex_images)) + "\n", encoding="utf-8"
        )
        (typst / f"{slug}.typ").write_text(
            '// 此文件由 tools/build.py 生成。\n#import "layout.typ": book\n#book(json("book.json"))\n',
            encoding="utf-8",
        )
        run(["typst", "compile", f"{slug}.typ", f"{slug}-typst.pdf"], typst, env)
        inputs = set(tex.iterdir())
        compile_latex(slug, tex, env)
        intermediates = tex / ".latex"
        intermediates.mkdir()
        for path in set(tex.iterdir()) - inputs - {intermediates, tex / f"{slug}-latex.pdf"}:
            path.rename(intermediates / path.name)

        destination = output / slug
        previous = Path(temporary) / "previous"
        if destination.exists():
            destination.rename(previous)
        try:
            staging.rename(destination)
        except OSError:
            if previous.exists():
                previous.rename(destination)
            raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
    parser.add_argument("--recipe", choices=recipes, default="standard", help="排版配方")
    parser.add_argument("books", nargs="*", metavar="BOOK", help="书籍目录名，省略则构建所有书")
    options = parser.parse_args()
    available = {path.name: path for path in sorted(BOOKS.iterdir()) if (path / "manuscript").is_dir()}
    try:
        selected = [available[name] for name in options.books] if options.books else list(available.values())
    except KeyError as exc:
        parser.error(f"未知的书名：{exc.args[0]}")

    try:
        descriptions = {book: describe_book(book) for book in selected}
        output = DIST if options.recipe == "standard" else DIST / options.recipe
        output.mkdir(parents=True, exist_ok=True)
        fonts = DIST / ".tex-cache"
        fonts.mkdir(exist_ok=True)
        env = os.environ.copy()
        for name in ("TEXMFCACHE", "TEXMFVAR"):
            env.setdefault(name, str(fonts))
        env.setdefault("TYPST_PACKAGE_CACHE_PATH", str(DIST / ".typst-packages"))
        if shutil.which("kpsewhich"):
            latin_modern = subprocess.run(
                ["kpsewhich", "lmroman12-regular.otf"], capture_output=True, text=True,
            ).stdout.strip()
            if latin_modern:
                paths = (env.get("TYPST_FONT_PATHS"), str(Path(latin_modern).parent))
                env["TYPST_FONT_PATHS"] = os.pathsep.join(path for path in paths if path)
        for book, description in descriptions.items():
            description["recipe"] = recipes[options.recipe]
            build(book, description, output, env)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
