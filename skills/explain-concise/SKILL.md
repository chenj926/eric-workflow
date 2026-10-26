---
name: explain-concise
description: Explain a topic, result or artifact at a level the user can hold in working memory, keeping the answer, load-bearing ideas and decision-changing caveats. Use when the user wants the gist, orientation before detail, or a short account of long work that must not drop what matters.
---

# Explain the gist without losing what matters

A concise explanation succeeds when the user can state the core in their own
words and would not act wrongly because of something left out. Shortness comes
from choosing what to keep, not from cutting evenly. This skill serves the person
in the conversation; a document for other readers belongs to write-docs.

## Fix the question and purpose first

Recover what the user asked, why they need it (decide, review, resume, learn),
what they have already shown they know and the terms they use. Purpose decides
importance: the same design explained for a merge decision and for a newcomer
keeps different facts. Read the actual source (code, results, research record,
document) before summarizing it; a summary of another summary inherits its
errors and omissions. Ask only when two plausible purposes would produce
materially different explanations and context cannot decide between them.

## Select load-bearing content

| Keep | Keep it when |
| --- | --- |
| The answer or main claim | Always; it is what the user asked for. |
| The few ideas the answer rests on | Without one, the answer looks arbitrary or would be misapplied. |
| Decision-changing caveats | An exception, failure mode, unmet gate, cost or evidence limit would change what the user does. |
| Status | The user could mistake verified for inferred, proposed for implemented, or contested for settled. |
| One concrete anchor | A number, trace or small example removes ambiguity faster than another sentence. |

Everything else is detail: history, method narration, secondary alternatives,
exhaustive lists and internal names the user does not need. Leave it out. Name an
omitted area only when knowing it exists helps the user interpret or use the answer.

Prefer omission over distortion. A simplification must stay true within a stated
scope ("for a static scene", "roughly", "in the common case"). Do not offer an
approximation the user would later have to unlearn. Never compress "not tested"
into "works", a proposal into current behavior, or a disputed finding into a fact.

## Shape it for limited working memory

Lead with the answer in one or two sentences. Support it with a small number of
chunks, often around four at the top level. This is an editing heuristic, not a
fixed limit on human understanding; use the number of meaningful chunks the
purpose and the user's knowledge require. Give each chunk one point and connect
it to the answer. Put a decision-changing caveat where the user will act on it,
not in a trailing pile of disclaimers.

Remove load that does not serve understanding. Use the user's terms; introduce
only necessary new terms and define each once; keep one name per concept; expand
acronyms and avoid internal identifiers the user has not seen. Keep a referenced
number, figure or code fact beside the sentence that uses it. Use a table only for
a real comparison and a diagram only for real structure or sequence. For a long
artifact, first give its map (the few parts and how they connect), then only the
part the user needs now.

Match depth to the user. Do not re-explain what they have shown they know; for
an expert, extra guidance is noise. A newcomer may need one prerequisite stated in
a sentence. If the topic cannot be made correct at this length, say so and offer a
deeper explanation instead of sending a short but misleading one.

These steps use the cognitive operations restate, anchor, compress, ground and
open. They are available as methods inside cogfree in this collection; load only
a useful method, or do the reasoning directly. No separate invocation is required.

## Check before sending

- Restate: can the core be said in one sentence that answers the actual request?
- Omission: is any cut item decision-changing for this purpose? Restore it.
- Fidelity: does each simplified sentence stay true as literally written?
- Load: check whether each new concept or top-level point helps this purpose;
  merge or cut distractions without hiding a necessary distinction.

End with, at most, a short pointer to what was left out or where to go deeper,
or one check question when a likely misunderstanding would be costly. Do not
append a menu of follow-ups, a quiz or a recap that repeats the explanation. When
the user asks about one part, expand that part only. Answer in the user's language.

Read [examples](references/examples.md) when summarizing long research or review
results, explaining a mechanism briefly, or reporting status with evidence limits.
