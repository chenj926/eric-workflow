# External AI-tone checkers

Install each one separately, at user scope. These commands change the user's agent
configuration, so run one only when the user asks for that install.

| Skill | Source and license | Claude Code | Codex |
| --- | --- | --- | --- |
| `lieflat-less-ai-tone` | <https://github.com/larashero3-dotcom/lieflat-less-ai-tone>, CC BY-NC 4.0 | `git clone https://github.com/larashero3-dotcom/lieflat-less-ai-tone ~/.claude/skills/lieflat-less-ai-tone` | Clone into `$CODEX_HOME/skills/lieflat-less-ai-tone` |
| `humanizer` | <https://github.com/blader/humanizer>, MIT | `/plugin marketplace add blader/humanizer`, then `/plugin install humanizer@humanizer` | `npx skills add blader/humanizer --global --agent codex` |
| `academic-humanizer` | <https://github.com/AIScientists-Dev/academic-humanizer>, MIT | `git clone https://github.com/AIScientists-Dev/academic-humanizer ~/.claude/skills/academic-humanizer` | Clone into `$CODEX_HOME/skills/academic-humanizer` |
| `research-paper-writing` | <https://github.com/Master-cai/Research-Paper-Writing-Skills>, MIT | Copy the repo's `research-paper-writing/` folder to `~/.claude/skills/` | Copy it to `$CODEX_HOME/skills/` |

`lieflat-less-ai-tone` is non-commercial; for commercial use the user needs its paid
license.
