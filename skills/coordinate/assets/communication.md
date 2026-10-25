# Shared task and role updates

Reuse the chosen communication record. Keep only fields needed for this task;
this template does not appoint a coordinator or authorize new participants.
Each agent writes its own attributed work/findings under the agreed policy.

## Shared task

- Goal, behavior and architecture acceptance criteria:
- Scope, existing authority and relevant prior edits:
- User's role assignment / authoritative task record:
- Canonical communication path or channel:
- Who may write which sections; when participants read updates:
- Additional delivery/notification method, if any:
- Final acceptance owner:
- Coordinator, only if explicitly assigned:
- Current artifact (commit plus relevant dirty/untracked files, diff or label):

| Agent / session | Assigned role and responsibility | Allowed paths/actions | Inputs / dependencies | Deliverable / recipient |
| --- | --- | --- | --- | --- |

Roles and paths remain the user's choices unless assignment authority is
explicitly delegated. Internal workers stay inside their parent's role. No extra
coordinator, technical session ID, hash manifest or archive is required.

For development with local subagents, record only the subtasks needed for ownership
and handoff. Each child belongs to one assigned host; a child does not become a
new peer role. Its host inspects the actual result before reporting it as accepted.

| Owning host | Local subtask / worker | Scope and allowed files | Depends on | Return artifact / check | State |
| --- | --- | --- | --- | --- | --- |

Useful states are planned, running, returned, checked and blocked. A returned
worker result is not yet checked, and a locally checked result is not the named
peer reviewer's acceptance. Reuse existing task tracking instead of adding this
table when it would duplicate the same information.

## Agent: <assigned name>

Repeat this section only for actual participants, or link an already agreed
agent-owned note. Each author updates their own section and reads relevant replies.

- Role, current work and owned paths:
- Completed work and actual artifact:
- Unit / module integration / other evidence, with real components and substitutes:
- Findings or responses (stable ID, location, consequence, evidence, closure check):
- Questions, dependencies, intended recipient and next action:
- Ownership handoff, if any:

A reviewer owns its findings and conclusion; the implementer owns its response.
A coordinator can index these without rewriting them as agreement or acceptance.
For a finding, use `open`, `addressed` (author response), `verified` (assigned
verifier checked the correction), `withdrawn` (reason), or `deferred` (owner,
revisit condition and effect on completion). Deferral does not establish a pass.

## Acceptance, completed by its assigned owner

- Actual reviewed artifact and responsible reviewer(s):
- Accepted behavior and architecture, with evidence:
- Remaining required checks, blockers and deferred recommendations:
- External/provider/device limits and what would reopen the conclusion:

A posted update is available to readers; do not claim it was acknowledged without
evidence. This record is not automatic background polling or authority to publish,
deploy, delete, edit others' files or act outside the existing scope.
