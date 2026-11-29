# 逻辑语言文档简体中文译稿

- [《Lojban 语言全书》](books/lojban-cll/README.md)
- [《Eberban 参考语法》](books/eberban-reference-grammar/README.md)
- [《Toaq 参考语法》](books/toaq-reference-grammar/README.md)
- [《Toaq 轻松学》](books/toaq-with-ease/README.md)

-----

正式译稿位于默认分支 `master`。PDF 可以在 [GitHub Actions](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/actions/workflows/build-pdfs.yml) 中打开正式分支的构建记录，从 Artifacts 下载。

欢迎按[贡献指南](CONTRIBUTING.md)报告勘误，或[提交以 `community` 为目标的 PR](https://github.com/Expressive-Conlang-Bulletin/loglangs-doc-cn/compare/community...community?expand=1)，自动审查会放行修改并构建PDF。我会周期性整理修订并入主分支并发布release。

### 翻译贡献者

微言社区贡献

其他贡献者参见提交/PR记录

### 技术细节

每本书在 `books/` 下单独维护 Markdown 和插图。Typst 与 LuaLaTeX 共用这些源稿排版。[构建与排版](docs/build.md)

```text
面向 Agent：先读 CONTRIBUTING.md 和 docs/build.md。修改译稿时保留章节编号与锚点，并用 tools/build.py 校验受影响的书。
```
