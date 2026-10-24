# Codex、Claude Code 与 Gemini 的协作

把三件事分开：skill 描述怎么工作；角色定义这次负责什么；宿主和模型决定
在哪里执行。你偏好的组合可以固定在任务记录里：Codex 开发，Claude Code
独立审查，Gemini 写作。Gemini 可以运行在 Antigravity，也可以单独用 CLI。

同一份 `SKILL.md` 可分发给不同宿主。加载 skill 不会自动连接另一家服务，
各会话也不会自动共享聊天历史。先用独立会话与明确交接完成流程；需要持续
自动调度时，再为真实的 CLI、认证、权限和失败处理建立适配。

## 放在哪里

以下路径按 2026-10-24 查阅的官方文档整理。表中目录下放完整的
`<skill-name>/SKILL.md` 及其相对资源；宿主升级后以其发现结果为准。
已有同名旧安装时，先按[本地安装](local-install.md)的备份流程切换；
每个入口的作用与例句见[使用手册](skill-guide.md)。

| 宿主 | 项目目录 | 用户目录 | 调用/发现 |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$skill-name` 或让模型按描述选择 |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/skill-name` 或按描述选择 |
| Gemini CLI | `.agents/skills/`，也支持 `.gemini/skills/` | `~/.agents/skills/`，也支持 `~/.gemini/skills/` | `/skills list`、`/skills reload`，明确要求使用指定 skill |
| Antigravity App / IDE | `.agents/skills/` | `~/.gemini/config/skills/`；IDE 兼容 `~/.gemini/antigravity/skills/` | App 支持 `/skill-name`；IDE 可从 Customizations 检查，并在任务中点名 |
| Antigravity CLI | `.agents/skills/` | `~/.gemini/antigravity-cli/skills/` | `/skill-name` |

路径依据：[Codex](https://developers.openai.com/codex/skills/)、
[Claude Code](https://code.claude.com/docs/en/skills)、
[Gemini CLI](https://geminicli.com/docs/cli/skills/)、
[Antigravity](https://antigravity.google/docs/skills)。Antigravity 当前文档使用
`.agents/skills`，并说明兼容旧 `.agent/skills`。Gemini CLI 同层级的
`.agents/skills` 优先于 `.gemini/skills`，避免在两个位置维护不同版本。

在当前 Ubuntu 工作机使用 Antigravity，可以选择目标项目的 `.agents/skills`，
或它的用户目录。GUI 可用不表示当前终端一定有 `agy` 或 `antigravity` 命令。
不要把找不到 CLI 误报成没有安装应用。远程工作区则应确认 agent 实际读取
哪台机器的工作目录，不能假设本机用户目录自动同步。

从本集合根目录安装；把目标路径换成实际项目：

```bash
python scripts/install.py --dest /path/to/project/.agents/skills --skill decide --skill coordinate --skill implement --skill test-behavior --skill write-docs
python scripts/install.py --dest /path/to/project/.claude/skills --skill design-review --skill state-review --skill test-behavior
```

如需 Antigravity IDE 的用户级写作入口，使用与本地安装指南一致的兼容目录：

```bash
python scripts/install.py --dest "$HOME/.gemini/antigravity/skills" --skill write-docs
```

安装后开启新会话，或使用宿主支持的刷新方式，确认技能被发现。若未出现，
先明确让会话读取已安装的 `write-docs/SKILL.md`，再检查路径、工作区信任
和版本。不要仅凭文件复制成功宣称宿主已执行过该 skill。

## 一次实际交接

协调者可由当前 Codex 主会话承担，无需额外增加一个 PM agent。
在现有任务文档中使用[通信模板](../skills/coordinate/assets/communication.md)，
没有现成记录时再建立简短任务文件。

| 阶段 | Owner | 可写范围 | 交付物 |
| --- | --- | --- | --- |
| 开发 | Codex 会话 | 分配的实现和测试文件 | 变更版本、测试结果、未决问题 |
| 审查 | 独立 Claude 会话 | 默认只读 | 精确位置、影响、证据、关闭条件 |
| 修复 | 原开发 owner | finding 对应范围 | 修复后的版本与验证证据 |
| 写作 | Antigravity 中的 Gemini 会话 | 已交接的 docs/docstring 文件 | 清楚且技术含义不变的文字 |
| 接受 | 指定 acceptance owner | 决策记录 | 对最终版本的检查和限制 |

普通任务不必完整经历每一行。对于高影响迁移、协议或并发状态变更，采用
`coordinate` 的团队流程时指定两个独立 broad reviewer；可用两个隔离的
Claude 会话，或按任务配置选其他宿主。两个会话应各自看实际 artifact，
不能把同一作者的复述当成第二次独立判断。只有 writing 不算技术 review。

开发和写作若涉及同一 `.py` 文件，先让开发者停止编辑，再转交 docstring
范围。写作结束后检查 diff、doctest/directive 和技术承诺；受影响的结论要
复核，不要求无关内容重新走一遍全部流程。

## 可以直接用的提示词

发给 Codex（填入实际任务记录路径）：

```text
$implement 按 TASK.md 的任务与文件范围完成开发。保留已有改动；
给出确切 artifact 版本、相关测试结果和未验证边界，供独立 reviewer 接手。
```

发给独立 Claude Code 会话：

```text
/design-review 只读审查 TASK.md 指定的 artifact 和受影响调用方。
必要时结合 state-review 检查状态与资源。独立判断后给出有证据的 finding，
不要修改实现，也不要只确认作者的结论。说明你实际检查的版本和限制。
```

发给 Antigravity 中选定的 Gemini 会话：

```text
使用 write-docs skill。读取 TASK.md、对应源码与测试，改写已交接范围内的
docstring 和 documentation。让目标读者能理解并正确使用，保留参数、单位、
异常、状态和验收限制。只改文字；技术矛盾交还 owner，不自行改运行逻辑。
```

这里的 `TASK.md` 是待替换的示例名，并非要求每个项目新增该文件。

## 版本和完成条件

review 包含目标、约束、base、目标 commit，以及相关 dirty/untracked 内容。
`git diff HEAD` 不包含 untracked 文件，且相同 HEAD 下可能有不同 patch；
需要继续开发时，把本次审查材料冻结为带清单的 snapshot。不要把 `.env`、
账户数据或无关业务源码顺手打包给另一个宿主。

作者给出修复是 `addressed`；指定 verifier 看过修复后的材料才能记为
`verified`。工具不可用、认证失败、测试未运行要保留为真实状态，不能写成
另一家模型已经执行或真实系统已经验收。跨工具 prompts 可以保持精简，
但这些决定交接含义的信息不能省略。
