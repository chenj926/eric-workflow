---
name: model-routing
description: Choose the tier (solo, one level or two levels of agents), the models, effort and evaluators for delegated work in Codex or Claude Code. Use before launching any subagent, worker or evaluator, when a task could gain from parallel or independent agents, or when a requested model or effort is unavailable.
---

# Choose the tier, then who does the work

Precedence: what the user named for this task, then the user's routing policy in their
AGENTS.md or CLAUDE.md, then the defaults below. A user change applies from the next
dispatch; a running worker keeps its model.

Every session the user starts is depth 0 and owns framing, architecture, integration
and acceptance, and keeps doing core investigation while workers run. A session
launched by an agent (`spawn_agent`, `codex exec`, an Agent call) is depth 1 or more
and spawns only what its brief allows. Astra tends to delegate too little and Claude
models too much; correct for your own tendency.

## Pick a tier from what you can observe

| Tier | Choose when | Shape | Evaluation |
| --- | --- | --- | --- |
| T3 solo | One coherent change one context can hold | Depth 0 does the work | One fresh-context evaluator at the end |
| T2 one level | Two or more streams that touch disjoint files, or work that would flood depth 0's context | Depth 0 directs depth-1 workers, who spawn nothing | One evaluator on the integrated diff |
| T1 two levels | Two or more large streams, each splitting into parallel bounded subtasks | Depth 0 directs depth-1 sub-coordinators, each directing depth-2 workers, who spawn nothing | One evaluator per depth-1 stream at its handoff, one on the final integration |

- **Only depth 0 launches evaluators.** A depth-1 sub-coordinator reads its workers'
  diffs and runs their checks itself but launches no reviewer, so the number of
  reviews equals the number of deliverables, not deliverables × levels.
- **No evaluator** for work that changes no behavior: a typo, a comment, a lookup, an
  answer to a question.
- **Two independent evaluators** replace the one only for high-impact changes: a
  persistence or data migration, a wire-protocol change, a concurrent state machine,
  or when the user or project asks for it. Everything else gets one.
- **Set depth in the brief.** Every brief states `depth: N` and either
  `may spawn: none` or `may spawn: up to K workers, who spawn nothing`. The brief
  limits delegation within the depth the host runtime and session policy allow.
- Change tier when an observable condition appears or disappears; say so in one line.

## Budget per host

| Host | Default ceiling | Tier 1 |
| --- | --- | --- |
| Codex | T2 | When the workspace or session enables depth 2 and its policy permits T1 |
| Claude Code, Gemini | T2 | When the user's host-local instructions say `plan: tier1` and the runtime supports depth 2 |

## Recommended starting points

| Role | Codex | Claude Code |
| --- | --- | --- |
| Bounded worker: exploration, extraction, routine implementation with acceptance criteria, debugging with a repro | newest Luna · `max` | `model: haiku` |
| Judgment worker: ambiguous ownership, cross-module contracts, competing root causes, subtle review | newest Terra · `xhigh` | `model: sonnet` |
| Depth-1 sub-coordinator, or long coupled high-consequence work | newest Sol · `high` | depth-1 sub-coordinator in T1 |
| Evaluator | newest Astra · `high`, read-only, fresh context | Cross-host `codex exec -s read-only` when `codex` is installed; otherwise a fresh `model: sonnet`, or `model: opus` when a design trigger fired or the work is high-consequence |

Depth 0 and authorized depth-1 sub-coordinators can choose any supported worker
model and effort for their dispatch, including Terra `max` and Sol `xhigh` or `max`.
Depth 0 can choose Astra `xhigh` or `max` for evaluation. Use the user's task or session
choice when specified. Otherwise weigh coupling, uncertainty, failure cost,
verifiability and cost. Record the choice in the normal launch line.

**Resolve the selected family at dispatch.** Use the current spawn tool catalog or
host model list (`/models`) to select its latest available model. Consult the provider's
official model list when release order is unclear. Pass the concrete ID and selected
effort on the call. If the host reports a different pair, stop it and correct the
dispatch. If availability cannot be verified, report what could not be resolved.

## Compositions inside a tier

| Composition | Codex | Claude Code | Use for |
| --- | --- | --- | --- |
| Hard pair | Astra `high` + Sol `xhigh` | opus + sonnet | competing hypotheses, high consequence |
| Pair | Sol `xhigh` + Terra `xhigh` | sonnet + sonnet | hard but bounded problems |
| Cross-host | Codex, Claude, Gemini peers | | different model families catch different mistakes; roles follow `coordinate` |

**Pair protocol.** Same brief and raw evidence, no access to each other's output. Then
each challenges the other's material claims with a trace, counterexample or
discriminating check. The primary judges on evidence, never on tier, length or
confidence, and runs the smallest separating check if it stays open.

## Dispatch

- Pin model ID and effort in the handoff; a role prompt saying "be Terra" is not a
  model switch.
- **Codex:** pass the resolved model, `reasoning_effort` and `fork_turns="none"` to
  `spawn_agent` when the role honors them; otherwise `codex exec -m <id> -c
  model_reasoning_effort=<effort> --strict-config --ephemeral -C <git repo> -s
  workspace-write "<brief>" </dev/null` (`-s read-only` for evaluators; never
  `danger-full-access`). Without `</dev/null` a background `codex exec` waits on
  stdin forever; outside a trusted git repository add `--skip-git-repo-check`. Check
  that a background launch produces output within a minute.
  Non-blocking: keep the handle, do parent work, join at the first dependency.
- **Claude Code:** pass `model` (and `effort` when this skill or the user names one) on
  the Agent call. Background unless the next step needs the result.
- Before each launch, one line: task · tier · depth · model ID · effort · reason.
- Handoff: goal, exact inputs and versions, allowed paths (disjoint from other
  writers), deliverable, checks, stop condition, `depth` and `may spawn`.
- Evaluator briefs follow [evaluator-brief.md](references/evaluator-brief.md).

When a family or effort is unavailable, see [availability](references/availability.md).

## Accept on evidence

Review the actual diff or artifact, never only a summary or exit code; self-review is
evidence, not acceptance. The evaluator works from a fresh context; for primary-authored
work prefer another model family or the head model. Without one, use objective checks
and record the limitation. Findings state issue, impact and evidence; the owner fixes,
the evaluator re-checks only what the fix touched, blockers close before acceptance.
Evaluators launch no reviewers.
