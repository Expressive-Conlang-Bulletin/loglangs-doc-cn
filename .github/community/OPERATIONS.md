# 社区合并维护手册

`master` 是本仓库的默认分支和正式版。自动合并支持 GitHub 公开组织仓库，使用标准 GitHub-hosted runner、GitHub Merge Queue 和 OpenAI Responses API。仓库的原有本地构建方式无需接入 Actions。

## 首次配置

1. 在 GitHub CLI 用仓库管理员账号登录（`gh auth login --hostname github.com`），或在本机安全地提供仓库管理权限的 `GH_TOKEN`。使用同一 checkout 运行下面两条命令。第一条检查公开性、管理员权限、工作流、Pages、Webhook、Secrets、Environments 和 Rulesets，并列出准备创建的资源。第二条创建缺少的资源，然后再查验。现有同名配置不同就停止。
   ```sh
   python3 -B .github/community/setup.py Expressive-Conlang-Bulletin/loglangs-doc-cn
   python3 -B .github/community/setup.py Expressive-Conlang-Bulletin/loglangs-doc-cn --apply
   ```
   历史 Ruleset 对 `master`、`main`、`community` 和账本禁止强推与删除，且无 bypass。正式分支仅限仓库管理员通过 PR 合并。社区版通过单 PR 合并队列，管理员可用 PR-only bypass 人工合并。Actions GitHub App 只有状态检查信任关系。确认这些细节和其他继承规则可兼容。
2. 确认 `community-review` Environment 只允许默认分支的 **branch** 规则（当前精确匹配 `master`），没有必需审批人。使用 OpenAI 时，将专用项目密钥保存到该 Environment 的 `COMMUNITY_OPENAI_API_KEY`。可在项目 Limits 设置 5 USD 并启用 **Enforce a hard limit**。使用其他 Responses API 服务时，按下文配置自定义地址和密钥。
3. 用外部 Fork 创建一个小型勘误 PR，目标选 `community`。在 Actions → **Community review** → **Run workflow**，保持默认分支和 `simulate=true`，填写 PR 编号。预检通过后，设置仓库 Actions 变量 `COMMUNITY_REVIEW_MODE=merge`，等下一次定时运行或手动运行并取消 `simulate`。确认模型只调用一次，PR 经 GitHub 队列生成双亲合并提交。若改动涉及源稿，检查社区 PDF 构建。用垃圾 PR、修改 Workflow 的 PR、目标为默认分支的 PR 测试暂缓，再人工关闭测试 PR。测试时可先把每日限额设为 `0` 验证零调用路径，完成后恢复。

### 自定义模型服务

在 Settings → Environments → `community-review` 的 **Environment secrets** 中添加两个 Secret。地址请填到服务的 API 前缀（例如 `https://model.example.invalid/v1`）。程序会在末尾追加 `/responses`。

| Secret | 值 |
| --- | --- |
| `COMMUNITY_REVIEW_BASE_URL` | HTTPS API 基址，用户名、密码、查询参数和片段须留空。 |
| `COMMUNITY_REVIEW_API_KEY` | 此服务专用的 Bearer 密钥。 |

也可运行以下命令，在提示中输入值。

```sh
gh secret set COMMUNITY_REVIEW_BASE_URL --env community-review --repo Expressive-Conlang-Bulletin/loglangs-doc-cn
gh secret set COMMUNITY_REVIEW_API_KEY --env community-review --repo Expressive-Conlang-Bulletin/loglangs-doc-cn
```

两个 Secret 须一起设置。只设置其中一个会暂停审查。删去两个 Secret 后，审查使用 OpenAI 的地址和项目密钥。对照自定义服务文档确认其支持 Responses API、JSON Schema 结构化结果和 `usage.input_tokens`、`usage.output_tokens`。如果服务使用不同的模型名或费率，先在正式分支的 `policy.json` 中登记，再设置 `COMMUNITY_REVIEW_MODEL`。

审查程序会在写入公开结果前移除模型理由里出现的已知地址、主机、路径和密钥。地址或密钥变化会使旧的审查结果失效。模型服务会收到预检通过的公开改动。［[GitHub Environment Secrets 文档](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets#creating-secrets-for-an-environment)］

要验证连通性，在 Actions → **Community review** → **Run workflow** 选择默认分支并勾选 `check_backend`。这会用只读 GitHub 权限发送一次固定的示例，可能产生一次 API 费用。PR 审查的配额账本只记录正式审查。

## 日常操作

| 操作 | 做法 |
| --- | --- |
| 暂停和恢复 | 在仓库 Actions 变量中把 `COMMUNITY_REVIEW_MODE` 改成 `off` 或 `merge`。紧急暂停时也取消正在运行的审查，并在 GitHub 合并队列中移除尚未合并的项目。已经提交的 GitHub 合并可能先完成。 |
| 暂缓指定 PR | 加 `community:hold` 标签，或将其转为 draft。若已进入队列，由维护者先在 GitHub 移出。移除标签或恢复 ready 后，下次会重新预检。首次使用可在 Labels 新建该标签。 |
| 重审指定 PR | 手动运行工作流，填 PR 编号。默认仅预检。取消 `simulate` 才进入评审和合并模式。失败或中断的请求可显式勾选 `retry_failed` 重试一次，该尝试占付费额度。已有同一快照的结果会复用。有新内容的 head 或变化的 base 需要重新验证。同一 base 下完全相同的改动换了 head 会留待人工复核。 |
| 人工接纳 | 仓库管理员检查 PR 的当前内容，在 GitHub 通过 PR-only bypass 选择 **Create a merge commit**。 |
| 回滚 | 以最新 `community` 建分支。对合并提交运行 `git revert -m 1 <merge-sha>`，再向 `community` 提交回滚 PR，保留历史和说明。 |
| 查看判断与用量 | PR 留言显示判断和相关版本，Actions 显示处理记录。`community-review-state` 分支的 `state.json` 记录 UTC 月度预留微美元、当天付费次数和贡献者 ID 的使用量。`reviews/` 保存各次快照的判断和预留额。实际账单可在相应模型服务的用量页面查看。 |

可调整的仓库变量有 `COMMUNITY_REVIEW_MODEL`、`COMMUNITY_REVIEW_MONTHLY_MICROUSD`、`COMMUNITY_REVIEW_DAILY`、`COMMUNITY_REVIEW_DAILY_AUTHOR`、`COMMUNITY_REVIEW_MAX_INPUT_TOKENS` 和 `COMMUNITY_REVIEW_MAX_OUTPUT_TOKENS`。微美元单位为百万分之一美元。切换模型前，通过正式分支修改 `policy.json`，登记兼容 Responses API、支持 JSON Schema 的文本模型标准价格和推理档位。价格上调时先暂停，更新费率再恢复。文件、行数和敏感路径限制也在 `policy.json`。

## 发布正式版

1. 仓库管理员在 GitHub 发起 `community → master` 的 PR。需要锁定审阅版本时，从已选定的 `community` SHA 建一个发布候选分支，用它作为 PR 的 head。复核译文、构建输入和自动化配置。使用信任环境测试排版。
2. 确认 GitHub 上的 PR head 仍是核订版本，管理员通过 PR-only bypass 选择 **Create a merge commit**。这样下一次发布会保留共同祖先。需要生成 Release 时，将合并提交标题改为以 `release:` 开头。构建成功后，工作流会为该提交发布带 UTC 标签的 Release 及独立 PDF。
3. 正式版有独立修正时，可单独开 `master → community` 的同步 PR，由维护者合并。默认分支若从 `master` 改名为 `main`，先暂停，更新 Environment 的精确分支规则和仓库中的发布说明，再恢复。

## 安全与费用

- PR 创建、更新、重新打开或转为待审时，从正式分支启动审查。仓库 Actions 事件策略只为 `.github/workflows/community-review.yml` 允许 `pull_request_target`，同时允许其 `push`、`schedule` 和 `workflow_dispatch`。每 15 分钟的调度补处理遗漏或等待中的审查。人工合并由 PR 关闭事件提交构建请求。自动合并由独立作业确认 GitHub 队列已实际合入后提交请求。社区版在无 Secrets 的只读工作流内构建。
- 程序只从 GitHub API 读取 PR 数据，通过两个 Git 树和完整的 UTF-8 文本文件生成 Diff。受保护路径、无法评估的二进制、符号链接、子模块、执行权限变更、超大和不完整改动需要人工处理。PR 描述、仓库中的 `AGENTS.md` 和代码都无法改变审查指令。模型对一般内容可能误判；连锁内容变更和事实精审仍交给社区与正式版维护者。
- PR 队列状态只在模型低风险接受时通过。入队带预期 head。复核实际候选提交的两个父提交和内容树，然后给这个队列提交发布状态。GitHub 管理最终合并，目标或队列候选变化需重新检查。账本的非强制更新让并发预留只有一个成功。收到请求失败、拒答或无效 JSON 时保留预留，不做自动重试。多个账号仍可消耗仓库总配额。
- 所有新增 Workflow 都先审计，再在正式分支更新 `audited_workflows`。正式部署、凭据和 OIDC 信任应绑定正式分支或经保护的 Environment。若部署系统从 GitHub 监听事件，也要排除 `community`、`gh-readonly-queue/**` 和账本分支。需要跑社区构建时，用独立、无凭据、只读权限且限时的 Workflow。新增任何仓库级或组织级可继承 Secrets 前，先重新评估隔离范围。
- 默认值为每天全仓库 20 次、每个 PR 作者 3 次，单次 20,000 输入、2,000 输出 tokens。以 UTF-8 请求体字节数外加协议余量保守预估输入，输出由 API 限制。标准价每百万输入 0.10 USD、输出 0.50 USD。按这两个上限，一次至多约 0.003 USD，31 天持续用满 20 次约 1.86 USD。月度应用上限为 5 USD，实际用量通常较低。OpenAI 的项目告警与硬限额分别配置，硬限额依赖平台跟踪，可能有小幅延迟。［[OpenAI 模型价格](https://developers.openai.com/api/docs/models/gpt-6-luna)］［[OpenAI 项目支出限制](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform)］
- GitHub Models 已于 2026 年 7 月退役。标准公开仓库 runner 免费。此仓库没有额外常驻服务或订阅。［[GitHub Models 退役通知](https://github.blog/changelog/2026-07-01-github-models-is-being-fully-retired-on-july-30-2026/)］［[GitHub runner 文档](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job)］

## 本地验证与复用

`python3 -B -m unittest discover -s .github/community -v` 使用隔离的 GitHub 和 OpenAI 替身，无需密钥。复制本目录与 `community-review.yml` 到其他公开组织仓库，按项目更新 `policy.json`，从默认分支建 `community`，再运行设置脚本。Checkout 使用 GitHub 维护的 MIT Action，固定到 v7.0.1 的签名提交。［[Action 发布](https://github.com/actions/checkout/releases/tag/v7.0.1)］［[许可证](https://github.com/actions/checkout/blob/v7.0.1/LICENSE)］
