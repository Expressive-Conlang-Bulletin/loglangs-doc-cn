# 逻辑语言文档简体中文译稿

- [《Lojban 语言全书》](books/lojban-cll/README.md)
- [《Eberban 参考语法》](books/eberban-reference-grammar/README.md)
- [《Toaq 参考语法》](books/toaq-reference-grammar/README.md)
- [《Toaq 轻松学》](books/toaq-with-ease/README.md)

## 正式版与社区版

`master` 是正式版，也是本仓库的默认分支。[`community` 社区版](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/tree/community)持续接收贡献，可能包含未经人工核订的译文。

任何人都可以参与。自动审查启用后，合理的小幅修改通常会由机器人接纳，无需等待仓库所有者逐一审批。请从社区版建立修改分支，将 PR 的 **base** 选为 `community`。提交步骤见[贡献指南](CONTRIBUTING.md)，也可以直接打开[以 `community` 为目标的 PR 创建入口](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/compare/community...community?expand=1)。

## 编辑译稿

每本书的 `README.md` 提供阅读目录和原文链接。可编辑的 Markdown 源稿在 `books/<书名>/manuscript/` 中，按文件名前缀的数字顺序阅读和合订。书中引用的插图存放在各自的 `figures/` 中。

欢迎通过 Issue 或 Pull Request 提出修订。报告勘误时，请注明书名、章节、课次或例句编号，并附上相关文字。编辑时请保留已有的章节编号和锚点。

## 排版与本地参考

本地排版需要 Python 3、Typst 0.15 或更新版本，以及带 `markdown`、`ctex` 和 Latin Modern 字体的 TeX Live（LuaLaTeX）。首次编译时 Typst 会获取固定版本的 `cmarker`。CLL 的 GIF 插图另需 ImageMagick 的 `magick`，用于生成 LaTeX 版的 PNG。

下表列出当前本地构建使用的字体。接入 CI/CD 后，以构建环境的配置为准。

| 用途 | 字体 |
| --- | --- |
| 中文 | 思源宋体（Noto Serif CJK SC）、思源黑体（Noto Sans CJK SC）、文鼎简中楷（AR PL KaitiM GB），对应 `ctex` 的 `ubuntu` 方案 |
| 西文与代码 | Latin Modern Roman、Latin Modern Sans、Latin Modern Mono，由 TeX Live 提供，构建器也会将其字体目录传给 Typst |
| 补充字符与符号 | Noto Serif、Noto Sans、Noto Sans Mono、Noto Sans Symbols、Noto Sans Symbols 2、Noto Sans Math |
| 国际音标 | Charis SIL，用于标记的 IPA 转写 |

两套排版器共用 [排版配方](tools/layout/recipes.json)。

| 配方 | A4 正文字号 | 页边距 | 输出目录 |
| --- | --- | --- | --- |
| `standard`（默认） | 12 pt | 左右 18 mm，上下 17 mm | `dist/<书名>/` |
| `large` | 14 pt | 四边 28 pt，约 2 em | `dist/large/<书名>/` |

表格和代码块共用固定字号。大字 LaTeX 版通过 `fontsize` 宏包设置 14 pt 正文。

```sh
python3 -m pip install -r tools/requirements.txt
python3 tools/build.py                       # 构建全部
python3 tools/build.py lojban-cll             # 只构建一本
python3 tools/build.py --recipe large         # 构建大字版
```

每部书的输出目录下有 `tex/` 和 `typst/`。各子目录包含对应的排版入口、PDF，以及编译所需的模板模块、Markdown 和插图，可单独使用。改好 `books/` 中的源稿后重新运行构建。

`tools/layout.tex` 和 `tools/layout.typ` 是两套版式的入口。`tools/layout/latex/` 下分别存放包加载、字体、样式、链接与图片、表格、Markdown 映射和合订命令。`tools/layout/typst/` 下分别存放样式、三线表与 Markdown 映射。字号和页边距在 `recipes.json` 设置。

书内链接使用普通 Markdown 语法。被引用的小节可以用 `<a id="section-01"></a>` 指定落点，改标题时可继续沿用同一 ID。合订时，两种模板用同一份链接表定位各章和小节。

IPA 转写使用 `<span lang="und-fonipa">[kæt]</span>`，保留原有的方括号或斜线。两套模板将标记范围排为 Charis SIL。上下标使用 `<sub>` 和 `<sup>`。新增 HTML 结构时，需要在构建器中登记，并补上两种模板的渲染规则。

本地解压目录 `各逻辑语言语法书中文翻译markdown/` 可用于对照。原解压目录和 `dist/` 均已加入 Git 忽略规则。
