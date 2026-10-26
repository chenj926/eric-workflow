# Branch choices and phase handoffs

## Evidence before escalation

```text
What kind of gap is this?
  fact -> inspect the authoritative source; verify the consequential claim
  premise -> assumptions: consequence if false -> smallest distinguishing check
  competing viable designs -> compare on task/architecture criteria
  too many useful tasks -> prioritize by impact and dependency
  possible omitted failure -> challenge -> verify the actual counterexample
  many coupled unresolved questions -> bounded deep research
  established task/contract -> implement, test or review directly
```

Do not ask users questions a source can answer. A missing preference, role,
authority or material tradeoff may need them; a local test failure usually does
not. Do not impose research rounds, a team, or a design report on a tiny task.

## Use the research tree without duplicating it

During research, use its task-first tree and budget as the owner of scheduling.
The cognitive-operation names below are methods grouped under optional `cogfree`
in this collection. Use one only when its output changes the branch: assumptions
identifies an unproven premise; verify disposes of a claim; compare selects among
real alternatives. If the grouped entry is absent, reason directly. Do not load
every reference or turn the methods into a required chain. Cognitive `test` (also
called `test-idea`) tests explanations; `test-behavior` tests software units and
composition. They are not interchangeable.

Research hands over the task/architecture contract, rejected alternatives and
reasons, resolved/open assumptions, ordered implementation work and unit/module
acceptance cases. The implementation owner consumes it; an independent evaluator
checks the actual delivery. Do not create a second coordinator or treat the
research author's assessment as independent review of later code.

## Single host versus existing peer team

For software delivery involving authorized workers or assigned peers, select
coordinate-dev's collaboration branch inside the active develop workflow. Use
coordinate for the underlying role/communication protocol. Do not start either
large workflow again for every subtask or handoff.

```text
Current assignment is one implementation task?
  -> keep its architecture/integration with the primary
  -> delegate only a useful independent bounded part when already permitted
  -> use disjoint writes and a non-author evaluation when required
Existing user-assigned peer sessions?
  -> coordinate means enter my role and shared record
  -> report to the assigned peers, not command them
  -> internal workers stay inside my role and do not replace a named reviewer
  -> each peer reviews its own children's actual deliverables before handing off
No role/location established for requested shared work?
  -> recover from context; ask only missing essentials
```

Ordinary local implementation authority does not necessarily authorize spawning
agents. Follow the actual user's host and routing rules. Explicitly delegated
team setup permits making those choices, without asking permission again for
each already authorized step. Neither a skill nor an installed provider grants
new execution or external-message authority.
