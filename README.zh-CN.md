# Eric Skills

Eric 的个人工程 skills：把设计哲学、可维护性审查、行为测试、性能洞察和像人写的技术写作
变成 agent 会自己调用的方法。插件名是 **`eric-skills`**，维护仓库是
`chenj926/eric-workflow`。0.5.0 包含 12 个 skills：`cogfree` 收纳 28 个认知方法，
其余 11 个各管一件事。

通常从 **workflow** 开始，或者直接交代任务：agent 在任务开始和每个 branch point
自己挑需要的 skills（可以同时用几个），卡住时会自己用 `cogfree`，缺知识时会自己
以 light mode 调 `deep-research-planning`。你点名某个 skill 时，它是强提示，agent
仍会补上其他有用的 skill。

主 agent 保持你选的 head model，自己负责 framing、架构、整合和验收，worker 跑的时候
也继续做核心调查。派给谁、用什么组合由 agent 按 `model-routing` 自己判断：
默认 Luna/max、Terra/max、Sol/high（Sol 一旦参与协作就从 xhigh 起步）；难题可以开 Astra high + Sol xhigh 或
Sol xhigh + Terra max 的 pair，高风险工作用 fresh-context 的 Astra auditor。你随时
可以改，从下一次 dispatch 起生效。

## 12 个 skills

| Skill | 用途 |
| --- | --- |
| [workflow](skills/workflow/SKILL.md) | 通用入口：判断任务大小，在每个 branch point 选下一步方法，直到有证据地完成。 |
| [cogfree](skills/cogfree/SKILL.md) | 28 个认知方法；其中 self-regulation 一组由 agent 在卡住、跑偏、宣布完成前自己使用。 |
| [develop](skills/develop/SKILL.md) | 软件交付：完整交付或拿着明确 contract 的 bounded mode；设计、实现、测试、四类检查、文档。 |
| [software-design](skills/software-design/SKILL.md) | 把 *A Philosophy of Software Design* 蒸馏成设计思路，在写代码前、写代码中和 review 三个时刻对抗 complexity，并有明确的监督者。 |
| [test-behavior](skills/test-behavior/SKILL.md) | 只写能抓到具体 bug 的 tests，level 由 risk 所在位置决定。 |
| [code-review](skills/code-review/SKILL.md) | 一轮完整审查：任务正确性、设计（software-design pass）、代码质量、效率、测试；状态问题用 state lens。 |
| [perf-insight](skills/perf-insight/SKILL.md) | 找 hot path 上的 per-iteration 开销，结果不变地修复、测量，写成可教学的 insight note。 |
| [writing](skills/writing/SKILL.md) | 任何给人读的文字都要像能干的人写的：对话里的解释、docstring、README、设计文档、报告、PR。 |
| [explain-deep](skills/explain-deep/SKILL.md) | 深度精讲：一次性讲透或互动辅导。 |
| [deep-research-planning](skills/deep-research-planning/SKILL.md) | 多轮证据调查与独立评估；你调用走 full mode，agent 自己调用走 light mode，配置随时可改。 |
| [model-routing](skills/model-routing/SKILL.md) | 选 worker 的 model、effort 和组合（pair、Astra worker、auditor、cross-host），以及 dispatch 与验收规则。 |
| [coordinate](skills/coordinate/SKILL.md) | 多 agent 协作：单宿主 subagents 或你指定的多宿主 peers；handoff、文件所有权、交流记录、独立判断。 |

`cogfree test`（兼容旧名 `cogfree test-idea`）检验想法；软件回归测试用
`test-behavior`。完整索引和宿主调用例子见[使用手册](docs/skill-guide.md)。
0.5.0：`model-routing` 改为三档（T3 单人 + evaluator、T2 一层、T1 两层，只有 depth 0 派 evaluator）；`software-design` 补上第 16 章 Modifying Existing Code、常见误读表和按 diff 触发的 design pass；新增 Stop hook `hooks/agent_gate.py`（项目提供 `.agents/check` 时在停止前检查本次改动的文件）、`presets/`（ruff、pyright、semgrep）和行为回归 runner `scripts/run_scenarios.py`。

0.4.0 合并了 decide → workflow、implement → develop、coordinate-dev → coordinate、
explain-concise + write-docs → writing、state-review → code-review 的 lens、
design-review → software-design；升级时按[本地安装说明](docs/local-install.md)
清理旧目录。

## 安装与调用

推荐在 Codex 和 Claude Code 中按插件安装，得到 `eric-skills:技能名` 的
统一入口：

```bash
codex plugin marketplace add https://github.com/chenj926/eric-workflow.git
codex plugin add eric-skills@eric-workflow

claude plugin marketplace add https://github.com/chenj926/eric-workflow.git
claude plugin install eric-skills@eric-workflow --scope user
```

安装后刷新宿主或开启新会话。插件自带一个 SessionStart hook：在新会话、`/clear` 和
compact 之后注入一段很短的 routing 说明（[hooks/session-primer.md](hooks/session-primer.md)），
让 agent 不依赖你的 AGENTS.md 也会在每个 branch point 自己挑 skills。Codex 首次运行
前需要在 CLI 用 `/hooks`（桌面版在 Settings > Hooks）审核并信任这个 hook；插件更新改动
hook 脚本后需要重新审核。Codex 中选择 `$eric-skills:deep-research-planning`、
`$eric-skills:develop`；Claude Code 中用 `/eric-skills:code-review`。
调用 CogFree 方法时，Codex 使用 `$eric-skills:cogfree compare ...`，Claude
Code 使用 `/eric-skills:cogfree compare ...`，Antigravity 使用
`/cogfree compare ...`。`compare` 是传给 `cogfree` 的方法参数；不假定宿主
提供 `eric-skills:cogfree:compare` 这样的嵌套命令。
`deep-research-planning` 是实际技能名，不使用 `&`。各宿主插件清单读取同一份
`skills/`，不维护两套技能内容。[插件与本地安装说明](docs/local-install.md)

根目录 `plugin.json` 提供 ChatGPT/Codex 通用插件格式；保留原有宿主兼容清单。
ChatGPT 账号内的私有创建、调用与能力边界见[ChatGPT 使用说明](docs/chatgpt.md)。

Antigravity 使用 `scripts/install_antigravity.py` 安装为一个插件，在
Customizations 中查看 eric-skills，聊天中按具体技能名调用 `/workflow`
或 `/develop`；CogFree 示例为 `/cogfree compare ...`。Windows 与 Ubuntu/WSL
命令见[安装说明](docs/local-install.md)。

需要单独安装时，使用 Python 3.10+ 的 `scripts/install.py`。它复制完整目录，
使用 `--replace` 直接覆盖且不留备份；`--backup-dir` 仍是可选方式。
单独安装不会添加 `eric-skills:` 前缀；`cogfree` 内部方法通过该入口加方法参数调用。
`--replace` 不会自动删除已退役的独立方法目录；升级与精确清理步骤见
[本地安装说明](docs/local-install.md)。所有入口与例句见
[使用手册](docs/skill-guide.md)，角色提示词见[多工具协作](docs/multi-agent.md)。

## 常用分工

**Codex 开发 → Claude Code 独立审查 → Antigravity 中的 Gemini 写作。**

这是你的工具偏好。具体会话、角色、职责、交流位置和验收人由你指定，
或由你明确委托分配。每个 agent 使用 `coordinate` 进入自己的角色、读写
自己的记录；协调者是可选的明确角色，不因加载 skill 而产生。

单个编码宿主可在已有授权内，把独立且文件不重叠的工作交给内部 subagent，
主 agent 保留架构与整合责任。多宿主团队保持你的分工，内部 subagent 不会
替代指定的独立 reviewer。各角色在自己的职责内自主选 skills。
Codex、Claude、Gemini 各自的 subagents 都向各自宿主交付；宿主检查实际
产物后，在共享记录中发布自己的结果。不会默认建立一个管理其他宿主的总 agent。

检查分四类，各自抓不同的问题：fresh 运行、逐条核对 spec、设计与质量审查、
高风险或主 agent 自己写的工作再加独立 audit。同一种检查只在有改动后重跑。
高影响团队流程保留两位不同的非作者 broad reviewer，具体用户/项目要求优先。
共用[角色与交流记录](skills/coordinate/assets/communication.md)，每位作者保留
自己的判断。改 docstring 也需要源文件编辑权交接。

完整决策树、测试层级与调用示例见[工程工作流](docs/engineering-workflow.md)。
通用入口如何控制工作深度，见[workflow 选择规则](docs/workflow-routing.md)。

## 维护约定

Red flags 是调查信号，需要具体复杂度或变更成本证据。文件长、wrapper 短、
测试多都不能单独证明设计好坏。fake 的结果不能替真实数据库或设备验收。

文档按现在的用途保留。仍指导决策、迁移或验收的设计稿保留必要状态；
已经没有用途的旧稿，在迁移仍需信息、修复引用后删除。不强制永久归档。

验证方法与场景见 [validation.md](docs/validation.md)。`deep-research-planning`
现已完整纳入本集合：入口、配置、辅助脚本、独立评估和记录模板一起维护。
你调用时默认最少 5 个有效研究迭代（full mode），agent 自己调用时走
light mode（1–2 轮、最多 4 次 agent call，独立评估保留）；配置随时可改。研究阶段交付计划与
证据，实施阶段按需使用其他 skills，不把研究轮数设为每次开发的前置条件。
原研究 fork 保留既有历史；本集合中的个人版本以这里为维护源，更新需显式
选择需要吸收的上游变化。

## 致谢与来源

- [Humanive / CogFree](https://github.com/Humanive/cogfree)：认知操作的拆分思路。
  `cogfree` 收纳 28 个认知操作，其中 14 个保留了本地工程化适配；个人 fork
  的完整研究 skill 也已导入，并改用本集合的任务目录和宿主选择规则。对应
  目录与移入的配置测试保留原 [MIT notice](LICENSES/MIT-Humanive.txt)。
  本次本地参考版本为 `ad9e86f5ebd983be150f60f980fbfa6ea242f9a9`。
- David 提供的 `lean-agent-workflow.zip`：职责分工、双视角审查和节制的
  工程流程。这里重写为平级 skills，调整文档生命周期和证据交接；原包未带
  LICENSE，未给它重新声明开源许可，也未将整个原包放进本仓库。
- John Ousterhout，*A Philosophy of Software Design*, 2nd edition：复杂度、
  `software-design` 用自己的话蒸馏全书主线（complexity、strategic investment、
  decide what matters、各设计原则及其边界），例子换成本集合的使用领域；
  [red flags 参考表](skills/software-design/references/red-flags.md) 是概括与应用问题，
  不包含原书文字或 PDF。
- Abelson、Sussman 与 Sussman，*Structure and Interpretation of Computer
  Programs*：表示边界、状态和计算过程的思考角度。
- [Anthropic doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)、
  [obra writing-clearly-and-concisely](https://github.com/obra/the-elements-of-style)、
  [blader humanizer](https://github.com/blader/humanizer)：写作方法参考，采用范围见
  [写作来源评估](docs/writing-sources.md)。未将这些上游技能原文整体打包。
- 认知负荷、解释深度错觉、ICAP、对比案例与反驳文本等学习科学研究，以及
  AI tutor 的实验结果：两个解释技能的设计依据，见[解释依据与取舍](docs/explanation-sources.md)。

本仓库自己的内容以 [MIT License](LICENSE) 开源。第三方材料保留各自的 notice：
`skills/cogfree`、`skills/deep-research-planning` 和 `tests/test_research_config.py`
沿用 [Humanive 的 MIT notice](LICENSES/MIT-Humanive.txt)。英文说明见 [README.md](README.md)。
