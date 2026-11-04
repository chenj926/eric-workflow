---
name: model-routing
description: Choose the model, effort and team composition for delegated work in Codex or Claude Code, including pairs, head-tier workers and auditors. Use before launching any subagent or worker, when a task could gain from parallel or independent agents, when picking a reviewer or auditor, or when a requested model or effort is unavailable.
---

# Choose who does the work

The primary chooses the route or composition and states it; the user can change the
setup at any time. Precedence: what the user named in this task, then the user's own
routing policy if their AGENTS.md or CLAUDE.md defines one, then the defaults below.
A user change applies from the next dispatch; a running worker keeps its model.

Every session the user starts is the primary of its own work, including each host in a
peer team: a Codex developer next to a Claude reviewer delegates internally exactly as it
would alone. Only a session launched as someone's worker (`spawn_agent`, `codex exec`,
an Agent call) is a worker, and it spawns nothing unless its brief delegates orchestration.

The primary keeps framing, architecture, integration and acceptance, and keeps doing
core investigation itself while workers run. Delegate when it saves time or improves
quality: parallel streams, isolated context, independent investigations. Keep short
dependent steps local. Astra tends to delegate too little and Claude models too much;
correct for your own tendency.

## Default routing

| Work | Codex | Claude Code |
| --- | --- | --- |
| Bounded: exploration, extraction, routine implementation with explicit acceptance criteria (multi-file is fine), debugging with a repro, docs, focused review | newest Luna · `max` | `luna-worker` (haiku · max) |
| Judgment: ambiguous architecture or ownership, cross-module contracts, root causes with several plausible explanations, security-sensitive changes, subtle review | newest Terra · `max` | `terra-worker` (sonnet · max) |
| Long-horizon: long coupled work, demanding cross-domain judgment, high consequence | newest Sol · `high` | `sol-worker` (opus · high) |

Choose by coupling, uncertainty, failure cost and verifiability, then cost. File count
or "it's code" doesn't make work Terra-level; Luna and Terra work stays off Sol.

Sol effort depends on whether it works alone: `high` as a solo worker, `xhigh` from the
start whenever it collaborates (any pair, a research run, adversarial review). Raise a
solo Sol to `xhigh` for deep uncertainty, competing hypotheses or exacting correctness;
use `max` only for a named, concrete need. State the reason for Sol and for any effort
above its starting point. In Claude Code, `sol-worker` defaults to `high`; pass
`effort: xhigh` on the Agent call when it joins a pair.
After the hard part is resolved, later bounded work can return to Terra or Luna.

**Resolve each family's newest model before the first launch of a session.**
1. Read the host's local model list (`/models`). Take the newest member of each family
   (Astra, Sol, Terra, Luna) by release, not by sorting version strings.
2. If the local list is unavailable or unclear, web-search the provider's official models
   page and take the newest member of each family there.
3. Record the resolved IDs, the source and the date in the launch line (and
   `progress.md` for long tasks); reuse them for the session, and re-resolve when a
   launch fails or the user mentions a new release.
4. If neither source answers, tell the user which family you could not resolve instead
   of launching on a guess.

Never take a model ID from memory: your training data predates the current releases,
so a remembered "latest" is an old model. After launch, read the model the host reports
for the worker; if it differs from the one you resolved, stop it and relaunch. You are
about to break this rule when you type a version number you did not just look up, or
launch without a model parameter and accept the host default.

## Compositions

Pick one when the work warrants it, and say which and why in the launch line.

| Composition | Codex | Claude Code | Use for |
| --- | --- | --- | --- |
| Hard pair | Astra `high` + Sol `xhigh` | `astra-worker` + `sol-worker` | the hardest problems, competing hypotheses, high consequence |
| Pair | Sol `xhigh` + Terra `max` | `sol-worker` + `terra-worker` | hard but bounded problems one level down |
| Astra worker | Astra `high` | `astra-worker` | an independent branch needing head-level judgment that would flood the primary's context |
| Auditor | Astra `high` or `xhigh`, read-only | `astra-auditor` | final acceptance of primary-authored or high-stakes work |
| Cross-host | Codex, Claude, Gemini peers | | different model families catch different mistakes; roles follow `coordinate` |

**Pair protocol.** Both members get the same brief and raw evidence and work without
seeing each other's output. Then each challenges the other's material claims with a
trace, counterexample or discriminating check. The primary judges on evidence, never
on tier, length or confidence; the result may favor either side, combine both, or stay
open. If it stays open, run the smallest check that separates them. Stop when the
material questions are settled or the budget ends.

**Fresh context.** An auditor or independent reviewer starts from a fresh context, not
a fork of the author's conversation; Codex may fork the parent by default. A fresh
context removes the author's anchoring but not a model family's blind spots, so for
the highest stakes pair an audit with a cross-host reviewer or an objective check.

## Resolve, pin, dispatch

- Pin the model ID and effort in the handoff. A role prompt saying "be Terra" is not
  a model switch.
- **Codex:** `spawn_agent` only if the role honors model and effort; otherwise `codex
  exec -m <id> -c model_reasoning_effort=<effort> --strict-config --ephemeral -C <cwd>
  -s workspace-write` (or stricter; never `danger-full-access`). Non-blocking: short
  yield, keep the handle, do parent work, join at the first dependency; no `nohup`.
- **Claude Code:** use the named agents, or pass `model` and `effort` on the Agent call.
  Background unless the next step needs the result. A model without the requested effort
  runs at its highest supported level; say so in the launch line.
- Before each launch, one line: task · composition · model ID · effort · reason. Report
  retries, changes and failed launches as such.
- Handoff: goal, exact inputs and versions, allowed paths (disjoint from other writers),
  deliverable, checks, stop condition, no further delegation.

When a family or effort is unavailable, see [availability](references/availability.md).

## Accept on evidence

Review the actual diff or artifact, never only a summary or exit code; self-review is
evidence, not acceptance. Reviewer above the author: Luna → Terra, Sol or primary;
Terra → Sol or primary; Sol → primary or auditor; primary-authored → auditor or a
cross-host reviewer. Without one, use an independent peer plus objective checks and
record the limitation. Findings state issue, impact and evidence; the owner fixes, the
reviewer re-checks, blockers close before acceptance. Reviewers launch no reviewers.
