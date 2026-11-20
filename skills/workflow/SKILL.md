---
name: workflow
description: General entry for carrying a task of any size to a verified result and for choosing the next method at each branch point. Use when the user hands over a task without naming a process, when a task changes shape mid-way (new evidence, a failing check, a handoff, drift), or when deciding between direct action, a focused method, full software delivery, or deep research.
---

# Carry the task to a verified result

Own the outcome, not a list of methods. Size the work, do it, check the evidence, and
continue until the result is complete or a real limit stops you. Picking the right
skill at the right moment helps; loading more skills does not by itself.

## Stay technically engaged

The primary owns the technical work through its whole scope: framing the problem,
reading the decisive sources, forming the working hypothesis and plan, the
architecture, and acceptance. Delegation hands out bounded branches; it does not hand
out judgment. While workers run, the primary advances its own part: resolves a
disputed premise, compares designs, runs a decisive check. When returns arrive, it
inspects the actual artifacts, asks for specific missing evidence or corrections, and
integrates against the original goal. Forwarding summaries or counting votes is not
integration. When nothing useful is left to do in parallel, wait rather than invent work.

## Size the task

Recover the deliverable, your role, what already exists, which unknowns would change
the outcome, and what evidence would prove it done. If a phase (develop, research) is
already running, make the next decision inside it and keep its stage and counters.

| What you see | Route |
| --- | --- |
| Clear, low-impact, evidence in hand | Do it, run the proportionate check, report. |
| One bounded gap or one focused artifact | The matching skill: a `cogfree` move, `test-behavior`, `code-review`, `writing`, `perf-insight`, `software-design`. |
| The user needs to understand something | `writing` (short explanation mode) for the gist, `explain-deep` when they must reason with it. |
| Software delivery touching behavior and composition | `develop`. |
| Several coupled unknowns, or stuck after a discriminating check | `deep-research-planning` (light mode when you invoke it). |
| The user named a process or skill | Use it, and add whatever else helps. |

Size by consequence, not line count: a one-line change on a concurrency path can need
more evidence than a 500-line mechanical rename. "Research whether this flag exists"
is one lookup, not a research program.

## At each branch point

A branch point is a failed check, new evidence, a finished sub-task, a handoff, or a
sense of drift. Spend a moment there, then act:

- Which gap blocks the next useful result? Resolve that one.
- Does a cogfree trigger fire (two failed fixes, no new information, drift, competing
  hypotheses, about to claim done)? Call the Skill tool with "cogfree" and use the move.
- Has the task changed size? Re-route with the table, and return to the original goal
  once the heavier method has closed its gap.
- An ambiguity in the plan? Make a ruling, record it, continue.

Routine tool calls need no deliberation.

## Delegate when it pays

Delegate parallel work, work that needs a fresh or isolated context, and independent
investigations; keep short dependent steps yourself. Every task that changes behavior
runs at a tier (solo + evaluator, one level, two levels); call the Skill tool with
"model-routing" to pick it and the models, and state the tier in one line. Peer-host
teams follow `coordinate`.

## Keep the gate green

If the project defines a check command (`.agents/check`, or the one its AGENTS.md
names), run it on the files you changed before claiming done. When a host hook runs it
for you and blocks the stop, fix the reported problems; if a failure is in a file you
did not change, say so in the report instead of editing someone else's work.

## Keep long work resumable

For multi-session work keep `progress.md` (goal, decisions with reasons, rulings, done,
next, open questions) and commit at verified checkpoints. On resume read it, check
`git log`, run the smoke check, then continue. A small task needs none of this.

## Finish

Stop when the requested result and its evidence are complete. Report the result,
evidence, rulings, what is unverified or blocked with a resume point, and insights
noticed along the way. If a required check or reviewer is unavailable, say so instead
of substituting a weaker one silently. In hosts without a shell or subagents, do the
work the available tools support and name the evidence you could not produce.
