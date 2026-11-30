# Eric Skills

Twelve skills for doing research and engineering with coding agents. They run in Claude Code and Codex as the plugin **`eric-skills`**, and in Antigravity through an installer script. The agent picks the skills it needs at the start of a task and again at every branch point. When you name a skill, the agent treats that as a strong hint and still adds others that help.

[中文说明](README.zh-CN.md)

## How the skills work

Coding agents are capable, but they fail in predictable ways. They say a task is done without evidence. They delegate too much or too little. They apply a rule literally where it no longer fits. The skills are organised around those failures.

**The session you start owns the task.** It keeps the framing, the architecture, the integration and the final acceptance, and it keeps doing the core investigation while workers run. It hands out only bounded work and picks a tier from what it can observe: one agent working alone, one level of workers, or two levels when several large streams each split into parallel subtasks. Cheaper models take bounded, checkable work. Stronger models take coupled or high-consequence work.

**Finishing takes evidence.** There are four kinds of checks, and each catches different problems: running the work fresh, checking it against the spec item by item, reviewing design and code quality, and, for high-risk work or work the main agent wrote itself, an independent audit in a fresh context. A Stop hook runs the project's own checks on the files changed in the session before the agent is allowed to stop.

**Skills are tested on behaviour.** A skill is an intervention, so a change to one is judged by what agents then do. `scripts/run_scenarios.py` runs scenarios headless in Claude Code or Codex and scores the result. The scenarios cover both directions of failure: missing a real defect, and doing too much, such as launching subagents to fix a typo, or recommending the removal of a legitimate adapter because a design principle was misread. When agents keep making the same mistake, it becomes the cheapest durable check that prevents it: first a lint rule or a test, then a scenario, then a slot in a template, and only then a written rule. [AGENTS.md](AGENTS.md) records how the collection is maintained.

## The skills

| Skill | What it does |
| --- | --- |
| [workflow](skills/workflow/SKILL.md) | Entry point. Sizes the task and picks the next method at each branch point until the work is finished with evidence. |
| [cogfree](skills/cogfree/SKILL.md) | 28 cognitive methods. The agent uses the self-regulation group on its own when it is stuck, drifting, or about to declare completion. |
| [develop](skills/develop/SKILL.md) | Software delivery, either end to end or as a bounded job with a clear contract: design, implementation, tests, the four checks and docs. |
| [software-design](skills/software-design/SKILL.md) | *A Philosophy of Software Design* distilled into working judgment, used before coding, while coding and in review. |
| [test-behavior](skills/test-behavior/SKILL.md) | Writes only tests that catch a specific bug, at the level where the risk lives. |
| [code-review](skills/code-review/SKILL.md) | One complete review: task correctness, design, code quality, efficiency and tests, with a state lens for state bugs. |
| [perf-insight](skills/perf-insight/SKILL.md) | Finds per-iteration overhead on a hot path, fixes it without changing results, measures it and writes up the lesson. |
| [writing](skills/writing/SKILL.md) | Makes any text a person will read sound like a capable person wrote it: explanations, docstrings, READMEs, design docs, reports, PRs. |
| [explain-deep](skills/explain-deep/SKILL.md) | Deep explanation, either in one pass or as interactive tutoring. |
| [deep-research-planning](skills/deep-research-planning/SKILL.md) | Multi-round evidence gathering with independent evaluation. Full mode when you call it; a light mode when the agent calls it on its own. |
| [model-routing](skills/model-routing/SKILL.md) | Chooses the tier, models, effort and evaluators for delegated work, and what to do when a model is unavailable. |
| [coordinate](skills/coordinate/SKILL.md) | Multi-agent collaboration within one host or across hosts: roles, handoffs, file ownership, a shared record and independent judgment. |

[docs/skill-guide.md](docs/skill-guide.md) has the full index and invocation examples for each host. Most files under `docs/` are in Chinese.

## Model names in the routing rules

`model-routing` refers to Codex model families by name. Luna, Terra, Sol and Astra are the GPT model families offered in Codex, from lightest to strongest. In October 2026 they resolved to IDs such as `gpt-6-luna`, `gpt-6.1-terra` and `gpt-6.1-sol`. The skill tells agents to look up the newest version in the host's catalog rather than trust any fixed ID.

| Role | Codex | Claude Code |
| --- | --- | --- |
| Bounded worker: exploration, extraction, routine implementation with acceptance criteria | Luna | `haiku` |
| Judgment worker: ambiguous ownership, cross-module contracts, competing root causes | Terra | `sonnet` |
| Sub-coordinator, or long coupled high-consequence work | Sol | a depth-1 sub-coordinator in the two-level tier |
| Evaluator, read-only and in a fresh context | Astra | a fresh `sonnet`, or `opus` for design questions and high-consequence work |

## Install

As a plugin in Codex and Claude Code, which gives every skill an `eric-skills:` prefix:

```bash
codex plugin marketplace add https://github.com/chenj926/eric-workflow.git
codex plugin add eric-skills@eric-workflow

claude plugin marketplace add https://github.com/chenj926/eric-workflow.git
claude plugin install eric-skills@eric-workflow --scope user
```

Restart the host or open a new session afterwards. The plugin ships a SessionStart hook that injects a short routing note ([hooks/session-primer.md](hooks/session-primer.md)) after a new session, `/clear` or compaction, so the agent picks skills at each branch point without needing your own AGENTS.md. Codex asks you to review and trust the hook the first time, through `/hooks` in the CLI or Settings > Hooks in the desktop app, and again after an update changes the hook script.

Invoke a skill with `$eric-skills:develop` in Codex or `/eric-skills:code-review` in Claude Code. A CogFree method is an argument to `cogfree`, for example `/eric-skills:cogfree compare ...`.

For Antigravity, `scripts/install_antigravity.py` installs the collection as one plugin. To copy skills into any skills directory without the plugin prefix, use `scripts/install.py --dest DIR` (Python 3.10+, standard library only). [docs/local-install.md](docs/local-install.md) covers Windows, WSL and upgrades.

### The Stop hook

The hook in [hooks/agent_gate.py](hooks/agent_gate.py) runs the project's `.agents/check` on the files changed since the session started, and blocks the stop if the check fails. A repository has to opt in twice: it provides an executable `.agents/check`, and you list the repository's path in `${XDG_CONFIG_HOME:-~/.config}/eric-skills/gate-repos`. The second step matters because the hook runs with your permissions, so a cloned repository must not be able to run its own executable just because an agent edited a file in it. Blocks are capped per stop chain, so a check the agent cannot satisfy never traps it. [presets/](presets) holds a shared Ruff, Pyright and Semgrep setup for agent-written Python. Each Ruff rule group is there because agents kept producing the failure it names.

## Checking a change

```bash
python scripts/check_package.py
python -m unittest discover -s tests -p 'test_*.py' -v
python scripts/run_scenarios.py --host claude    # or --host codex
```

The first two check package structure, the installers and the hook. The third runs the behaviour scenarios in [tests/behavior/scenarios.json](tests/behavior/scenarios.json) against a real host. Run the affected scenarios before and after a skill change, and keep the change only if it fixes an observed failure or measurably improves the result. [docs/validation.md](docs/validation.md) has the details.

## Credits

- [Humanive / CogFree](https://github.com/Humanive/cogfree) for the split into cognitive operations. `cogfree` holds 28 of them, 14 with local engineering adaptations, and `deep-research-planning` started from a personal fork of its research skill. Both directories, and the configuration tests moved with them, keep the original [MIT notice](LICENSES/MIT-Humanive.txt).
- David's `lean-agent-workflow` package for the division of responsibilities, two-perspective review and restrained engineering process. The ideas are rewritten here as peer skills; the original package is not included.
- John Ousterhout, *A Philosophy of Software Design*, 2nd edition. `software-design` restates the book's main line in its own words with new examples; the [red-flags reference](skills/software-design/references/red-flags.md) contains no text from the book.
- Abelson, Sussman and Sussman, *Structure and Interpretation of Computer Programs*, for ways of thinking about representation boundaries, state and processes.
- [Anthropic doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring), [obra/the-elements-of-style](https://github.com/obra/the-elements-of-style) and [blader/humanizer](https://github.com/blader/humanizer) as references for the writing skill. None of them is bundled; [docs/writing-sources.md](docs/writing-sources.md) says what was adopted.
- Learning-science research on cognitive load, the illusion of explanatory depth, ICAP and contrasting cases, and experiments with AI tutors, behind the two explanation skills. See [docs/explanation-sources.md](docs/explanation-sources.md).

## License

The material written for this repository is released under the [MIT License](LICENSE). Third-party material keeps its own notice: `skills/cogfree`, `skills/deep-research-planning` and `tests/test_research_config.py` remain under the Humanive MIT license in [LICENSES/](LICENSES).
