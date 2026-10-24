# Task handoff and review

Use only the fields this task needs. Keep a short current-state view; use stable
IDs and brief attributed events for decisions, rather than duplicating transcripts.
Existing project ownership markers take precedence over this example layout.

## User-defined team and communication

- Assignment source (user request or existing agreed task record):
- Coordinator for this work package:
- Acceptance owner:
- Canonical shared record (exact path or URL):
- How updates reach recipients (available tool or user-relayed handoff):
- Shared-summary writer / owned sections:
- Update points (handoff, blocker, finding, ownership change, acceptance):
- Access or delivery limitations:

| Agent / session | Host / model, if relevant | Assigned role and responsibility | Allowed paths/actions | Reads / writes / reports to |
| --- | --- | --- | --- | --- |

Reuse the user's settled choices. Ask only for necessary missing assignments;
recommendations remain proposals unless the user delegated that choice. Record
role changes before acting on them. Skill selection stays within assigned roles.
Shared-file access does not mean a recipient has received or read an update.

## Task contract

- Goal and completion criteria:
- Scope and already authorized actions:
- Relevant pre-existing work / constraints:
- Reviewed version (include dirty diff or artifact scope):

| Task | Owner | Allowed paths/actions | Input / dependency | Deliverable | Acceptance owner |
| --- | --- | --- | --- | --- | --- |

Refer to the sessions in the team table. The role does not imply a tool, and
the tool does not imply permission. Record
ownership transfer before another host edits the same test or source file.

## Current findings

The shared-summary writer maintains this view from attributed evidence. Only
the assigned acceptance owner (or their explicitly delegated verifier) records
verification after inspecting the artifact and evidence. A finding author may
withdraw their finding with a reason and counterevidence. Link the implementation
owner's response; do not change their original report. Self-verification by an
unassigned author remains an attributed claim, not an accepted status.

| ID | Severity / status | Artifact / location | Symptom or change scenario and impact | Owner response / evidence | Closure condition / verifier |
| --- | --- | --- | --- | --- | --- |

Useful states: open → addressed → verified. Alternative dispositions: withdrawn
(reason and counterevidence) or deferred (owner, revisit condition, completion
impact). A required unresolved check remains incomplete even if work is deferred.

## Evidence

| Claim | Version / scope | Check / environment | Actual result | Executor | Limits / substitutes |
| --- | --- | --- | --- | --- | --- |

## Attributed handoffs and decisions

Append a short event when ownership, a finding or acceptance changes:

`Event ID; author → recipient; task/finding ID; artifact version; observation or decision; evidence; requested next action.`

If individual agents need longer working notes, link their owned records here.
Do not let concurrent writers overwrite a shared file from stale full copies.

## Acceptance

- Acceptance owner and exact reviewed artifact:
- Accepted behavior/contracts and evidence:
- Remaining required checks or blockers:
- Deferred recommendations, owners and revisit conditions:
- External/device limitations and what would reopen acceptance:

This records an evidence decision within the user's existing scope. It does not
authorize publication, deployment, deletion or changes outside that scope.
