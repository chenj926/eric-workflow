# 本地安装与更新

`skills/` 是维护源。安装会复制每个完整目录，包括 reference、asset、脚本
和 notice；直接复制单个 `SKILL.md` 会漏掉研究 skill 的配置与辅助资源。
安装脚本需要 Python 3.10+，只用标准库。研究 skill 的可选配置 helper
原目标为 Python 3.12，本次在 Python 3.13 验证；阅读与使用流程本身不依赖它。

## 当前机器已有同名安装

2026-10-24 核对时，Codex 和 Claude Code 的用户目录里已有完整旧版
`deep-research-planning` 及13个本集合中的同名思考 skills。研究 skill 当时
与原 fork 的8个文件逐一相同。新仓库此前的21个入口尚未全局安装。

所以第一次切换到本集合时，不应盲目覆盖已有目录。下面使用显式备份模式：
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

确认预览目标后，安装全部22个：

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

Codex 使用 `~/.agents/skills/`；Claude Code 使用 `~/.claude/skills/`。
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
