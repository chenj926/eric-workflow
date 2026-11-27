---
name: coordinate
description: Run or join multi-agent work, either internal subagents under one primary or user-assigned peer hosts (Codex, Claude, Gemini) sharing a record. Use when splitting a task across agents, when the user gives you a role in a team, when handing work between agents or hosts, or when several agents must not edit the same files.
---

# Work as a team without losing ownership

This is a collaboration method, not a scheduler. It connects the work to the
participants that actually exist. `develop` owns the engineering lifecycle;
`model-routing` chooses models and compositions; this skill covers roles, handoffs,
file ownership, communication and acceptance.

## Two modes

1. **One host, internal workers.** One primary owns the task contract, architecture
   and integration, and delegates bounded branches to workers it chooses. Workers
   return to that primary.
2. **Assigned peer hosts.** The user names hosts, roles and a communication place
   (e.g. Codex develops, Claude reviews, Gemini writes). Each host is the primary of
   its own session and delegates to its own workers inside its role as freely as it
   would alone; peers being present is no reason to delegate less. No host manages or reassigns another;
   a coordinator role exists only if the user assigns one.

If your role or the communication place is missing and it changes the work, recover
it from current instructions; ask one compact question only if it cannot be
recovered. [Modes and examples](references/modes.md) show both modes in detail;
[host notes](references/cross-tool-handoff.md) cover host-specific limits.

## Keep the primary engaged

Before delegating, the primary reads the core sources, frames the question, sets
acceptance criteria and forms a provisional plan. It keeps consequential design
decisions and cross-branch integration. While workers run it advances its own part:
inspect a disputed mechanism, settle an interface, run a decisive check. When results
return, it inspects the actual artifacts, names any unmet contract and asks for a
reproduction, counterevidence or correction, then decides on the combined evidence.

## Hand work off cleanly

For internal coordination, use T1 when the active session policy and the host
allow depth 2. Otherwise use the applicable default tier from `model-routing`.
Within T1, the primary can authorize a depth-1 sub-coordinator to launch up to a
stated number of depth-2 workers. Give every leaf and evaluator `may spawn: none`.

Delegate only work with a clear outcome, bounded ownership and a way to validate it.
A handoff names:

- the contract, expected behavior and design boundary;
- who assigned it, the recipient, and the acceptance owner;
- exact input artifacts and versions, allowed edit paths, read-only paths;
- dependencies and any required order or file transfer;
- deliverable and where it goes; checks expected (real components vs substitutes);
- composition, model and effort with the reason, stop condition, `depth` and `may spawn`.

Concurrent writers get disjoint files. Transfer a shared file (tests, source
docstrings) only after its current writer stops. Writers own their prose, code owners
repair behavior, reviewers own their findings; a technical promise that changes while
writing goes back to its source owner.

## Communicate at the agreed place

Use the specified file, issue or channel. Read it on entry, before a handoff or a
shared-file edit, when blocked, and before declaring completion. Post short attributed
updates in your own section: author, recipient, task or finding, artifact, evidence,
next action. Use [the communication template](assets/communication.md) only if a
record is needed. Shared files don't notify anyone; keep "written", "delivered",
"read" and "accepted" distinct. If no authorized channel exists, prepare the handoff
for the user to relay and say so.

## Preserve independent judgment

A reviewer starts from the task, constraints, source and known negative evidence,
then inspects the candidate, and never reviews its own changes as independent work.
Initial judgments stay separate from the author's preferred answer and from other
reviewers. A coordinator may summarize but never rewrites another reviewer's
conclusion or marks it verified.

The number of reviewers follows the tier in `model-routing`: one per deliverable, two
only for the high-impact cases it lists. An internal worker does not silently
replace a named peer reviewer; a missing reviewer is an open gate, reported as such.

## Close your part

Findings carry location, consequence, evidence and a closing check. `addressed` means
a response exists; `verified` means the assigned verifier inspected the correction.
Disagreements are settled against the contract and evidence, not votes. Identify what
was checked by commit, diff or named files. Mark your part complete when its contract
is met, and leave broader acceptance to its owner.
