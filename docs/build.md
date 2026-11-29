# 构建与排版

## 源稿与模板

- 每本书在 `books/<书名>/`。`README.md` 记录目录和原文链接，`manuscript/` 的 Markdown 按文件名前缀顺序合订，插图放在 `figures/`。
- [构建脚本](../tools/build.py)校验表格、章节锚点和书内链接，再为两套排版器生成入口和 PDF。可用普通 Markdown 链接指向其他章节，或用 `<a id="section-01"></a>` 固定小节的链接目标。
- [排版配方](../tools/layout/recipes.json)共用 A4 纸张，`standard` 为 12 pt，`large` 为 14 pt。字号和边距在配方里调整，段落、表格和 Markdown 渲染规则在 [Typst 模板](../tools/layout/typst/)和 [LaTeX 模板](../tools/layout/latex/)里调整。
- 中文字形使用 Noto CJK 与文鼎简中楷，西文使用 Latin Modern，补充符号使用 Noto，IPA 使用 Charis SIL。需用 IPA 字体排版的转写用 `<span lang="und-fonipa">` 标记。

## 构建

需要 Python 3、Typst 0.15 或更新版本、带 `markdown` 和 `ctex` 的 TeX Live（LuaLaTeX），以及上述字体。CLL 的 GIF 插图需要 ImageMagick。Typst 首次编译会获取固定版本的 `cmarker`。

```sh
python3 -m pip install -r tools/requirements.txt
python3 tools/build.py                 # 构建全部书籍
python3 tools/build.py lojban-cll        # 只构建指定书籍
python3 tools/build.py --recipe large  # 构建大字版
```

默认产物在 `dist/<书名>/`，大字版在 `dist/large/<书名>/`。每本书的 `typst/` 和 `tex/` 内都有对应的排版入口、PDF、源稿和模板。

## GitHub Actions

`community` 收到合并、默认分支（当前 `master`）更新时，有源稿 Markdown 变动或新纳入的提交以 `rebuild:` 开头才构建。也可以从同仓库的维护 PR 预览。`standard` 版的每份 PDF 都作为独立文件上传。 [PDF 构建记录](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/actions/workflows/build-pdfs.yml)

在合并到 `master` 的 **合并提交标题** 开头写 `release:` 可发布默认版。用 `release-<recipe>:` 可选择 [已有配方](../tools/layout/recipes.json)。例如 `release-large:` 只构建大字版，生成 `v20261129T120000Z-large` 标签和 `lojban-cll-typst-large.pdf` 等独立附件。版本时间使用构建启动的 UTC 时间。日常 PR 预览、社区版和普通 `rebuild:` 均构建默认版。 [正式发行](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/releases)

### 手动补建 PDF

打开 **Build book PDFs**，点 **Run workflow**，选 `master`，在 `recipe` 填 `large` 或其他已配置的配方名。`community_pr` 留空。留空配方时构建标准版。完成后在该次运行的 **Artifacts** 逐份下载 PDF。正式 Release 由上面的合并提交标题触发。 [Build book PDFs](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/actions/workflows/build-pdfs.yml)
