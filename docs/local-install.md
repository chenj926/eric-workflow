# 本地安装与更新

`skills/` 是维护源。安装会复制每个完整目录，包括 reference、asset、脚本
和 notice；直接复制单个 `SKILL.md` 会漏掉研究 skill 的配置与辅助资源。
安装脚本需要 Python 3.10+，只用标准库。研究 skill 的可选配置 helper
原目标为 Python 3.12，本次在 Python 3.13 验证；阅读与使用流程本身不依赖它。

## 统一插件入口：eric-skills

插件名为 `eric-skills`，私有 marketplace 为 `eric-workflow`。两个宿主的
清单都指向仓库根目录，读取唯一的 `skills/`。冒号由宿主添加，不写进
`SKILL.md` 的 `name`，也不改变技能目录名。

本机 Git 需要已经能读取 `https://github.com/chenj926/eric-workflow.git`。
在终端安装，不需要 sudo，也不需要在仓库文件中放密码或 token：

```bash
codex plugin marketplace add https://github.com/chenj926/eric-workflow.git
codex plugin add eric-skills@eric-workflow
codex plugin list --marketplace eric-workflow --json

claude plugin marketplace add https://github.com/chenj926/eric-workflow.git
claude plugin install eric-skills@eric-workflow --scope user
claude plugin list --json
```

刷新或开启新会话后，在 Codex 的技能选择器中查找 `eric-skills:`；例如
`$eric-skills:deep-research-planning`。Claude Code 使用
`/eric-skills:deep-research-planning` 或 `/eric-skills:design-review`。
完整插件 ID 中的 `@eric-workflow` 只用于安装管理，不是技能调用名称。

私有 Git marketplace 只分发已提交的文件；不要把带 `.work/` 等临时材料的
开发目录当作发布副本。插件安装不会删除旧的独立 skills 或其他插件；已有
`compare` 与 `eric-skills:compare` 可共存，调用时选择所需来源。

更新时先提交并推送维护源，两个插件清单的版本号应一致并递增。然后刷新
marketplace 并重新安装或更新插件：

```bash
codex plugin marketplace upgrade eric-workflow
codex plugin add eric-skills@eric-workflow
claude plugin marketplace update eric-workflow
claude plugin update eric-skills@eric-workflow --scope user
```

本地开发可用 `claude --plugin-dir /path/to/eric-workflow` 临时加载；这会启动
Claude 会话。这里只给出命令，不代表已经替你运行模型。

格式依据：[OpenAI 插件包说明](https://developers.openai.com/plugins/build/plugins)、
[Claude Code 插件说明](https://code.claude.com/docs/en/plugins/create)。
Antigravity 官方已提供[插件目录](https://antigravity.google/docs/plugins)，
但本机 IDE 的 `插件名:技能名` 展示与调用尚未验证；目前按下节安装完整
skills，并在任务中点名所需技能，不承诺相同的冒号语法。

## 按 skill 目录安装

2026-10-24 再次核对时，Codex、Claude Code 和 Antigravity IDE 的用户
skills 目录均已有当时版本的22个入口；当前0.2.0版新增 workflow、develop、coordinate-dev 和 code-review，共26个。项目内可能
另有旧的同名入口；用户目录安装成功不代表项目级版本也已更新。

以下是安装独立 skills 的方式，不会产生插件命名空间。更新时使用显式备份模式：
不同内容的同名目录先移到指定备份位置，再安装；相同版本跳过；未选中的
其他 skills 不参与。不要同时让另一个安装器或会话修改这些目录。

从本仓库执行，`skill_backup_root` 每次更新使用新目录：

```bash
cd /home/wenhao/Documents/eric/eric-workflow
skill_backup_root="$HOME/.local/share/eric-workflow/backups/$(date +%Y%m%d-%H%M%S)"

python scripts/install.py --dest "$HOME/.agents/skills" --backup-dir "$skill_backup_root/codex" --dry-run
python scripts/install.py --dest "$HOME/.claude/skills" --backup-dir "$skill_backup_root/claude" --dry-run
python scripts/install.py --dest "$HOME/.gemini/antigravity/skills" --backup-dir "$skill_backup_root/antigravity" --dry-run
```

确认预览目标后，安装当前全部26个：

```bash
python scripts/install.py --dest "$HOME/.agents/skills" --backup-dir "$skill_backup_root/codex"
python scripts/install.py --dest "$HOME/.claude/skills" --backup-dir "$skill_backup_root/claude"
python scripts/install.py --dest "$HOME/.gemini/antigravity/skills" --backup-dir "$skill_backup_root/antigravity"
```

备份目录应位于同一文件系统，且在安装目录和源码之外。脚本拒绝已有备份
同名冲突及不安全路径。保留终端输出中的实际备份路径。每个宿主分别执行，
某个宿主失败不表示其他宿主也失败或全部完成。

这里使用 Antigravity IDE 的兼容用户目录。当前机器已发现
`.antigravity-server` 的1.23.2组件；终端 PATH 中没有独立的 `agy` 命令。
新版官方文档同时列出 `~/.gemini/config/skills/` 与兼容的
`~/.gemini/antigravity/skills/`。两处选一处维护，安装后检查界面实际发现的
目录，不把服务器文件存在当作模型调用成功。[Antigravity 官方路径说明](https://antigravity.google/docs/skills)

独立 skills 的用户目录：Codex 使用 `~/.agents/skills/`；Claude Code 使用
`~/.claude/skills/`。
这些是本地用户目录，不代表云端会话已安装。
[Codex 文档](https://developers.openai.com/codex/skills/)、[Claude Code 文档](https://code.claude.com/docs/en/skills)

## 只安装几个或安装到项目

例如只为 Claude 加两个审查入口，为 Antigravity 加写作入口：

```bash
python scripts/install.py --dest "$HOME/.claude/skills" --skill design-review --skill state-review
python scripts/install.py --dest "$HOME/.gemini/antigravity/skills" --skill write-docs
```

如已有不同版本，添加本次独立的 `--backup-dir`；未提供该选项时安装器会
报冲突并停止。只在一个项目使用时，把 `--dest` 换成该项目的
`.agents/skills` 或 `.claude/skills`。已有用户级同名版本时先解决来源选择，
避免同时维护两份并误判宿主加载的是哪份。

## 发现与调用

安装后开启新会话，确认列表里的 skill 来自刚安装的目录。Codex 输入
`$deep-research-planning`；Claude Code 输入 `/deep-research-planning`。
Antigravity 在 Customizations 中检查技能，然后明确要求“使用
deep-research-planning skill”。也可以先给出完整 `SKILL.md` 路径。

文件复制验证与宿主发现是两层检查；后者需要在对应应用确认。多轮研究还
需要真实独立的评估会话和已核实的模型能力，安装不会自动建立跨厂商连接。

## 更新与恢复

更新源码后，再以新的备份目录运行相同安装命令。先把需要保留的安装副本
修改合回源码；不要让两个仓库同时更新同一份个人安装。

磁盘/I/O 错误可能留下部分新副本，安装器不承诺整批事务回滚。需要恢复时，
先停止使用该 skill，检查备份完整，把出错的新目录移到另一个临时位置，
再把备份的整个同名目录移回原安装位置。不要把备份内容覆盖合并到半装目录，
也不要直接删除备份。恢复后重新开启会话确认来源。
