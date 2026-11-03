---
name: workflow
description: General entry for carrying a task of any size to a verified result. Use when the user hands over a task without naming a process, when a task changes shape mid-way (new evidence, failing check, handoff), or when deciding whether work needs direct action, a focused method, full software delivery, or deep research.
---

# Carry the task to a verified result

Own the outcome, not a list of methods. Size the work, do it, check the evidence,
and continue until the result is complete or a real limit stops you. Loading more
skills does not improve a result by itself; picking the right one at the right
moment does.

## Size the task

Recover the deliverable, your role, what already exists, which unknowns would change
the outcome, and what evidence would prove it done. If a phase (develop, research) is
already running, resume it at its current step rather than starting over.

| What you see | Route |
| --- | --- |
| Clear, low-impact, evidence in hand | Do it, run the proportionate check, report. |
| One bounded gap or one focused artifact | The matching method: a `cogfree` move, `test-behavior`, `code-review`, `write-docs`, `perf-insight`. |
| The user needs to understand something | `explain-concise` for the gist, `explain-deep` when they must reason with it. |
| Software delivery touching behavior and composition | `develop`. |
| Several coupled unknowns that need iterative investigation | `deep-research-planning`. |
| The user named a process or skill | Use it, and add whatever else helps. |

Size by consequence, not by line count: a one-line change to a concurrency path can
need more evidence than a 500-line mechanical rename. "Research whether this flag
exists" is one lookup, not a research program.

## At each branch point

A branch point is a failed check, new evidence, a finished sub-task, a handoff, or
a sense of drift. Spend a moment there, then act:

- Which gap blocks the next useful result? Resolve that one.
- Is a cogfree trigger firing (two failed fixes, no new information, drifting,
  competing hypotheses, about to claim done)? Use the move.
- Has the task changed size? Re-route with the table above, and return to the
  original goal once the heavier method has closed its gap.

Routine tool calls need no deliberation.

## Delegate when it pays

Delegate when work can run in parallel, needs a fresh or isolated context, or is an
independent investigation; keep dependent or short steps yourself. Choose the
worker's tier, model and effort from the host routing policy (global AGENTS.md).
Inspect what workers return against the goal; their summary is a claim, the
artifact is the evidence. Peer-host teams follow `coordinate`.

## Keep long work resumable

For multi-session work keep `progress.md` (goal, decisions with reasons, done, next,
open questions) and commit at verified checkpoints. On resume read it, check
`git log`, run the smoke check, then continue. A small task needs none of this.

## Finish

Stop when the requested result and its evidence are complete. Report: result,
evidence, what is unverified or blocked with a resume point, and insights you
noticed along the way. If a required check or reviewer is unavailable, say so
instead of substituting a weaker one silently.

In hosts without a shell or subagents (e.g. ChatGPT), do the work the available
tools support and name the evidence you could not produce.
