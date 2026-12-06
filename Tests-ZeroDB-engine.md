# Tests: ZeroDB engine

[ZeroDB](https://github.com/qdequele/ZeroDB) is LIRA's storage engine. This page sums up the tests and benchmarks recorded in its repository; each section links to the full report. They were run on ZeroDB itself, most of them before LIRA used it, and several with Meilisearch v1.55 through the heed adapter, not with LIRA.

In every table, a ratio is ZeroDB's time divided by LMDB's: under 1.00, ZeroDB is faster. LMDB is the Meilisearch fork vendored by `lmdb-master-sys 0.2.6`, through heed 0.22.1.

LIRA pins ZeroDB at commit `8372b98`. The reports below were made on earlier commits.

## Correctness

Source: [`docs/PROVENANCE.md`](https://github.com/qdequele/ZeroDB/blob/main/docs/PROVENANCE.md), which lists what is verified and what is not.

| Harness | What it does | Recorded result |
|---|---|---|
| Differential oracle | Runs one sequence of operations on LMDB, on ZeroDB and on ZeroDB through the heed adapter, and compares return values, error codes and iteration order | Part of the workspace tests: 1,185 passed, 0 failed, 0 ignored (2026-11-20) |
| Fuzzing | Differential fuzzer and two decoder targets, on x86-64 and aarch64: about 20 minutes on each pull request, about four and a half hours each night | Found a `SIGSEGV` in LMDB's `_mdb_cursor_put`, which also reproduces on stock LMDB 0.9.36 ([`docs/UPSTREAM-BUGS.md`](https://github.com/qdequele/ZeroDB/blob/main/docs/UPSTREAM-BUGS.md)) |
| Crash and fault injection | Builds the file images a crash could leave between two syncs, and kills real processes with `SIGKILL`; the reopened file must hold one committed prefix | 250 cycles per pull request, 10,000 each night; 6,793 cycles in the run of 2026-11-20 |
| I/O errors | Injects `EIO`, `ENOSPC` and short writes on the data file | Found that a failed meta write left the environment writable; fixed (ADR-0047) |
| loom, miri, sanitizers | Model checking of the reader table and the writer lock; miri on each pull request; ThreadSanitizer and AddressSanitizer each night | miri found undefined behaviour in the read path's borrows; fixed (ADR-0021) |
| Consumer suites | Meilisearch's and hannoy's own tests on ZeroDB through the heed adapter, with no source change | 2026-11-20: Meilisearch v1.55.1 (`milli`, `index-scheduler`) 448 passed, 0 failed, 4 ignored; hannoy v0.2.0 59 passed, 0 failed, 1 ignored |

### Hardening run of 2026-11-20

[Report](https://github.com/qdequele/ZeroDB/blob/main/docs/hardening-runs/2026-11-20-macos-arm64-16k-page-size-matrix.md). Apple M6, 12 CPUs, macOS with 16 KiB pages, commit `bf82af2`.

| Step | Result | Time |
|---|---|---|
| `cargo test --workspace` | pass | 962 s |
| Crash harness, 4 KiB pages | pass, 2,244 cycles | 37 s |
| Crash harness, 16 KiB pages | pass, 2,273 cycles | 30 s |
| Crash harness, 64 KiB pages | pass, 2,276 cycles | 32 s |
| Reader/writer stress, 180 s each | pass | 362 s |
| Fuzz `diff_ops`, native, 600 s | pass, 30,619 inputs | 601 s |
| Fuzz `diff_ops`, heed adapter, 600 s | pass, 35,633 inputs | 602 s |
| Fuzz `fuzz_page_decode`, 600 s | pass, 33,704,730 inputs | 601 s |
| Fuzz `fuzz_image_open`, 600 s | **fail** (exit 71) | 461 s |

- The run's verdict is "fail (1 step)". The report puts the failure on the runner: libFuzzer stopped at its 2,048 MB memory limit, and the input replays in 0 ms.
- Run again in fork mode: 600 s, 13,277,549 inputs, no crash, no timeout, no out-of-memory stop. The other steps were not run again.

### Not verified

From `docs/PROVENANCE.md`:

- No independent audit of the `unsafe` code.
- No power-loss test on a real device.
- No run on a kernel with 64 KiB pages.
- No 24-hour fuzz soak.
- No Windows support.

## Speed against LMDB

Method: [`docs/PERFORMANCE.md`](https://github.com/qdequele/ZeroDB/blob/main/docs/PERFORMANCE.md). Reports: [`benches/results/`](https://github.com/qdequele/ZeroDB/tree/main/benches/results).

### Reference run, 2026-11-12

[Report](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-12-ladder-meilisearch-graviton-gp3.md), with every rung. AWS `c8g.xlarge` (Graviton4, 4 vCPU, 8 GiB), EBS gp3 at baseline, ext4, 4 KiB pages, commit `d70dbe9`. One run.

| Area | Ratio to LMDB |
|---|---:|
| Durable commits | 0.98–1.00× |
| Commits without sync, of 10,000, 100 and 1 put | 0.93×, 1.01×, 1.15× |
| Point reads | 0.62–0.95× |
| Seeks | 0.80–0.97× |
| Full scans | 1.01–1.03× |
| Range scans | 0.77–0.78× |
| Paged listing (skip, take) | 0.25× |
| Sequential and random puts | 0.93–0.94× |
| `APPEND` puts | 1.18× |
| Values of 4 KiB and of two pages | 1.09× |
| Write-cursor rewrite | 1.26× |
| Per-key deletes | 1.27–1.28× |
| Deletes through the write cursor | 1.40×, 1.55× |
| `clear` | 1.50× |
| `delete_range` | 0.54× |
| Mixed reads and writes over 8 databases | 0.95× |
| Empty write transaction | 3.49× |
| Reopen an environment | 0.91× |
| Create an environment | 27.8× (60.9 ms against 2.19 ms) |
| Raw and compacting copy | 1.12×, 1.20× |

Meilisearch v1.55.0 on the same host (20 runs per engine, order alternated):

| Workload | LMDB | ZeroDB | Ratio |
|---|---:|---:|---:|
| `movies.json` indexing, total self time | 6.830 s | 6.666 s | 0.98× |
| … `indexing::scheduler::commit` | 274.4 ms | 320.5 ms | 1.17× |
| `search/movies.json`, total self time | 9.1 ms | 9.1 ms | 1.00× |

- Creating an environment is slow by design: ZeroDB syncs the new file and its directory. It is paid once per environment.
- Limits: one host, one volume type, one run. Only the small movies workloads were run with Meilisearch.

### Cold-cache reads, 2026-11-12

[Report](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-12-cold-cache-reads-graviton-gp3.md). Same host type. 30,000,000 records of 100 bytes, and 1,500,000 records of 3,000 bytes; each cell is one 60-second process limited to 1 GiB of memory, started after a cache drop.

- At the same page size, ZeroDB and LMDB are within 3.5% on the twelve pairs of rows, with the same disk reads per read.
- Random gets, 4 KiB pages, no read-ahead, one thread: 1,566 gets/s for ZeroDB and 1,622 for LMDB on the small records; 1,515 and 1,519 on the large ones.
- Read-ahead halves random gets on 4 KiB pages, for both engines.
- 16 KiB pages with read-ahead give the fastest range scans: 563 scans/s against 306 on the small records.
- Limits: one run per cell; the data was never updated.

### Vector storage layouts, 2026-12-05

[EC2 report](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-12-05-vector-layout-ec2.md), [macOS report](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-12-05-vector-layout-macos.md). 500,000 hannoy-shaped records at 768 and 1,024 dimensions, stored one vector per value ("item") or 64 per value ("chunk"). This compares ZeroDB with itself.

Steady state on Graviton4, 4 reader threads:

| Dimensions | Reads | Gets/s, item | Gets/s, chunk | Chunk ÷ item |
|---:|---|---:|---:|---:|
| 768 | uniform | 6,083 | 5,288 | 0.87× |
| 768 | Zipf 0.99 | 31,399 | 21,770 | 0.69× |
| 1,024 | uniform | 2,433 | 6,412 | 2.64× |
| 1,024 | Zipf 0.99 | 11,464 | 27,987 | 2.44× |

- Chunks do not help a read that misses the cache (0.55× at 768 dimensions, 0.95× at 1,024).
- An update of a chunk that is not in the cache reads 32 to 55 pages per record: 46 records/s against 88,529 for single items at 768 dimensions.
- A vector that starts at byte offset 5 costs 38 to 71% more per distance on Graviton4, and 31 to 49% more on Sapphire Rapids with AVX2, when the data is in cache.
- Both ideas are recorded as blocked or rejected in the ledger. hannoy's own access pattern was not measured.

### Earlier reports

| Date | Report | Result |
|---|---|---|
| 2026-11-02 | [Bounded free-page records](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-02-bounded-free-page-records-macos.md) | A small commit after 192,000 pages were freed: 22.8 → 1.12 times LMDB. Laptop, indicative |
| 2026-11-02 | [Per-commit CPU](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-02-commit-cpu-graviton.md) | An empty write transaction costs 564 cycles against LMDB's 159; a single put, 5,722 against 2,618. The fixes tried are flat |
| 2026-11-02 | [Read path](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-02-read-path-leads-graviton.md) | Inlining small accessors: 8 rungs faster, none slower |
| 2026-11-03 | [Map growth on demand](https://github.com/qdequele/ZeroDB/blob/main/benches/results/2026-11-03-map-growth-macos.md) | Flat with the option off and on; slower with `WRITE_MAP`. Laptop, indicative |

The figures measured before 2026-11-03 used a different default (pages validated on read) and must not be compared with the reference run.

## The performance ledger

[`benches/results/perf-ledger.jsonl`](https://github.com/qdequele/ZeroDB/blob/main/benches/results/perf-ledger.jsonl) records every performance experiment, kept or not: 125 entries from 2026-07-22 to 2026-12-05.

| Outcome | Entries |
|---|---:|
| kept | 82 |
| reverted | 23 |
| abandoned | 7 |
| blocked on a decision record | 6 |
| rejected | 4 |
| parked | 2 |
| superseded | 1 |

## Not measured since the current default

From `docs/PERFORMANCE.md`: hannoy builds and searches, the Meilisearch hackernews workloads, YCSB, `WRITE_MAP`, repeat runs, and local NVMe or faster volumes.
