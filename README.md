# Eric Skills

Eric 的个人工程 skills：把职责、可维护性审查、行为测试和清楚的技术写作
变成可独立调用的方法。插件名是 **`eric-skills`**，维护仓库是
`chenj926/eric-workflow`。0.3.4 包含 16 个公开入口：`cogfree` 收纳
28 个认知方法，其余 15 个工程、研究、审查、协作、性能、写作和解释技能保持独立。

通常从 **workflow** 开始，让 agent 选择足够的方法并完成任务。你也可以明确
指定 **deep-research-planning** 研究并收敛方案，或 **develop** 完成软件交付。
大工作流在需要时选择小分支，你不必逐个调用。小改动仍可直接做；多个方案
才比较，长上下文才压缩。一个 skill 不对应一个 agent。
涉及 subagents 或多个工具会话时，develop 接入 `coordinate-dev` 协作开发流程；
你也可以单独调用它，接手已有团队任务。

主 agent 保持你当前选择的模型和推理强度；你通常选择 Astra。主 agent 持续
参与研究、计划和架构设计，亲自检查关键证据、要求子 agent 补证或修正，并在
授权范围内整合验收。默认自动路由：最简单直接的子任务用最新 Luna/max；有界的中等
复杂度工作用最新 Terra/max；长期、紧密耦合的工作用最新 Sol/xhigh，具体难题
确有额外推理需要时用 Sol/max。必要时可让 Terra 和 Sol 独立判断并对称质疑，
由当前主 agent 根据实际证据裁决。单次覆盖不改任务默认值，不需要你每次选模型。
实际版本从宿主可用列表解析，详见[模型与协作规则](docs/multi-agent.md)。

## 16 个公开入口

| Skill | 用途 |
| --- | --- |
| [cogfree](skills/cogfree/SKILL.md) | 一组按需选择的 28 个认知方法；保留 14 个本地适配，不要求依次使用所有方法或因此增加 agent。 |
| [workflow](skills/workflow/SKILL.md) | 通用任务入口：按目标、证据、后果和职责，选择直接处理、专项方法、开发或深度研究。 |
| [deep-research-planning](skills/deep-research-planning/SKILL.md) | 多轮证据调查、独立评估与方案收敛；产出结论或可执行计划。 |
| [develop](skills/develop/SKILL.md) | 从任务和架构到实现、unit/integration 测试、独立评估与文档的完整交付入口。 |
| [coordinate-dev](skills/coordinate-dev/SKILL.md) | 把开发阶段接到单宿主 subagents 或多宿主各自的 subagents，按既定角色交接。 |
| [code-review](skills/code-review/SKILL.md) | 一轮检查任务正确性、架构、代码质量、效率和测试证据。 |
| [decide](skills/decide/SKILL.md) | 按任务选择必要的方法，也可以决定直接完成小任务。 |
| [coordinate](skills/coordinate/SKILL.md) | 进入你指定的角色，在指定位置交流；不默认成为团队协调者。 |
| [implement](skills/implement/SKILL.md) | 完成有明确范围的实现，先明确架构，再验证 unit 和 module integration。 |
| [software-design](skills/software-design/SKILL.md) | 把 *A Philosophy of Software Design* 蒸馏成设计思路：在写代码前、写代码中和 review 三个时刻对抗 complexity。 |
| [perf-insight](skills/perf-insight/SKILL.md) | 找 hot path 上的 per-iteration 开销，在结果不变的前提下修复、测量，并写成可教学的 insight note。 |
| [state-review](skills/state-review/SKILL.md) | 审查状态、表示、生命周期、并发和资源增长。 |
| [test-behavior](skills/test-behavior/SKILL.md) | 调用真实 unit 并组合真实模块组件，覆盖功能、边界、失败和异步行为。 |
| [write-docs](skills/write-docs/SKILL.md) | 写清楚 docstring、注释、README 和设计文档，保留技术含义。 |
| [explain-concise](skills/explain-concise/SKILL.md) | 高层解释：先给答案，保留承重观点、会改变决策的限制和证据状态；在有帮助时说明重要省略。 |
| [explain-deep](skills/explain-deep/SKILL.md) | 深度精讲：先核对内容，再按你的要求选择一次性说明或互动辅导；直接要答案时直接回答。 |

`cogfree` 有 28 个内部方法，按问题选一个或少数几个即可；完整索引和宿主
调用例子见[使用手册](docs/skill-guide.md)。方法不会自动启动 agent，也不会
重开研究或开发阶段。`decide` 与 `coordinate-dev` 仍是独立入口。

`cogfree test`（兼容本地旧名 `cogfree test-idea`）检验想法；软件回归测试用
`test-behavior`。`cogfree delegate` 产出任务 brief，本身不会启动 agent。
`cogfree clarify`、`cogfree grill` 不默认插入每个任务。
`explain-*` 解释给对话中的你；写给其他读者的文档用 `write-docs`。
`cogfree grill` 追问你正在形成的方案；只有符合你的偏好时，`explain-deep` 才用辅导式追问
检查当前理解。一次互动中的表现不证明长期掌握。

## 安装与调用

推荐在 Codex 和 Claude Code 中按插件安装，得到 `eric-skills:技能名` 的
统一入口。需要本机 Git 已能读取这个私有仓库：

```bash
codex plugin marketplace add https://github.com/chenj926/eric-workflow.git
codex plugin add eric-skills@eric-workflow

claude plugin marketplace add https://github.com/chenj926/eric-workflow.git
claude plugin install eric-skills@eric-workflow --scope user
```

安装后刷新宿主或开启新会话。Codex 中选择 `$eric-skills:deep-research-planning`、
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
替代指定的独立 reviewer。各角色可以自主用 `decide` 选方法。
Codex、Claude、Gemini 各自的 subagents 都向各自宿主交付；宿主检查实际
产物后，在共享记录中发布自己的结果。不会默认建立一个管理其他宿主的总 agent。

默认争取一轮完整初审，修复后只复查受影响的结论。此前采用的高影响团队
流程保留两位不同的非作者 broad reviewer，具体用户/项目要求优先；普通
任务按风险处理。架构、状态与测试是审查视角，不要求每个视角再建一个 agent。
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
默认最少 5 个有效研究迭代；任务中可明确要求 10 轮。研究阶段交付计划与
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
  深模块与 red flags；[参考表](skills/software-design/references/red-flags.md)
  是概括与应用问题，不包含原书 PDF。
- Abelson、Sussman 与 Sussman，*Structure and Interpretation of Computer
  Programs*：表示边界、状态和计算过程的思考角度。
- [Anthropic doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)、
  [obra writing-clearly-and-concisely](https://github.com/obra/the-elements-of-style)、
  [blader humanizer](https://github.com/blader/humanizer)：写作方法参考，采用范围见
  [写作来源评估](docs/writing-sources.md)。未将这些上游技能原文整体打包。
- 认知负荷、解释深度错觉、ICAP、对比案例与反驳文本等学习科学研究，以及
  AI tutor 的实验结果：两个解释技能的设计依据，见[解释依据与取舍](docs/explanation-sources.md)。

本仓库作为私有个人集合维护，未为整包声明统一开源许可证。已有第三方
notice 随对应材料保留。
