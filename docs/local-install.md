# 安装、覆盖更新与各宿主调用

`skills/` 是唯一维护源。0.4.0 包含 12 个 skills：`cogfree` 收纳
28 个认知方法，另外 14 个技能保持独立。安装完整目录，才能保留研究配置、
脚本和引用资源。
以下命令安装 Eric Skills，假定对应的 Codex、Claude Code 或 Antigravity
已经安装；目录安装脚本需要 Python 3.10+，只用标准库。

## 先确定 agent 在哪里运行

Ubuntu workstation、Windows 原生和 WSL2 是三个独立环境。Windows 的
`C:\Users\<用户名>` 与 WSL 的 `/home/<用户名>` 不自动共享 skills。
工具在 WSL 中运行就在 WSL 安装；工具在 Windows 原生运行就在 PowerShell
安装。IDE 的终端使用 WSL，不一定代表 agent 也在 WSL；以 agent 自己报告的
运行系统和用户主目录为准。[Codex Windows / WSL 说明](https://learn.chatgpt.com/docs/app/windows)

| 安装位置 | Ubuntu / WSL | Windows 原生 |
| --- | --- | --- |
| Codex 独立 skills | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |
| Claude Code 独立 skills | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
| Antigravity App / IDE 插件 | `~/.gemini/config/plugins/eric-skills/` | `%USERPROFILE%\.gemini\config\plugins\eric-skills\` |
| Antigravity 独立 skills（可选替代） | `~/.gemini/config/skills/` | `%USERPROFILE%\.gemini\config\skills\` |

同一个宿主选一种主要安装方式。独立 skills 没有插件命名空间；插件已提供
完整集合时，无需再复制一套同名独立 skills。Codex IDE 需要独立 skills 时可
保留它们，但调用时分清来源。项目中另有旧同名 skill 时，检查实际加载路径。

## Codex：个人插件或私有 Git marketplace 二选一

已经登录同一 ChatGPT 账号时，可在个人插件目录使用
[Eric Skills](https://chatgpt.com/plugins/Plugin_73e8ec7aa51c8191a26daa5237d62652?open_in_app)。
在 Codex CLI 的 `/plugins` 中检查 Created by me；新会话中选
`$eric-skills:workflow`、`$eric-skills:develop` 等入口，或用
`$eric-skills:cogfree compare ...` 调用一个认知方法。先确认个人来源在本机
启用，刷新插件列表并新建会话。账号目录的 installed 状态不能代替实际加载
检查。此前 2026-10-25 的 0.2.1 核对记录是：完成目录同步和显式启用后，确认
只有一套包含26个公开技能的个人插件。这是旧版本的历史证据，不表示
后续版本已安装或实际发现15个预期入口。
[插件说明](https://learn.chatgpt.com/docs/plugins)

需要由 Git 版本管理本机插件时，在当前环境的终端执行：

```bash
codex plugin marketplace add https://github.com/chenj926/eric-workflow.git
codex plugin add eric-skills@eric-workflow
```

更新同一 Git 安装：

```bash
codex plugin marketplace upgrade eric-workflow
codex plugin add eric-skills@eric-workflow
```

若个人插件和 Git 插件同时启用，可能出现相同的 `eric-skills:` 条目。
本机保留个人插件，并在本机 `~/.codex/config.toml` 明确启用：

```toml
[plugins."eric-skills@created-by-me-remote"]
enabled = true
```

这只设置本机 Codex 的加载策略。确认个人插件的技能能加载后，可移除重复
的本机 Git 安装；这不会卸载 ChatGPT 账号里的个人插件：

```bash
codex plugin remove eric-skills@eric-workflow
```

Codex IDE 的插件界面与 CLI/desktop 不同。若当前 IDE 不暴露插件入口，使用
下面的独立 skills 安装，再输入 `$workflow`，不要据此推断账号插件不存在。
[支持的插件界面](https://learn.chatgpt.com/docs/plugins)

## Claude Code：安装为命名空间插件

以下命令在 PowerShell、Ubuntu 或 WSL 中相同；必须运行在 Claude 所在环境：

```bash
claude plugin marketplace add https://github.com/chenj926/eric-workflow.git
claude plugin install eric-skills@eric-workflow --scope user
```

更新：

```bash
claude plugin marketplace update eric-workflow
claude plugin update eric-skills@eric-workflow --scope user
```

重启 Claude 会话后使用 `/eric-skills:workflow`、`/eric-skills:develop` 或
`/eric-skills:code-review`。调用 CogFree 内部方法时写成
`/eric-skills:cogfree compare ...`；`compare` 是 `cogfree` 的参数，不假定有
嵌套命令 `/eric-skills:cogfree:compare`。
[Claude 插件命令与命名空间](https://code.claude.com/docs/en/plugins)

## Antigravity：安装真正的插件目录

之前只复制到 `~/.gemini/antigravity/skills/` 的版本是独立技能，没有注册一个
名为 eric-skills 的插件。现在的安装器会生成 Google 所需的最小 plugin.json，
并从相同维护源复制全部技能和资源。OpenAI 与 Google 的 manifest 格式不同，
不能假定整仓根 manifest 可直接在所有宿主使用。

Ubuntu workstation 或在 WSL 运行的 Antigravity：

```bash
mkdir -p ~/src
git clone https://github.com/chenj926/eric-workflow.git ~/src/eric-workflow
cd ~/src/eric-workflow
python3 scripts/install_antigravity.py --dest "$HOME/.gemini/config/plugins/eric-skills" --replace
```

Windows 原生 Antigravity，在 PowerShell 中执行：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\src" | Out-Null
git clone https://github.com/chenj926/eric-workflow.git "$env:USERPROFILE\src\eric-workflow"
Set-Location "$env:USERPROFILE\src\eric-workflow"
py -3 scripts/install_antigravity.py --dest "$env:USERPROFILE\.gemini\config\plugins\eric-skills" --replace
```

已有仓库就进入它，执行 `git pull --ff-only`，然后重跑最后一条安装命令。
不要对已有目录重复 clone。`--replace` 更新不同的同名技能，移除它们内部的
过时文件，不留备份；其他插件不参与。可加 `--dry-run` 查看预检。

重载窗口或新建会话，在 Agent 面板的 Customizations 中查看 eric-skills 及
其技能；聊天调用具体技能，例如 `/workflow`、`/develop`、`/writing`，或
调用内部方法 `/cogfree compare ...`。
插件名本身不是一个名叫 `/eric skills` 的技能，也不承诺 Claude 的冒号语法
会在 Antigravity 中出现。若当前版本未显示斜杠建议，先在 Customizations
确认加载，再明确要求使用 workflow skill，或给出已安装的 SKILL.md 路径。
[Google 插件目录](https://antigravity.google/docs/plugins)、
[技能调用与目录](https://antigravity.google/docs/skills)

旧的全局 `~/.gemini/antigravity/skills/` 仍是兼容路径，但不要同时在那里
维护另一版本。迁移后只清理已经核对属于本集合的同名副本；其他技能保留。
2026-10-19 后旧 workflow 目录已不再索引，新增 legacy workflow 包装并不能
解决当前技能发现问题。[官方迁移说明](https://antigravity.google/docs/migration/workflows-to-skills/)

## 需要独立 skills 时，直接覆盖安装

例如 Codex IDE 或不采用插件的环境。从仓库目录执行，按实际宿主选择命令，
不必三条都运行：

```bash
python3 scripts/install.py --dest "$HOME/.agents/skills" --replace
python3 scripts/install.py --dest "$HOME/.claude/skills" --replace
python3 scripts/install.py --dest "$HOME/.gemini/config/skills" --replace
```

Windows PowerShell：

```powershell
py -3 scripts/install.py --dest "$env:USERPROFILE\.agents\skills" --replace
py -3 scripts/install.py --dest "$env:USERPROFILE\.claude\skills" --replace
py -3 scripts/install.py --dest "$env:USERPROFILE\.gemini\config\skills" --replace
```

仅更新一个技能时加 `--skill workflow`，可以重复指定。安装器先检查全部选中
来源和目标；相同内容跳过，其他未选中目录不变。`--replace` 与 `--backup-dir`
互斥；不带任一选项时仍拒绝覆盖不同内容。需要自愿保留备份时才使用
`--backup-dir <新备份目录>`，本人的日常更新采用 `--replace`。

这不是整批事务安装。若磁盘错误使某个目标缺失或只写了一部分，修复磁盘或
权限问题后，从完好的维护仓库重跑 `--replace`。没有备份时不声称可以恢复
被覆盖的本地定制；需要保留的改动先合回源码。

`install.py --replace` 只覆盖当前源码中选中的同名技能，不会删除已从源码
移除的旧独立目录。迁移到 `cogfree` 后，先更新安装并确认宿主发现预期的
12 个 skills、能读取 `cogfree` 方法资源，再逐个检查旧目录是否确实属于
该 Eric Skills 安装，之后才清理这些已确认的旧副本。目录名相似本身不是
归属证据；不要删除其他 CogFree 安装、其他项目副本或任何未核实目录，也
不要用通配符做整批清理。

升级到 0.4.0 时，以下旧目录已合并或改名，确认归属后可清理：`decide`（并入
`workflow`）、`implement`（并入 `develop` 的 bounded mode）、`coordinate-dev`
（并入 `coordinate`）、`explain-concise` 与 `write-docs`（并入 `writing`）、
`state-review`（成为 `code-review` 的 state lens）、`design-review`（由
`software-design` 取代）。

## 私有仓库与安装确认

每个环境的 Git 都需要读取私有仓库。已有权限直接运行上面的命令；尚未
登录时，可用 GitHub CLI 登录 chenj926，再让 Git 使用它：

```bash
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
```

Windows/WSL 的登录也可能独立。GitHub 认证使用浏览器、token 或 SSH key，
不把工作机 sudo 密码当作另一台机器的 GitHub 登录密码。

查看版本与入口：

```bash
codex plugin list --json
claude plugin list --json
```

Antigravity 当前没有可调用的本机 agy CLI，因此本次确认安装文件和 Google
manifest；实际 GUI 加载需在 Customizations 中核对。安装文件存在、宿主
发现技能和模型执行是三种不同证据。

官方路径参考：[Codex skills](https://developers.openai.com/codex/skills/)、
[Claude skills](https://code.claude.com/docs/en/skills)、
[Antigravity skills](https://antigravity.google/docs/skills)。
