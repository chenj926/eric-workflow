---
name: perf-insight
description: Find, fix and explain performance problems on hot paths without changing results. Use when something is slower than expected (fps ceiling, latency creeping up, slow training, data loading or pandas/NumPy code), when reviewing code that runs per frame, request, sample or row, or when an optimization needs a measured, teachable write-up.
---

# Find the per-iteration cost, fix it, teach it

Most large speedups are not clever. Something runs N times that should run once, or
runs in the slow layer (Python per element, the allocator, a host↔device sync,
polling) when a fast one exists. Same output, large gain.

In Python the rule of thumb is control plane versus data plane: Python decides what
to do, while NumPy, PyTorch, pandas, Arrow or a C/C++ extension does the per-element
work. A Python loop over elements of numeric data is the first suspect.

Local optimization can hide a global loss. A stable training loop that uses 40% of the
GPU's memory, or a secure socket handler that blocks the event loop for every other
client, passes its own checks and still fails the system. Before tuning, read the
project's stated budgets (hardware, concurrency, latency) and measure against them:
for GPU work report throughput, utilization (`nvidia-smi dmon`) and peak memory
(`torch.cuda.max_memory_allocated`) against the device's capacity, and find batch size
by measurement.

## 1. Get a number before reading code

Find the loop that scales: per frame, request, sample, batch, epoch, row. Put timers
around its stages or run a profiler (py-spy, cProfile, line_profiler, torch.profiler,
the platform's frame profiler). Turn the budget into arithmetic: at 60 fps a frame
has 16.7 ms, so a 27 ms step alone caps the loop near 37 fps. Let the measurement
choose where to look.

## 2. Ask the per-iteration questions

For the loop body, ask what it allocates, copies, syncs or waits for, recomputes
although invariant, reads or writes, and how its cost grows with input size, and
whether it runs per element in interpreted Python. The
[pattern catalog](references/patterns.md) lists the usual answers and their fixes.

## 3. Fix without changing results

Prefer removing work (hoist, reuse, batch, a better algorithm) over micro-tuning.
Prove equivalence: new output equals the old or a simple reference on varied and edge
inputs, with float tolerance and ordering or stability requirements stated. Check
second-order effects: memory, startup cost, determinism, thread safety of shared
pools, latency vs throughput. If the hot path is outside the task's scope, report
the finding with its measurement instead of changing it.

## 4. Measure again

Same input, same machine, warm runs, several repeats; report the median and spread.
Synchronize the GPU before reading a timer. Report the metric the user feels (fps,
p95 latency, epoch time), not only a micro-benchmark.

## 5. Write the insight note

Turn a real find into a short note a teammate learns from. Lead with the symptom
people saw, give the mechanism with numbers, then the fix and the measured result,
and end with the habit worth keeping. Five to ten lines, numbers inline:

```text
Symptom      what users saw, with a number
Root cause   mechanism: cost per iteration × iterations, why it was there
Fix          what changed, any one-time cost
Result       before → after on the user-facing metric, how measured
Side effects other things this improved or changed
Lesson       the general habit; when it was introduced (git blame) if that teaches something
```

See [an example note](references/example.md). Address the user in their configured
language rule; write to a team channel in the team's language.
