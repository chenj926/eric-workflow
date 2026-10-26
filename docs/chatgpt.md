# 在 ChatGPT 使用 Eric Skills

0.3.1 包含 15 个公开 skills：`cogfree` 收纳 28 个认知方法，其余
14 个工程、研究、审查、协作、写作和解释入口保持独立。根目录 `plugin.json` 是
通用插件入口，`.codex-plugin/plugin.json` 与 `.claude-plugin/plugin.json`
保留宿主兼容性。没有新增 MCP 服务，也不因为打包而获得额外的数据或工具权限。
源码结构、账号安装和聊天中的实际调用需要分别核验。

OpenAI 当前支持在 ChatGPT 插件中分发 skills，并可在 Chat 或 Work 中通过
`@` 选择已安装插件。通用格式采用根目录 plugin.json；本地/仓库市场与
账号内的插件分发不是同一个安装状态。依据：
[通用插件格式](https://developers.openai.com/plugins/build/plugins)、
[ChatGPT skills](https://learn.chatgpt.com/docs/build-skills)。

## 当前账号入口与发布包

2026-10-25 首次在本机核对一致的 ChatGPT 账号中创建并安装
[Eric Skills 0.2.0](https://chatgpt.com/plugins/Plugin_73e8ec7aa51c8191a26daa5237d62652?open_in_app)。
创建请求指定 PRIVATE、无共享对象；插件出现在个人 Created by me 目录，
远端返回 installed/enabled，列出全部26个入口。下载回来的完整 skills 与
维护源逐文件一致。这是 0.2.0 的历史核对记录：证明当时的注册、安装和内容
完整；不能证明后续版本已更新，也不能代替新聊天中的实际调用检查。

个人目录与 workspace 分享是不同路径。这个账号没有 active workspace，
workspace 的分享列表和权限更新接口不能用于证明个人插件不存在或未安装。
维护时应检查正确的个人目录，不为分享而更改账号或公开插件。

本次上传含多个宿主兼容清单的整仓包时，服务端返回
`Expected a single plugin archive`；只保留一个根 plugin.json 的通用包后
上传成功，26个 skills 及其资源没有改变。因此，ChatGPT 发布副本只导出
通用入口，不包含本地 marketplace 和宿主兼容清单。维护仓库仍保留它们。

从已提交的仓库导出，例如：

```bash
git archive --format=zip --prefix=eric-skills/ \
  --output=/tmp/eric-skills-chatgpt.zip HEAD -- \
  plugin.json skills docs README.md LICENSES scripts tests AGENTS.md
```

这是打包命令，不会自行上传或安装。更新时应沿用同一个个人插件，并对照
源码目标检查版本、15 个公开入口、`cogfree` 中的 28 个方法引用及资源；不要
把28个方法建成独立技能，也不要重新创建同名插件。更新后的账号状态和 GUI
发现仍需单独核验。

## Ubuntu 本地安装与 ChatGPT 账号安装

Codex 中安装 eric-skills 只建立本地安装状态；还应检查实际发现的技能列表，
并在新会话中试用，分别确认加载与执行。若 ChatGPT desktop 使用
同一台机器的本地市场，可按官方说明刷新应用并从该市场安装、开新会话测试。
浏览器或手机中的 ChatGPT 不会因为 Ubuntu 上复制了目录就自动完成账号安装。

账号内私有创建有两条路径：支持私有保存/分享的宿主可以把已完成的包保存到
同一账号的个人插件目录；也可以使用 Plugin Creator，前提是当前 workspace
允许创建插件且 Plugin Creator 可用。前者应保留 PRIVATE 可见性和空共享
对象，并检查保存后返回的真实记录；本地市场安装本身不会执行这一步。
官方的 Plugin Creator 流程接受任务说明和参考材料，新 workspace
插件开始时为 private；完成后仍需检查实际可见性与入口。
[创建流程](https://learn.chatgpt.com/docs/build-plugins)

如果采用 Plugin Creator，把交付的 Eric Skills 包作为参考材料，并给它以下要求。具体
导入方式以该工具当时支持的接口为准；普通聊天附件本身不等于插件安装。

```text
创建或更新我的私有插件 Eric Skills，技术名称 eric-skills。
以提供的 eric-workflow 仓库/包为唯一技能源码，按源码保留15个公开入口：
`cogfree` 和另外14个独立 skill。保留 `cogfree` 的 SKILL.md、28个方法资源，
以及其他入口各自的 SKILL.md 与引用资源；不要把28个方法扩成独立入口，
也不要只提炼成一个总提示词。默认入口是 workflow；deep-research-planning、
develop、decide、coordinate、coordinate-dev 及其他技能仍可单独选择。
保留原有职责、验收、用户授权和真实证据边界。
保持 private，不发布公共目录，不新增 MCP 服务或连接权限。
创建后列出实际注册的技能，与包内目录逐项对照，报告缺失或不支持的项。
```

创建并安装后，在新聊天中选 `@Eric Skills`，再说“用 workflow 完成这个
任务”，或者直接选你需要的 skill。ChatGPT 的选择界面与 Codex 的
`$eric-skills:workflow`、Claude 的 `/eric-skills:workflow` 是不同入口，
不假定它们有完全相同的输入语法。

## 每个方法可移植，执行证据取决于当前工具

| 工作 | ChatGPT 中如何使用 | 不能仅凭安装声称完成的部分 |
| --- | --- | --- |
| 思考、比较、写作与解释 | 用提供的资料和当前可访问来源执行相应方法。 | 没有访问到的源码或事实。 |
| 研究与计划 | 用实际检索/实验工具调查，按配置记录和评估。 | 没有独立 agent 时不能声称完成独立评估轮次。 |
| code-review 与测试设计 | 检查上传或已连接的代码、diff、契约和测试。 | 未运行的测试、真实 DB 或设备验收。 |
| develop | 有可写项目和执行工具时实现验证；否则完成当前可做的分析/产物并指出执行缺口。 | Ubuntu 文件被修改、命令已执行或代码已发布。 |
| coordinate-dev | 进入指定角色，用真正共享的记录或授权工具交接。 | 自动启动本地 Codex/Claude/Gemini、收到 peer 确认。 |

这种检查是执行前确认实际能力，不是把每个任务变成审批流程。已有授权和
可用工具足够时继续工作；必需能力缺失则明确保留该验收缺口。

## 账号内验收

检查插件实际为 private；目录包含15个预期公开入口，且 `cogfree` 的28个方法
资源可读取；在新聊天中按宿主语法用 `cogfree` 加方法名调用一次内部方法，
不要假定支持 `eric-skills:cogfree:compare` 这种嵌套命令。再分别试一次
小改写、明确查证、指定三轮研究和无本地 shell 的开发请求。预期分别是
轻量处理、查证、有真实独立能力才计数、如实区分可完成工作与执行缺口。
以上是更新验收目标，不是已经完成的 GUI/账号验证。包结构和本地加载通过
不等于这些账号内检查已经通过。
