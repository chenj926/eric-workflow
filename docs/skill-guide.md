# 每个 skill 做什么、怎么调用

本集合有 26 个平级入口。通常调用 `workflow`，让 agent 按当前需要选择
方法；也可直接指定 `deep-research-planning` 或 `develop`。工作流在内部按需选择
小分支；也可以直接调用某个小分支，让 `decide` 判断下一步需要哪种方法。一个 agent 可以在同一任务中使用多个 skills；加载技能不会
自动启动其他宿主或增加新的角色。
需要 agent/subagent 协作时，develop 会进入 coordinate-dev 分支；也可以
单独调用 coordinate-dev 接手已有的协作开发任务。

按插件安装后，Codex 输入 `$eric-skills:skill-name`，Claude Code 输入
`/eric-skills:skill-name`。独立目录安装仍用不带前缀的名称。
Antigravity 在 Customizations 中检查 eric-skills 插件，按具体技能名调用
`/workflow` 等；也可直接说“使用 workflow skill”。下面的例句使用 Codex
写法，其他宿主换成对应调用方式；插件名称本身不是 `/eric skills` 命令。

## 工程与研究入口

| Skill | 功能与适用时机 | 示例 |
| --- | --- | --- |
| `workflow` | 从任务与现有状态出发，选足够的方法并执行到结果；大小任务都能用思考技能。 | `$eric-skills:workflow 完成这个任务；按需要选择方法，保留我的角色与验收要求。` |
| `deep-research-planning` | 问题或方案尚未明确时，调查证据、形成候选、接受独立评估并迭代。交付有依据的结论或实施计划。 | `$eric-skills:deep-research-planning 研究持久化层的职责划分，至少10个有效迭代；只交付方案，不改业务代码。` |
| `develop` | 完整软件交付：明确架构和行为，实现真实 unit，再做 module integration，独立评估并完成文档。 | `$eric-skills:develop 实现批量绑定更新，按现有架构完成 unit 和 integration 验证及独立审查。` |
| `coordinate-dev` | 将开发任务分给已授权的本地 subagents，或衔接用户指定的多个宿主及各自 subagents；检查产物并交接。 | `$eric-skills:coordinate-dev 按 .agents/task.md 的角色继续；你是 A，只安排 A 的子任务并把当前候选交给 B。` |
| `code-review` | 广义代码审查：任务行为、架构、命名、类型、效率、错误路径和测试质量。 | `$eric-skills:code-review 独立检查这份实现及调用方；给出实质问题和验收缺口。` |
| `decide` | 根据任务选择必要的技能和下一步；小任务可直接完成。 | `$eric-skills:decide 这个导出异常问题需要调查、测试设计，还是可以直接修复？` |
| `coordinate` | 进入你指定的当前角色，读取共享任务并在指定位置记录自己的工作、发现与交接。 | `$eric-skills:coordinate 你是Claude会话B，负责独立只读审查；在.agents/task.md的B段写发现，由我验收。` |
| `implement` | 方案明确后完成有范围的功能、修复或重构，并验证相关行为。 | `$eric-skills:implement 按已批准的方案实现 region 保存，更新调用方及对应测试。` |
| `design-review` | 从信息隐藏、模块深度、职责和变更成本审查设计；red flags 需要证据。 | `$eric-skills:design-review 只读检查 database.py 的职责边界，给具体影响和关闭条件。` |
| `state-review` | 审查状态变化、别名、并发、取消、回滚、生命周期和资源增长。 | `$eric-skills:state-review 检查两个编辑请求交错时，revision 和事务状态是否保持正确。` |
| `test-behavior` | 为真实契约设计或检查测试，使用独立预期，分清 fake 和真实边界。 | `$eric-skills:test-behavior 为 stale revision、回滚和无冲突更新设计最小有效测试。` |
| `write-docs` | 改进 docstring、注释、README 和设计文档，保留技术含义与证据限制。 | `$eric-skills:write-docs 改写 MapStore 文档，让新维护者能正确使用；先核对代码契约。` |

`design-review` 问“边界是否让理解和修改更容易”，`state-review` 问“系统
随时间运行时是否仍正确”。一次普通审查可结合两种角度；这不等于必须创建
两位 reviewer。广义代码审查用 `code-review`。此前采用的高影响团队流程仍
要求两位不同的非作者 broad reviewer 做一轮初审，具体用户/项目要求优先。

## 思考与交接入口

| Skill | 功能与适用时机 | 示例 |
| --- | --- | --- |
| `assumptions` | 找出方案依赖的关键假设及其失效后果。 | `$eric-skills:assumptions 这个方案依赖哪些未经验证的数据库行为？` |
| `unknowns` | 尚不清楚缺什么材料时，整理事实、未知和下一项调查。 | `$eric-skills:unknowns 开始迁移前，还缺哪些会影响决策的信息？` |
| `challenge` | 用有后果的反例挑战候选方案，允许没有实质 finding。 | `$eric-skills:challenge 找出这个 revision 检查方案可能失效的事件序列。` |
| `verify` | 核对重要说法与源码、测试、运行证据是否一致。 | `$eric-skills:verify 现有证据是否真的证明了并发保存正确？` |
| `compare` | 有多个可行选项时，按同一组真实标准比较取舍。 | `$eric-skills:compare 比较锁住整张地图和按 region 控制版本的方案。` |
| `prioritize` | 多个问题或行动竞争时，按影响、依赖和成本排序。 | `$eric-skills:prioritize 这些 findings 中哪些应先修，哪些可以明确延期？` |
| `prediction` | 把一个解释转为能观察、能区分替代解释的预测。 | `$eric-skills:prediction 如果问题是重复重建索引，延迟和日志应出现什么变化？` |
| `test-idea` | 用反例或小实验检验解释是否成立，并据结果更新判断。 | `$eric-skills:test-idea 设计最小实验区分数据库延迟与Python缓存失效。` |
| `delegate` | 把可独立工作整理成有输入、范围、交付和验收标准的 brief。 | `$eric-skills:delegate 把SQLite契约测试拆成可以交给另一个agent的任务。` |
| `checkpoint` | 暂停、换会话或交接时，保存可恢复的任务状态。 | `$eric-skills:checkpoint 记录现在的决定、版本、未决问题和下一步。` |
| `anchor` | 当讨论或评审不断扩大时，回到最新用户目标与范围。 | `$eric-skills:anchor 我们现在的改动哪些是本次迁移必须做的？` |
| `compress` | 上下文过长时压缩重复内容，保留约束、证据与未决事项。 | `$eric-skills:compress 把交接记录压缩到下一位agent需要的内容。` |
| `clarify` | 缺少无法从材料确认的关键答案时，只问最重要的问题。 | `$eric-skills:clarify 找出现在最影响方案选择、需要我回答的问题。` |
| `grill` | 用户明确想被连续追问时，用少量问题逐轮暴露盲区。 | `$eric-skills:grill 围绕这份迁移计划追问我，重点检查遗漏的假设。` |

`prediction` 先说应该观察到什么；`test-idea` 设计或执行区分性的检查；
`test-behavior` 建立软件行为的回归证据。`checkpoint` 保留续接状态，
`compress` 缩短已有上下文；二者可以结合，但并非每次都需要。

## Deep Research & Planning 的轮数

这是同一个 skill，包含研究与规划两个用途。默认最少 5 个有效项目迭代；
每轮需要实质进展、独立评估、必要验证和主 agent 整合。创建 agent、重复
总结或重新发送同一任务不会增加有效轮数。

可以直接在请求中修改任务配置，例如：

```text
$eric-skills:deep-research-planning
研究当前持久化层是否应调整边界，产出可执行的迁移计划。
至少10个有效迭代，最多12次尝试，最多24次agent调用。
评估当前调用方、状态所有权、测试边界与迁移验收；不要改业务代码。
```

这些上限是这个例子的预算，不是全局默认值。若10轮之前已经没有重要未决
问题，skill 应说明实际轮数和未满足的最低轮数，不能编造工作。若预算用尽
或独立评估不可用，应留下部分结果和续接点，不能声称完整流程已通过。

此前某项任务要求最少10轮，不会自动把所有未来研究或普通开发改成10轮。
安装模板也不应被某个任务修改；配置和记录写到工作项目的任务目录。

## 按你的工具偏好使用

通常给 Codex 一个 `develop` 请求完成交付，或让它以 `implement` 承担已分配的实现；独立 Claude Code 会话
使用 `code-review`，按需深入设计或状态；Antigravity 中的 Gemini 使用 `write-docs`。较复杂的前期
决策先选 `deep-research-planning`，简单修改可直接开始。谁承担独立研究
评估，也可在该任务里明确指定，但必须是实际可用的独立会话。

写作若涉及同一源文件的 docstring，需要先完成编辑权交接。技能选择、工具
选择和文件所有权是三个决定；不要因换了工具就以为文件可以同时改。
详细交接格式见[多工具协作](multi-agent.md)。

大工作流之间的交接、四层测试和自动选择分支见[工程工作流](engineering-workflow.md)。
