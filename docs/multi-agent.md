# 一个编码宿主与多个工具如何协作

Skill 描述方法，角色定义这次负责什么，宿主/模型决定在哪里执行。
`develop` 提供完整交付流程；`coordinate-dev` 把阶段工作接到实际参与的
agents/subagents；`coordinate` 让每位参与者进入用户指定的角色，到指定
位置交流。这三个职责互相配合。通常只调用 develop，它会按需要进入协作分支。
CogFree 的 `delegate` 操作只准备一份任务 brief；它不会创建 agent。是否分工、
参与者、权限和交流位置仍按用户指定的角色与授权决定；内部操作也不会重开
正在进行的研究或开发阶段。

## 单个 Codex 会话

完整交付可以只给一个请求：

```text
$eric-skills:develop
完成 TASK.md 中的功能。允许你按现有路由规则使用内部 subagents；
你负责架构和整合，独立检查返回的实际代码与测试，按项目要求安排非作者审查。
```

主 agent 是持续参与的技术负责人：亲自读关键材料、形成问题与假设、制定和
修订计划、判断架构边界与接口，并检查最终组合是否满足要求。子 agent 承担
有边界的调查、实现或验证，主 agent 保留跨分支判断与整合责任。

派发前先明确问题、输入、权限和验收条件；派发后继续有用的独立研究、设计
或检查。返回时读实际产物，对重要结论查原始证据，指出具体缺口并要求补证、
复现或修正，随后决定是否接受以及如何调整计划。主 agent 的交付应包含自己
对问题和结果的判断，不能只转发汇总、比较模型意见或报测试数量。无需重复
子 agent 的每一步，也不设置主 agent 必须写多少代码的配额；没有可独立推进
的工作时可以等待。亲自写出的候选仍遵守既定非作者审查；最终验收权按你
指定的角色保留。多宿主参与者只在各自授权职责内承担这些责任。

小而紧密关联的改动自己完成；
已授权分工时，可把有明确输入/输出、文件范围和停止条件的独立工作交给
subagent，例如调查依赖、实现一个边界清楚的组件、在独立文件写测试。
不按 skill 数量或文件数量机械拆 agent，也不让开发和 docstring 作者同时
改同一个源文件。主 agent 始终沿用你当前选择的模型和推理强度；以下规则
选择子 agent。

## 子 agent 的模型选择

这是自动生效的默认值，由主 agent 判断任务并选择，你不用每次确认模型和
effort。具体派发前解析成实际参数，是执行要求，不是让你手动填表。

| 子任务 | 使用方式 |
| --- | --- |
| 最简单、最直接，输入和检查都明确 | 最新可用 Luna，`max`。例如抽取指定字段、执行给定检查、机械替换。 |
| 有界、中等周期或中等复杂度，依赖关系明确 | 最新可用 Terra，`max`。例如按稳定契约实现组件，或调查范围明确的故障。 |
| 长周期、紧密耦合，需要持续判断 | 最新可用 Sol，`xhigh`。例如协调不断变化的跨模块契约，或调查相互影响的多个假设。 |
| 具体难题确有额外推理需要 | 最新可用 Sol，`max`。例如尚未解决、难以验证的不变量或代价高昂的失败；说明为什么需要更深推理。 |

先看依赖耦合、未知程度、失败后果和验证难度，再考虑预算、成本与延迟。
时间长、文件多或名称里有“review”本身都不决定档位：大量机械修改仍可能
直接，短小的并发修改也可能需要 Sol 或主 agent 亲自处理。不要为了便宜
惯选 Terra，也不要为了安心惯选 Sol/max；不用配额，也不要求先让低档失败。
问题解决后，后续有界工作可以回到 Terra 或 Luna。

“Latest”取当前宿主实际可用的最新版，启动前解析成具体 ID，并把模型和
effort 一起记录。版本号不靠字符串排序猜，也不从旧文档抄。例如本次维护
会话在 2026-10-26 观察到的路由是 `gpt-6-luna/max`、
`gpt-6.1-terra/max` 和 `gpt-6.1-sol/xhigh`；这是当次能力记录，未来仍需解析，
Sol/max 也须核对宿主是否支持。Terra 不可用时，在预算与约束允许时，让
Sol/xhigh 处理有界工作；Sol 不可用时，主 agent 可保留困难的耦合主线，把
适合的有界部分交给 Terra，不能悄悄把整个未解决的难题降档。明确锁定的
模型和 effort 仍须遵守；独立能力缺口要报告，不能声称已通过对应验收。

在你明确指定的模型限制、预算、权限和验收要求内，选择顺序是：
**这次派发的覆盖值 → 这个任务的设置 → 上表默认值**。主 agent 可随新证据
调整下一次派发；一次覆盖只影响那次调用，不会把默认值永久改掉。你明确
锁定的模型或 effort 不能被擅自降低；你也可以随时修改这些设置。已经启动的
子 agent 使用启动时的参数；要换模型需另一次调用，并计入原有预算。

你通常选择 Astra 作为主 agent；“Astra 帮忙”或“Astra 裁决”表示当前主 agent
直接调查、建立契约、执行区分性检查或整合结论，不要求另启 Astra 子 agent，
也不改变你当前选择的主模型或推理强度。长期项目可由 Sol 跟进耦合主线，
Terra 处理边界稳定的部分。主 agent 亲自写出的方案仍需满足既定非作者审查。

Deep-research-planning 的默认配置可以保留 `model: auto` 和
`reasoning_effort: auto`。这只是有界工作配置的确定性回退：解析器先选可用的
Terra/max，再选可用的 Sol/xhigh；它不理解任务难度，也没有成本模型。耦合
工作由主 agent 指定 `latest_sol` 和 `xhigh`，具体难题有充分理由时指定
`latest_sol` 和 `max`；最直接的角色可指定 `latest_luna`。只覆盖模型时，
effort 会采用新模型家族的默认值；已有用户明确要求的 effort 则必须一并传入。
具体参数见[研究配置说明](../skills/deep-research-planning/references/configuration.md)。

有具体理由需要对抗式审查时，先让 Terra/max 和 Sol/xhigh（或有理由的
Sol/max）分别看相同要求、候选和原始证据，各自形成判断。再在有限预算内
对双方的重要主张和分歧对称追问，寻找反例、遗漏的前提或能区分争议的检查；
原来的两个子 agent 可以回答，只有确有缺口才需要新评论者。允许没有异议，
不为“对抗”编造问题。

当前主 agent 检查或复现争议主张，根据实际产物与证据裁决；可先用 A/B
匿名比较结论，另保留模型归属以追溯。不能因 Sol 档位、篇幅、信心或与自己观点相似而
偏向它：结论可能支持 Terra、支持 Sol、结合两者，或因证据不足而保留争议。
两个模型一致不等于事实正确。必要修复仍须经过既定非作者审查，由你指定的
验收人负责最终验收。所有调用和追问共享有限预算，不自行增派，具体问题
解决或达到限制后停止。

这套规则不自动改 Codex/Claude/Gemini 的分工，也不使宿主获得其他厂商模型。
若宿主不支持指定模型或 effort，应说明限制并复用已授权的替代方式；没有
独立审查能力时不能把主 agent 自查算作独立评估。规则与示例见
[coordinate-dev 的模型选择说明](../skills/coordinate-dev/references/model-routing.md)。

## 检查子任务结果

需要独立评估时，非作者读取原始任务、实际代码和测试证据，使用 code-review
作完整审查，必要时深入架构或状态。主 agent 检查返回的实际产物；worker
自称完成不代表通过。内部 worker 不自行再启动下一级，除非获得明确授权。

例如实现地图绑定更新：主 agent 先确定 null、partial、replace 和失败行为，
把边界清楚的实现交给 A1，把独立判据的测试交给 A2；接口未确定时不让两者
各自猜测。A1、A2 在不重叠文件工作，返回后由主 agent 检查并整合，再把组合
产物交给非作者审查。若自己完成更快、更清楚，直接做即可。

## Codex、Claude、Gemini 已经是不同会话

由你指定实际参与者、角色、职责、交流位置与验收人。偏好可以是 Codex
开发、Claude 独立评估、Antigravity 中的 Gemini 写作；谁协调是另一个
可选分工，不是默认附加给开发者的角色。

每个宿主也可以在授权与工具能力范围内使用自己的 subagents：

```mermaid
flowchart TD
    U[你：任务、角色、交流位置与最终验收] --> A[Codex A：开发与整合]
    U --> B[Claude B：独立审查]
    U --> C[Gemini C：文档]
    A --> A1[实现子任务]
    A --> A2[独立测试子任务]
    B --> B1[架构与契约检查]
    B --> B2[测试与异步检查]
    C --> C1[使用说明]
    C --> C2[获交接后的 docstring]
    A1 --> A
    A2 --> A
    B1 --> B
    B2 --> B
    C1 --> C
    C2 --> C
    A <--> R[指定的共享任务记录]
    B <--> R
    C <--> R
```

图里的子任务只是可选示例，实际需要才创建。Claude 检查自己子任务的原始
发现，再写 B 的评审结论；Gemini 检查文档与真实接口是否一致，再交付 C 的
结果。Codex 不能替他们关闭发现，也不能给他们的 subagents 重新派活。
两个专项检查不自动算两位完整 broad reviewer；按实际审查范围和既定要求计数。
宿主没有可用 subagent 工具时，可直接完成自己职责内的工作；指定的独立
reviewer 不可用则保留验收缺口，不能通过换成作者自查来补齐。

分别发给各会话，例如：

```text
你是 Codex A，负责开发 src/store.py 及 tests/test_store.py。
用 eric-skills:develop 推进你负责的部分；在 .agents/task.md 的 A 段交流。
允许按现有路由规则安排 A 的内部 subagents，由你检查和整合后交给 B。
不要代写 B 的评审结论；最终由我验收。
```

```text
/eric-skills:coordinate-dev
你是 Claude B，负责独立只读评估。
读取 .agents/task.md，先形成验收判断，再用 code-review 检查当前实现。
允许安排你自己的只读 subagents，检查他们的原始证据后形成自己的结论。
把有证据的发现写在 B 段；A 修复后复查受影响部分。
```

```text
使用 coordinate-dev，以 write-docs 完成已分配的写作阶段。
你是 Antigravity / Gemini C，负责 docs/persistence.md。
若当前宿主支持且已有授权，可使用自己的写作 subagents；否则直接完成。
在 .agents/task.md 的 C 段交流。源文件 docstring 等 A 交接编辑权后再改；
技术承诺不明确时提问，不自行改运行逻辑。
```

这里路径与会话标签是例子，应替换为用户实际指定的值。完整任务/角色配置
见[通信模板](../skills/coordinate/assets/communication.md)。已有等效记录继续
使用，不要求每项小任务新增一套 Markdown。

`coordinate-dev` 只选择当前阶段需要的工作和交接，不重新启动 develop。
每个子任务至少带上目标/契约、输入、允许的文件与操作、输出、验收证据和
停止条件。子任务状态从 running 到 returned，再由所属宿主检查成 checked；
独立评审与最终验收仍有各自的 owner。子任务默认向所属宿主汇报，只有明确
授权时才直接写共享记录，避免多人同时修改汇总。

每位 agent 在开始、交接、依赖阻塞、共享文件编辑和完成前读取相关更新，
按约定写自己的段落。reviewer 拥有自己的 findings，开发者写自己的回应，
验收人记录结论。明确授权的共享文件可直接交流，无需强制经过开发者转述。
读写共享文件不等于自动唤醒或通知另一个会话；若无法共享访问或没有消息
工具，就准备交接稿由你转发。不要假装另一个厂商已经运行或已收到消息。

一次广义代码审查可覆盖架构、状态、代码和测试。此前采用的高影响团队流程
保留两位不同的非作者 broad reviewer 做一轮初审，具体用户/项目要求优先。
普通任务按风险处理；不能拿作者自查或写作润色替代要求的独立审查。
后续按具体修复复查，不默认层层增加专家或要求重复完整评审。

## 调用与安装位置

Codex/Claude 推荐安装 `eric-skills` 插件，调用分别为
`$eric-skills:develop`、`/eric-skills:code-review`。安装和更新命令见
[本地安装](local-install.md)。以下是独立 skill 目录，不会添加插件前缀：

| 宿主 | 项目目录 | 用户目录 | 调用/发现 |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$skill-name` 或按描述选择 |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/skill-name` 或按描述选择 |
| Gemini CLI | `.agents/skills/`，兼容 `.gemini/skills/` | `~/.agents/skills/`，兼容 `.gemini/skills/` | `/skills list`、`/skills reload` |
| Antigravity App / IDE | `.agents/skills/` | `~/.gemini/config/skills/`；IDE 兼容 `~/.gemini/antigravity/skills/` | App 支持 `/skill-name`；IDE 可检查 Customizations 并点名 |
| Antigravity CLI | `.agents/skills/` | `~/.gemini/antigravity-cli/skills/` | `/skill-name` |

CogFree 内部方法使用所属入口加方法参数，而不是以独立的 `$skill-name` 调用：
Codex 输入 `$eric-skills:cogfree compare ...`，Claude Code 输入
`/eric-skills:cogfree compare ...`，Antigravity 输入 `/cogfree compare ...`。
不要假设存在 `eric-skills:cogfree:compare` 这样的嵌套命令。

路径依据：[Codex](https://developers.openai.com/codex/skills/)、
[Claude Code](https://code.claude.com/docs/en/skills)、
[Gemini CLI](https://geminicli.com/docs/cli/skills/)、
[Antigravity](https://antigravity.google/docs/skills)。版本可能影响实际发现；
不要在多个路径维护不同版本后猜测加载来源。远程工作区要确认 agent 读取
哪台机器，GUI 可用不表示当前终端有独立 CLI。

Antigravity App/IDE 由安装器复制到 `~/.gemini/config/plugins/eric-skills/`，
生成 Google 的 manifest。聊天按具体技能名调用；不假定支持插件冒号入口。
安装文件存在、宿主发现入口、实际模型执行是不同证据，不要互相替代。

## 版本与验收

交接原始要求、实际 diff、新文件、测试命令及结果。commit 加相应 dirty 和
untracked 内容、一个 patch 或明确版本标签通常足够；无需默认生成 SHA-256
清单与归档。如果评审时开发继续修改相同文件，暂停编辑或保留简单稳定副本，
之后只标明变化部分。不要把 .env、账户数据或无关源码放进交接材料。

作者回应是 addressed；指定 verifier 检查修复后才是 verified。独立上下文
和不同厂商都不能保证没有偏差；让判断来自原始要求与实际产物，并保留不同
结论。最终验收归指定 owner，测试通过或某位 agent 说完成都不能越过它。
