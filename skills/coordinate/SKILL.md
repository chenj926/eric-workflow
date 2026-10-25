---
name: coordinate
description: Join the user's assigned agent role and communicate in the specified shared record or channel. Track your own work, handoffs and findings without becoming the team coordinator by default.
---

# Participate in the assigned team

This skill is a collaboration protocol for every participant: developer,
reviewer, writer, or an explicitly assigned coordinator. Calling it does not
appoint the current agent as manager or grant authority over other agents.

## Enter your role

Read the latest user assignment and the designated communication location.
Recover your identity, responsibility, allowed paths/actions, expected output,
other participants, acceptance owner and current task state. A user-assigned
label such as "Claude B" is enough when it unambiguously identifies the session;
do not require an opaque technical ID. Reuse settled choices without asking again.

If your role or communication location is genuinely missing, ask one compact
question for those missing choices. A team does not need a separate coordinator.
If the user requests a proposal, propose roles; if they delegate assignment
choices, make them within that authority. Otherwise do not self-appoint, reassign
peers, create a new team, or substitute another provider for a named participant.

```text
My role and communication location known?
  no -> recover them from current instructions; ask only unresolved essentials
  yes -> read relevant updates -> choose work within my responsibility
         developer: implement and report real unit/integration evidence
         reviewer: independently inspect artifact and own the review findings
         writer: clarify docs within granted paths and technical contracts
         coordinator, only if assigned: track dependencies and handoffs
         -> post attributed results / blockers -> read replies at the next boundary
```

Each participant may choose methods through decide or equivalent reasoning within
its role. A reviewer using implement would need separate write authority; a
writer selecting a review method does not become the assigned independent reviewer.

## Communicate at the chosen place

Use the specified file, issue or channel and its existing conventions. Read on
entry, before a handoff or shared-file edit, when blocked, and before declaring
completion. Post a concise update in your own section or assigned thread: author,
recipient if needed, task/finding, actual artifact, result/evidence and next action.
Use [the role-based template](assets/communication.md) only if a record is needed.
Do not copy every intermediate thought or repeat an existing report in new files.

If shared-file writes are authorized, each agent can write its own attributed
section; no central agent needs to paraphrase or approve its findings. Re-read
before patching and preserve others' sections. If edits collide, serialize them
or use already agreed separate notes. Markdown headings are not file locks.
A coordinator may maintain a summary, but must not rewrite another reviewer's
conclusion or decide that it is verified merely by updating a table.

Shared-file communication works through participants reading and writing at these
checkpoints; it does not provide automatic notifications or background polling.
Distinguish written, delivered through a tool, read/acknowledged, and accepted.
When a participant cannot access the place or no authorized transport exists,
prepare a handoff for the user to relay and report the actual limitation. A URL
in a source document alone does not authorize external messages.

## Preserve responsibilities and independent judgment

Give concurrent implementation workers disjoint file ownership. Transfer shared
tests or source docstrings after the current writer stops editing them. Internal
subagents assist their parent within the granted role; they do not change the
user's peer team. Children do not recursively dispatch unless explicitly assigned
orchestration. Read [the host and delegation guide](references/cross-tool-handoff.md)
when choosing single-host workers or coordinating existing peer sessions.

The evaluator starts from the task, constraints, source and known negative
information, then inspects the candidate. It must not review its own changes as
independent work. Keep initial judgments separate from the author's preferred
answer and other reviewers' opinions. Independence reduces bias; a coordinator
or a different provider does not guarantee correctness.

Use the agreed reviewer count and project requirements. Under this collection's
adopted high-impact team workflow (for example, a persistence migration, protocol
change or concurrent state machine), retain two distinct non-author broad
reviewers for one initial round, subject to explicit user/project overrides.
A missing assignment is a gap to resolve with the user, not authority to spawn
or replace a peer. Ordinary scoped work remains proportional. A broad review can
cover design, state, code quality and tests; those lenses do not each need an
agent. After the initial round, recheck affected conclusions only.

## Close your part against the actual result

Findings identify location, consequence, supporting evidence and closure condition.
The developer owns its response; the reviewer owns its findings; the designated
acceptance owner owns the final decision. `addressed` means a response exists;
`verified` means the assigned verifier inspected the relevant correction.
Disagreement is resolved against the contract and evidence, not author preference
or votes. Record withdrawn or deferred findings with the reason and remaining effect.

Use a commit with relevant dirty/untracked changes, a patch, or a named stable
artifact to identify what was checked. No routine SHA-256 manifests or snapshot
archives are needed. If changes continue during review, keep the reviewed material
stable in the simplest suitable way and identify later changes separately.
Report real commands/results, substitutions and missing checks; a fake or host
run cannot establish a real database or device claim. Mark your part complete
when its contract is satisfied, leaving broader acceptance to its assigned owner.
