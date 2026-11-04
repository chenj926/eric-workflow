# Hot-path patterns and fixes

Each entry: the smell, why it costs, the usual fix. All fixes are meant to keep
outputs identical; verify that with an equivalence check.

## Allocation and growth

- **Buffer allocated, resized or zero-filled every iteration** (per-frame vector,
  `resize()` on an empty container, `np.zeros` inside the loop). Allocation and
  initialization are paid N times. Preallocate once, reuse, or keep a small pool or
  ring buffer sized to the pipeline depth; `reserve()` when only capacity is needed.
- **Growing a container element by element, then converting** (`list.append` then
  `np.array`, `pd.concat` inside a loop, string `+=`). Repeated reallocation and
  copying. Preallocate and fill, or collect plain lists and build once; `"".join`.

## Repeated work

- **Invariant recomputed inside the loop**: regex compile, config parse, tokenizer
  or model load, a constant matrix. Hoist it out.
- **One query or API call per item (N+1)**. Round-trip latency × N. Batch the
  query, join, or fetch once into a dict.
- **Rebuilding expensive library objects per trial or fold**: construct the GBDT
  dataset object (LightGBM `Dataset`, XGBoost `DMatrix`/`QuantileDMatrix`, CatBoost
  `Pool`) once and reuse it while binning and feature parameters are fixed.
- **Refitting from scratch when an incremental update exists**. Check whether the
  library supports warm start or incremental factorization before re-solving.

## Algorithm and data structure

- `x in list` inside a loop → `set` or `dict`.
- Insertion sort, or sorting inside a loop → sort once; `heapq` for top-k; `bisect`
  for sorted inserts.
- Nested-loop join → hash join (`dict`, `pd.merge`).
- Recomputing window or cumulative statistics → prefix sums, monotonic deque.

## Interpreter overhead (Python)

- Per-element Python loops over arrays → NumPy broadcasting and vectorized ops; often
  one to two orders of magnitude faster.
- pandas `iterrows` / `apply(axis=1)` → column operations, `np.where`, `np.select`,
  `groupby().transform`.
- Looping over a batch dimension in torch → batched ops or `torch.vmap`.

## Data movement and synchronization (ML, GPU)

- `.item()`, `.cpu()`, printing a tensor each step forces a device sync → keep
  metrics on device, log every k steps.
- Host→device copies without pinned memory → `pin_memory=True` with
  `non_blocking=True`.
- Data loading starves the GPU (`num_workers=0`) → more workers,
  `persistent_workers`, prefetching.
- Accidental copies (`.copy()`, repeated `ascontiguousarray`, chained pandas ops) →
  views or in-place operations where aliasing is safe.

## Waiting and coordination

- **Polling, or polling stream B only after A arrives**. Serializes producers and adds
  latency each cycle. Let producers run independently and hand off via callbacks,
  queues or condition variables.
- **"Latest only" pairing across streams**. Small per-pair delays accumulate into
  drift. Match by nearest timestamp within a tolerance window and drop unmatched
  frames.
- **Lock held across I/O or heavy work** → shrink the critical section.

## I/O and logging

- Per-record writes, unbuffered I/O, JSON per row → batch, buffered writers, columnar
  formats (Parquet), memory-mapping.
- Logging or string formatting inside the hot loop → lazy formatting, sampling.

## Measurement traps

- Timing GPU work without synchronizing.
- Including first-run JIT, cache warm-up or lazy initialization in the timing.
- Measuring a debug build, or with profiler overhead dominating.
- A benchmark input too small to show how cost scales.
