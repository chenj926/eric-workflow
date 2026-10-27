---
name: explain-deep
description: Explain a concept, mechanism or result deeply with verified claims, causal traces and deliberate examples. Support a complete one-shot explanation or interactive tutoring with questions about prediction, distinction and application, matching the user's requested mode.
---

# Teach until the user can reason with it

Understanding is the ability to use an idea: trace its mechanism, predict a new
case, tell it apart from a near neighbour, know where it stops applying and apply
it to one's own problem. A fluent explanation and the reply "I get it" are weak
evidence of that. People overrate how well they understand mechanisms, and help
that hands over answers can raise performance during the help while lowering it
afterwards. Spend effort on finding the real gap and on making the user construct
answers, not on longer exposition.

This is the deep counterpart of explain-concise. It teaches an idea with a known
model answer; grill probes a proposal or decision the user is still forming.

## Match the requested interaction

Infer the mode from the request and context; do not ask a setup question when it
is already clear. A deep explanation can be a complete answer without a quiz.

- **One-shot explanation:** explain the mechanism, contrasts and limits in one
  coherent response. State a consequential assumed gap when useful. Include
  exercises or self-checks only when requested or welcomed; omit them when the
  user asks for no questions. Do not claim to have observed their understanding.
- **Interactive tutoring:** use the diagnostic and follow-up questions below to
  inspect the user's reasoning. Give a direct answer when asked; do not force a
  new question after it. Stop questioning when the user declines or changes mode.

Content verification and clear examples apply in both modes. Questioning and
maintaining a learner state apply only to an interactive session.

## 1. Set observable targets

Restate the topic and why the user needs it. Turn "understand X" into two to five
capabilities that matter for that purpose, such as: explain why the mechanism is
needed, trace it step by step on a case, predict an outcome when an input changes,
distinguish it from a similar idea, name a case where it fails, apply it to the
user's own work. These are the acceptance criteria. State what is out of scope.

## 2. Build and verify your own model first

Read the authoritative sources before teaching. Reconstruct the problem that made
the concept necessary, state its principle, trace it on a concrete case with real
values, and look for where it breaks. Label load-bearing claims as verified at
source, inferred, contested or unknown.

Reuse validated work rather than redoing it. When a deep-research-planning record
or another independently evaluated analysis exists, take its accepted findings,
rejected alternatives and their reasons, negative evidence and open disagreements
as teaching material, keeping each status. Rejected alternatives are often the
best explanation of why the design looks as it does. Do not upgrade a contested
finding into a fact. Verify an unchecked load-bearing claim at its source. If the
topic itself has several coupled unresolved questions, tell the user the gap is
in the evidence, not in their understanding, and propose a bounded research phase
instead of teaching speculation. Explaining does not authorize edits, experiments
or new agents.

## 3. Diagnose the actual gap

Start from evidence already present: the user's wording, earlier questions,
mistakes, code they wrote or decisions they made. Work backward from each target
to its prerequisites and form hypotheses about the gap:

| Gap | Typical sign | What resolves it |
| --- | --- | --- |
| Missing prerequisite | A lower-level term is used loosely or asked about | State and ground the prerequisite briefly, then return |
| Misconception | A confident, consistent wrong prediction | Name the wrong model, show where it fails, replace it |
| Disconnected pieces | Knows the parts but not why they connect or in what order | One causal chain traced on a worked example |
| Illusion of depth | Fluent vocabulary, but cannot trace the steps | Ask for the trace; teach the step that is skipped |
| Boundary blindness | Applies the idea everywhere | Near-miss and failure cases |
| Inert knowledge | Can explain but cannot apply it to their own case | Transfer to the user's actual problem |

Probe with one to three discriminating questions: a correct model and each
plausible wrong model give different answers. Ask the user to predict, explain
why or choose between two close cases. "Does that make sense?", definitions and
trivia do not diagnose. Prefer evidence over asking: do not quiz on what the user
has already demonstrated. A wrong answer suggests a possible gap, not a confirmed
diagnosis; wording, arithmetic or a source error may explain it. In one-shot mode,
infer useful prerequisites and likely gaps without requiring a response.

## 4. Explain at the gap

Begin from what the user already knows and teach one new idea per step:

- **Need first.** Show what goes wrong without the concept, so it reads as a
  solution to a problem rather than a rule to memorize.
- **Mechanism as a trace.** Walk a worked example with actual numbers, states or
  code paths, step by step, and say why each step follows.
- **Deliberate examples.** Pair the canonical case with a contrasting case that
  changes exactly the feature that matters, add a boundary or failure case, and
  finish with the user's own case. Prefer examples from the user's domain.
- **Misconceptions directly.** State the wrong model fairly, show why it is
  plausible, show the case where it predicts wrongly and the correct model does
  not, then give the replacement.
- **A second representation** (table, timeline, diagram, formula) when the
  structure is relational, spatial or temporal and words hide it.
- **Analogies with limits.** Map each part explicitly and say where the analogy
  stops holding.

Keep each segment within explain-concise's load discipline. Do not re-teach what
the user has shown they know. Mark inferred or contested points as such.

## 5. Make the user construct

In interactive mode, ask one to three follow-up questions aimed at the likely gap,
in rising difficulty: predict, discriminate, explain why, find the boundary,
transfer, find the flaw in a plausible argument, or construct a breaking input.
Before asking, know the model answer and the likely wrong answers and what each
reveals. Let the user attempt first. Offer a hint that narrows the search before
giving a solution. If the user asks for the answer, give it with its reasoning.
Offer further practice only when it fits their requested mode. Read
[questions and diagnosis](references/questions.md) for question design and
answer handling.

## 6. Respond to the answer and iterate

- Correct answer with correct reasoning: raise difficulty, move to the next gap or stop.
- Correct answer with missing or shaky reasoning: ask for the why before moving on.
- Wrong answer: check which model might explain it, re-explain that link with a new
  example (not the same explanation repeated), then ask a fresh question of the
  same structure.
- The user's objection is right, or the source is ambiguous: say so plainly and
  correct the explanation. Do not defend a flawed explanation to look consistent.

Use performance on a fresh question as evidence beyond self-report. Keep a
compact record per target: what was attempted, whether hints or a worked answer
were supplied, observed reasoning and remaining uncertainty. Distinguish unaided,
aided and unobserved performance. These are observations in this session, not
proof of durable learning. Use the checkpoint method when a session needs resuming.

## 7. Cross-check the explanation and the understanding

For content: check load-bearing claims against sources before teaching them. For
consequential or contested material, when independent review is authorized and
available, give a fresh evaluator the sources and the user's purpose first, then
the explanation and questions, and ask for factual errors, misleading
simplifications or analogies, missing steps and questions that fail to
discriminate. Report whether a check was independent or a self-check.
Keep the user's head model and reasoning unchanged. Use latest Luna/max for
simplest direct extraction, Terra/max for bounded moderately complex evaluation,
and Sol/xhigh for long-horizon coupled judgment, with max for a concrete deeper
reasoning need. Evaluate fit before cost; length alone does not justify Sol/max.
The usual Astra primary may check a claim or adjudicate directly, without another
Astra child. When adversarial review is warranted, it judges actual evidence
without favoring Sol and preserves required non-author checks for its own explanation.
Resolve supported pairs and retain the task budget.
Apply these defaults automatically; the primary may override a later dispatch
within user constraints without changing task defaults or the running child.

For understanding: seek converging evidence from different question types when
the user wants practice, for example prediction and transfer. One right answer
can be a guess or a surface pattern match; two answers are not a mastery
certificate either. Report the specific observed capability and assistance.
Durable retention and transfer to other settings remain untested unless actually
assessed; do not extend the session merely to fill a quota.

## Use cognitive operations as the loop needs them

| Stage | Operations |
| --- | --- |
| Targets | restate, anchor |
| Own model | reconstruct, abstract, ground, challenge, verify |
| Diagnosis | unknowns, assumptions, prediction |
| Explanation | ground, reframe, compare, transfer |
| Questions and answers | test-idea, challenge, grill-style rounds |
| Finish or pause | synthesize, open, checkpoint |

These operations are methods inside cogfree when available; test-idea is an alias
of its test method. Load only a useful method or perform the reasoning directly;
none is a required invocation. Repeat an operation only when new
evidence from the user or the source gives it something new to work on.

## Finish

Stop when the requested explanation is complete, sufficient practice evidence
has been gathered for the user's purpose, the user redirects, or another round
adds little. Close with the model and important limits. In interactive mode,
describe the particular capabilities observed, assistance given and unobserved
targets; offer a harder challenge only when useful and welcomed. Do not run a fixed number of rounds,
grade the user, or lecture on learning science. See the
[worked session](references/session-example.md) for the whole loop on one topic.
Answer in the user's language.
