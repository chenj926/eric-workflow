# 每个 skill 做什么、怎么调用

0.4.0 包含 12 个 skills：`cogfree` 与另外 11 个独立技能。
`cogfree` 内有 28 个认知方法，它们是按需选择的方法参数，不是单独安装的入口。
通常调用 `workflow` 或直接交代任务：agent 在任务开始和每个 branch point 自己挑
需要的 skills，可以同时用几个；你点名的 skill 是强提示，不是上限。加载技能不会
自动启动其他宿主或增加新的角色。

按插件安装后，Codex 输入 `$eric-skills:skill-name`，Claude Code 输入
`/eric-skills:skill-name`。独立目录安装仍用不带前缀的名称，例如
`cogfree compare ...`。
调用 CogFree 内部方法时，Codex 用 `$eric-skills:cogfree compare ...`，Claude
Code 用 `/eric-skills:cogfree compare ...`，Antigravity 用
`/cogfree compare ...`。方法名是传给 `cogfree` 的参数，不假定存在
`$eric-skills:cogfree:compare` 这样的嵌套命令。只选当前需要的一个或少数方法；
不要求跑完整套方法，也不因方法选择而新增 agent。下方其他例句使用 Codex 写法。
Antigravity 在 Customizations 中检查 eric-skills 插件，也可直接说“使用
workflow skill”；插件名称本身不是 `/eric skills` 命令。

## 工程与研究入口

| Skill | 功能与适用时机 | 示例 |
| --- | --- | --- |
| `workflow` | 判断任务大小，在每个 branch point 选下一步方法，执行到有证据的结果。 | `$eric-skills:workflow 完成这个任务；按需要选择方法，保留我的角色与验收要求。` |
| `deep-research-planning` | 问题或方案尚未明确时调查证据、接受独立评估并迭代。你调用走 full mode（默认至少 5 轮），agent 自己调用走 light mode；配置随时可改。 | `$eric-skills:deep-research-planning 研究持久化层的职责划分，至少10个有效迭代；只交付方案，不改业务代码。` |
| `develop` | 软件交付：完整交付，或拿着明确 contract 的 bounded mode；设计、实现、测试、四类检查、文档。 | `$eric-skills:develop 按已批准的方案实现 region 保存，更新调用方及对应测试。` |
| `software-design` | 把 *A Philosophy of Software Design* 用在写代码前、写代码中和 review 三个时刻；red flags 要追到原因和原则。 | `$eric-skills:software-design 只读检查 database.py 的职责边界，给具体影响和关闭条件。` |
| `code-review` | 一轮完整审查：任务行为、设计（software-design pass）、命名、类型、效率、错误路径和测试质量；状态问题用 state lens。 | `$eric-skills:code-review 独立检查这份实现及调用方；两个编辑请求交错时 revision 是否仍正确。` |
| `test-behavior` | 只写能抓到具体 bug 的 tests；level 由 risk 所在位置决定，分清 fake 和真实边界。 | `$eric-skills:test-behavior 为 stale revision、回滚和无冲突更新设计最小有效测试。` |
| `perf-insight` | hot path 上找 per-iteration 开销，结果不变地修复、测量，写成 insight note。 | `$eric-skills:perf-insight 录制卡在 25fps，找每帧开销并写一份说明。` |
| `model-routing` | 选 worker 的 model、effort 和组合（pair、Astra worker、auditor、cross-host）。agent 自己判断，你随时可改。 | `$eric-skills:model-routing 这个迁移用 Astra high + Sol xhigh 做 pair。` |
| `coordinate` | 多 agent 协作：单宿主 subagents 或你指定的多宿主 peers；handoff、文件所有权、交流记录。 | `$eric-skills:coordinate 你是Claude会话B，负责独立只读审查；在.agents/task.md的B段写发现，由我验收。` |

此前采用的高影响团队流程仍要求两位不同的非作者 broad reviewer 做一轮初审，
具体用户/项目要求优先。

## 写作与解释入口

| Skill | 功能与适用时机 | 示例 |
| --- | --- | --- |
| `writing` | 任何给人读的文字：对话里的简短解释、docstring、README、设计文档、报告、PR。先定读者和用途，写完按 revision 清单改掉机器腔。 | `$eric-skills:writing 用我能记住的方式讲这份 RGB-D 研究的结论，我要决定是否开始修复。` |
| `explain-deep` | 需要真正弄懂、能拿来推理。先核对内容；按你的要求一次性讲透或辅导式追问。 | `$eric-skills:explain-deep 讲透这个传感器为什么用光轴 Z 表示 depth；我想先通过几个问题找出哪里没懂。` |

`explain-deep` 可以一次讲清，不要求练习题；你说“直接告诉我”时直接给答案和
理由。当次表现只是当前观察，不能证明长期掌握。设计依据见
[解释依据与取舍](explanation-sources.md)。

## CogFree 的 28 个认知方法

这些是 `cogfree` 入口内部的操作名和参考，不是额外的公开 skill。调用示例：
`$eric-skills:cogfree compare 比较两个方案`。其余宿主按上方的原生语法调用。

| 类别 | 方法 | 适用时机 |
| --- | --- | --- |
| 理解 | [restate](../skills/cogfree/references/restate.md) | 继续前先复述并确认当前意图。 |
| 理解 | [clarify](../skills/cogfree/references/clarify.md) | 必要答案无法从上下文或来源找回时，只问一个影响最大的澄清问题。 |
| 理解 | [grill](../skills/cogfree/references/grill.md) | 用户想进行访谈式追问或持续挑战提案时，逐轮探查。 |
| 理解 | [reconstruct](../skills/cogfree/references/reconstruct.md) | 通过重建一个概念为何被发明来学习它。 |
| 检查 | [state](../skills/cogfree/references/state.md) | 恢复当前讨论的状态。 |
| 检查 | [unknowns](../skills/cogfree/references/unknowns.md) | 还不清楚缺什么材料或证据时，整理决策相关的未知。 |
| 检查 | [assumptions](../skills/cogfree/references/assumptions.md) | 找出提案或结论的重要假设，并选择需要核验的部分。 |
| 检查 | [open](../skills/cogfree/references/open.md) | 找出当前思路中仍未解决的重要问题。 |
| 检查 | [timeline](../skills/cogfree/references/timeline.md) | 按有意义的阶段重建思路如何演变。 |
| 检查 | [diff](../skills/cogfree/references/diff.md) | 识别讨论中的想法有哪些变化。 |
| 转换 | [abstract](../skills/cogfree/references/abstract.md) | 从当前思路找出有用的一般模式或原则。 |
| 转换 | [ground](../skills/cogfree/references/ground.md) | 用机制、例子或情境让抽象想法具体化。 |
| 转换 | [compress](../skills/cogfree/references/compress.md) | 缩短过长上下文，同时保留目标、决定、版本和证据。 |
| 转换 | [reframe](../skills/cogfree/references/reframe.md) | 从不同表示或视角探索当前问题。 |
| 转换 | [compare](../skills/cogfree/references/compare.md) | 按用户限制和具体标准比较多个可行方案。 |
| 转换 | [synthesize](../skills/cogfree/references/synthesize.md) | 把重要想法综合成连贯模型。 |
| 转换 | [transfer](../skills/cogfree/references/transfer.md) | 把当前洞见迁移到其他问题、领域或情境。 |
| 评估 | [challenge](../skills/cogfree/references/challenge.md) | 为候选设计、计划或结论寻找强反例和具体失效案例。 |
| 评估 | [prediction](../skills/cogfree/references/prediction.md) | 把解释或设计假设转为能与替代解释区分的观察。 |
| 评估 | [test](../skills/cogfree/references/test.md)（别名：`test-idea`） | 用有区分力的例子或实验检验假设或心智模型；软件回归测试使用独立公开入口 `test-behavior`。 |
| 评估 | [verify](../skills/cogfree/references/verify.md) | 用源码、测试或运行证据核对重要说法，并说明证据实际能证明什么。 |
| 续接 | [branch](../skills/cogfree/references/branch.md) | 识别继续探索当前思路的有意义方向。 |
| 续接 | [anchor](../skills/cogfree/references/anchor.md) | 将漂移的工作或扩大的审查拉回用户已同意的结果和约束。 |
| 续接 | [checkpoint](../skills/cogfree/references/checkpoint.md) | 长任务暂停、换上下文或换负责人时，保存可恢复的交接。 |
| 执行 | [next](../skills/cogfree/references/next.md) | 找出继续当前思路的候选下一步。 |
| 执行 | [prioritize](../skills/cogfree/references/prioritize.md) | 按对当前目标的价值和依赖关系排序竞争问题或行动。 |
| 执行 | [act](../skills/cogfree/references/act.md) | 把当前回答转成清楚、可立即执行的下一步。 |
| 执行 | [delegate](../skills/cogfree/references/delegate.md) | 为独立工作准备有明确职责、输入、交付物和验证方式的 brief；本身不启动 agent。 |

`cogfree test`（也可用原本地名 `cogfree test-idea`）检验假设；软件行为测试
使用 `test-behavior`。`cogfree prediction` 提出可观察的区分标准。
`cogfree delegate` 只准备交接 brief；实际是否分工、由谁执行以及共享记录位置
仍由用户授权和项目角色决定。`cogfree clarify` 与 `cogfree grill` 也不会自动
插入每个任务。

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

通常给 Codex 一个 `develop` 请求完成交付，或让它以 `develop` 的 bounded mode 承担已分配的实现；独立 Claude Code 会话
使用 `code-review`，按需深入设计或状态；Antigravity 中的 Gemini 使用 `writing`。较复杂的前期
决策先选 `deep-research-planning`，简单修改可直接开始。谁承担独立研究
评估，也可在该任务里明确指定，但必须是实际可用的独立会话。

写作若涉及同一源文件的 docstring，需要先完成编辑权交接。技能选择、工具
选择和文件所有权是三个决定；不要因换了工具就以为文件可以同时改。
详细交接格式见[多工具协作](multi-agent.md)。

大工作流之间的交接、四层测试和自动选择分支见[工程工作流](engineering-workflow.md)。
