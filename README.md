# Eric Skills

Eric 的个人工程 skills：把职责、可维护性审查、行为测试和清楚的技术写作
变成可独立调用的方法。插件名是 **`eric-skills`**，维护仓库是
`chenj926/eric-workflow`。所有入口平级放在 `skills/`，每个目录仍可单独安装。

先选需要解决的问题。小改动可以直接做；多个方案才用比较，长上下文才压缩。
不需要每次依次调用，也不需要每个 skill 配一个 agent。

## 常用入口

| Skill | 用途 |
| --- | --- |
| [deep-research-planning](skills/deep-research-planning/SKILL.md) | 多轮证据调查、独立评估与方案收敛；产出结论或可执行计划。 |
| [decide](skills/decide/SKILL.md) | 按任务选择必要的方法，也可以决定直接完成小任务。 |
| [coordinate](skills/coordinate/SKILL.md) | 按你指定的 agent、职责和交流位置协调交接，管理 finding 和验收证据。 |
| [implement](skills/implement/SKILL.md) | 完成有明确范围的开发、修复或重构。 |
| [design-review](skills/design-review/SKILL.md) | 用具体证据评估复杂度、信息泄漏、职责和接口。 |
| [state-review](skills/state-review/SKILL.md) | 审查状态、表示、生命周期、并发和资源增长。 |
| [test-behavior](skills/test-behavior/SKILL.md) | 设计有独立判据、能区分真实错误的行为测试。 |
| [write-docs](skills/write-docs/SKILL.md) | 写清楚 docstring、注释、README 和设计文档，保留技术含义。 |

其余 14 个入口按需使用：

| 问题 | Skills |
| --- | --- |
| 假设、盲区、反例和证据 | `assumptions`、`unknowns`、`challenge`、`verify` |
| 多个选项或下一步 | `compare`、`prioritize` |
| 需要可观察的验证 | `prediction`、`test-idea` |
| 分工、续接、回到目标 | `delegate`、`checkpoint`、`anchor` |
| 上下文太长 | `compress` |
| 缺必要答案或明确需要追问 | `clarify`、`grill` |

`test-idea` 检验想法；软件回归测试用 `test-behavior`。`delegate` 产出任务
brief，本身不会启动 agent。`clarify`、`grill` 不默认插入每个任务。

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
`$eric-skills:implement`；Claude Code 中用 `/eric-skills:design-review`。
`deep-research-planning` 是实际技能名，不使用 `&`。两个插件清单读取同一份
`skills/`，不维护两套技能内容。[插件与本地安装说明](docs/local-install.md)

Antigravity 继续使用完整 skill 目录，并明确点名或给出路径；本机 IDE 的
插件冒号入口尚未验证，不把 Codex 的调用语法视为三个工具都通用。

需要单独安装时，使用 Python 3.10+ 的 `scripts/install.py`。它复制完整目录，
支持显式备份更新；单独安装不会添加 `eric-skills:` 前缀。插件与旧的独立
入口可共存，显式选择命名空间可区分来源。所有入口与例句见
[使用手册](docs/skill-guide.md)，角色提示词见[多工具协作](docs/multi-agent.md)。

## 常用分工

**Codex 开发 → Claude Code 独立审查 → Antigravity 中的 Gemini 写作。**

这是你的工具偏好，实际参与会话、角色、职责、协调者、验收人和交流位置
由你指定；也可以明确委托 agent 提出或决定分工。`coordinate` 沿用已有
配置，只集中询问必要的缺项。各 agent 在职责内按需选择 skills。

Skills 本身不绑定厂商或模型。普通任务按需要分工；高影响
变更在采用本团队流程时安排两位独立 broad reviewer，一轮初审后只复查
受修改影响的结论。写作角色不自动算第二位技术 reviewer。具体项目和用户
的审查要求优先。

共用一份[任务与审查记录](skills/coordinate/assets/communication.md)。换工具
时传递目标、文件范围、确切版本、测试证据与未决问题。改 docstring 也需要
源文件所有权；润色后改变了技术承诺，要回到对应 owner 复核。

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
  14 个思考入口在其短指令基础上增加了工程边界；个人 fork 的完整研究 skill
  也已导入，并改用本集合的任务目录和宿主选择规则。对应目录与移入的配置
  测试保留原 [MIT notice](LICENSES/MIT-Humanive.txt)。
  本次本地参考版本为 `ad9e86f5ebd983be150f60f980fbfa6ea242f9a9`。
- David 提供的 `lean-agent-workflow.zip`：职责分工、双视角审查和节制的
  工程流程。这里重写为平级 skills，调整文档生命周期和证据交接；原包未带
  LICENSE，未给它重新声明开源许可，也未将整个原包放进本仓库。
- John Ousterhout，*A Philosophy of Software Design*, 2nd edition：复杂度、
  深模块与 red flags；[参考表](skills/design-review/references/red-flags.md)
  是概括与应用问题，不包含原书 PDF。
- Abelson、Sussman 与 Sussman，*Structure and Interpretation of Computer
  Programs*：表示边界、状态和计算过程的思考角度。
- [Anthropic doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)、
  [obra writing-clearly-and-concisely](https://github.com/obra/the-elements-of-style)、
  [blader humanizer](https://github.com/blader/humanizer)：写作方法参考，采用范围见
  [写作来源评估](docs/writing-sources.md)。未将这些上游技能原文整体打包。

本仓库作为私有个人集合维护，未为整包声明统一开源许可证。已有第三方
notice 随对应材料保留。
