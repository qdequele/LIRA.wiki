# Tests: storage on ZeroDB

What was run to move LIRA from LMDB to [ZeroDB](https://github.com/qdequele/ZeroDB), and what came out. The tests of the engine itself are on [Tests: ZeroDB engine](Tests-ZeroDB-engine).

**Summary**

| Test | Date | Result |
|---|---|---|
| LIRA's test suites on ZeroDB | 2026-12-04 | Every suite passes; the one test that reads an LMDB database is ignored by decision |
| cellulite 0.4.0 ported to ZeroDB | 2026-12-04 | 8 unit tests pass, same answers as on LMDB for 3,600 polygons; two soundness fixes |
| hannoy 0.3.0 ported to ZeroDB | 2026-12-04 | Same snapshots as on LMDB: identical HNSW graphs for the tests' seeded inputs |
| Vendored stores, still on LMDB | 2026-12-04 | arroy 52 of 52; hannoy 34 pass, 10 stale snapshots |
| Pages read per query, simulated cold latency | 2026-12-05 | A cold query needs 73 to 319 fetches at p50, only 5 to 9 of them dependent |
| Speed, memory and disk of LIRA against Meilisearch | | **Not measured yet** |

## 1. LIRA's test suites on ZeroDB

Merged on 2026-12-04 in [#7](https://github.com/qdequele/LIRA/pull/7). The entry of `CHANGES.md`:

> **Storage on ZeroDB instead of LMDB** (`CHANGES.md`, section 1)

**What**

- LMDB and its Rust connector, heed, are removed. Every crate stores its data through `zerodb-typed`, the typed API of [ZeroDB](https://github.com/qdequele/ZeroDB), pinned to ZeroDB commit `8372b98`.
- The vector stores `arroy` 0.9.0 and `hannoy` 0.3.0 and the geo store `cellulite` 0.4.0 are vendored in `external-crates/` and ported to `zerodb-typed`. They share the index's environment and write transaction, so they had to move with it.
- The data file of an environment is named `zerodb.dat`, where LMDB's was `data.mdb`. Snapshots and compaction take the name from `milli::constants`.
- No identifier, comment or dependency names heed any more (`zerodb_typed::`, `StoreError`, `milli::codec`).
- The OpenLDAP license, which covered the LMDB connector, is dropped.

The port touched 109 files (+1,511 / −1,614 lines) before the rename of the heed identifiers.

**Why**

- To let the storage layer change at ZeroDB's pace instead of heed's and LMDB's.
- LIRA calls ZeroDB's own API directly, with no storage abstraction and no LMDB backend kept beside it, so that later storage experiments are not limited to what both engines can do.

**Result**

Correctness only, on a debug build on macOS (2026-12-04):

| Crate | Tests |
|---|---|
| milli, unit tests | 274 pass, 3 ignored |
| milli, `tests/` | 92 pass |
| index-scheduler | 80 pass |
| dump | 24 pass |
| meilisearch-types | 13 pass |
| meilisearch-auth | 4 pass |
| meilisearch, unit tests | 12 pass, 2 ignored |
| meilisearch, `tests/integration.rs` | 1,016 pass, 9 ignored, 1 fails |
| arroy (vendored) | 52 pass, 12 doctests pass |
| cellulite (vendored) | 9 pass, 1 ignored |
| hannoy (vendored) | 34 pass, 1 ignored, 10 fail |

- No snapshot of milli or index-scheduler changed.
- The one failing integration test, `import_v1_12_0`, opens a database written by LMDB. It is now ignored (see Limits).
- The 10 hannoy failures were stale snapshots that recorded version `0.2.0` where the crate writes `0.3.0`. They failed the same way on LMDB, and the snapshots are now updated.
- In hannoy's tests, the HNSW graphs built on ZeroDB are identical to the ones built on LMDB.
- 18 `unsafe` blocks around cursor writes are gone from LIRA, and more from the stores: ZeroDB's write iterator makes those calls safe.
- The port found two soundness problems in cellulite, both fixed: `FrozenItems` now owns a copy of its items, and the value codec checks alignment instead of assuming it.

**Speed, memory and disk size are not measured yet.**

**Limits**

- **LIRA does not read LMDB data**, by decision. An instance moves by a full reimport of its documents and settings. There is no migration tool and no upgrade path from a Meilisearch database.
- The tests and CI workloads that upgrade a database written by a Meilisearch release do not run. CI runs only the declarative workload that starts on this build.
- **No Windows build**: ZeroDB does not compile on non-Unix targets.
- Every storage line now differs from upstream Meilisearch, so rebasing on upstream is harder.
- A ZeroDB change reaches LIRA only when the pinned commit moves.
- No test compares a snapshot made on ZeroDB with one made on LMDB.
- The copy in cellulite's `FrozenItems` has a cost that is not measured.

Other facts recorded with the port (IRBench design note 08):

- ZeroDB was at `915ec1a` for the port and `8372b98` after the rename of the heed identifiers. The tests gave the same results after the rename; hannoy was not run again, since its change is the path rename only.
- Seven of the eight declarative workloads of `workloads/tests/` start from an LMDB release, so CI runs only `task_queue_compaction.json`.
- 137 parameters became `&impl TxnRead`, and 6 tests were changed to commit before they search.

## 2. cellulite 0.4.0 on ZeroDB (spike)

Done on 2026-12-04, on ZeroDB `21591aa`, before the store was vendored. Machine and build were not recorded.

- All 8 unit tests pass, and their snapshots do not change. The 3 README doctests that compile pass.
- The upgrade test needs a file the published crate does not ship; upstream ignores it too.
- A new test makes a build spill its dirty pages to disk (`max_dirty_bytes(0)`, 128 pages) and checks three things:
  - the build did spill;
  - the query answers and the stats are those of a build with no limit;
  - both are the answers of upstream cellulite on LMDB for the same 3,600 polygons.
- Clippy gives the same warnings as upstream.
- The port needed two soundness fixes: `FrozenItems` owns a copy of its items, and the value codec checks the 64-bit alignment. The check never failed in the tests.

Limits: the memory cost of the `FrozenItems` copy during a build is not measured.

## 3. hannoy 0.3.0 on ZeroDB (spike)

Done on 2026-12-04 on a Mac, on ZeroDB `b0fb4bb`, with upstream hannoy 0.3.0 on LMDB run beside it.

- 42 of hannoy's 44 unit tests and all 16 doctests pass on ZeroDB. The 2 others convert arroy databases and were compiled out at that stage.
- 10 tests fail on their snapshots on both engines: the published snapshots record version `0.2.0` and the crate writes `0.3.0`. LIRA updated them later.
- Every snapshot was written out on both engines, one test at a time:
  - the 15 inline snapshots that differ from the committed ones are identical on ZeroDB and on LMDB;
  - the 2 file snapshots are identical;
  - every other snapshot matches its committed value on both.
- So ZeroDB builds byte-identical HNSW graphs for the tests' seeded inputs.
- Run in parallel, upstream on LMDB fails 9 to 12 tests with `EINVAL` at the first write transaction; ZeroDB passes them all. The likely cause is LMDB's mapping limit on that Mac (each test maps 10 GiB). This was not checked.
- No soundness fix was needed.

Limits: graph equality says nothing about speed. No performance was measured.

## 4. The vendored stores before the port (on LMDB)

2026-12-04, LIRA branch `qdequele/vendor-stores` at `fddc4d734`: arroy 0.9.0, cellulite 0.4.0 and hannoy 0.3.0 copied into `external-crates/`, byte-identical to their crates.io releases except for hannoy's Python bindings.

- arroy: 52 of 52 tests pass.
- hannoy: 34 pass, 1 ignored, and the 10 stale snapshots fail.
- cellulite: its tests do not compile against heed 0.23, as on crates.io.

## 5. Pages read per query and simulated cold latency

Run on 2026-12-05 for the design of an index served from object storage (IRBench design note 09). No real object storage was used: the latencies are computed from traces.

**Method**

- LIRA `c801170a3` on ZeroDB, 4 KiB pages, default settings, keyword queries.
- ZeroDB built with `--cfg zerodb_page_trace`, which records every page the read path lends ([ZeroDB #197](https://github.com/qdequele/ZeroDB/pull/197)).
- IRBench's `page-trace` and `cold-sim` commands replay the traces. Every query of each dataset's test split runs once, one at a time.
- "Compacted" is the index after `POST /indexes/{uid}/compact`.
- The machine was not recorded.

**Pages per query**

| Dataset | Documents | Index as indexed / compacted | Pages per query, p50 / p99 | 128 KiB units, p50 / p99 | Share of the file read by all queries |
|---|---|---|---|---|---|
| NFCorpus | 3,633 | 69 / 53 MiB | 141 / 308 | 73 / 151 | 38% |
| SciFact | 5,183 | 96 / 75 MiB | 252 / 441 | 131 / 222 | 41% |
| FiQA | 57,638 | 522 / 307 MiB | 654 / 987 | 322 / 445 | 33% |
| ESCI (US, small) | 482,105 | 4,106 / 3,263 MiB | 1,425 / 2,657 | 338 / 724 | 49% |

- Opening an index (`GET /indexes/{uid}/stats`) reads no index page. The first query pays for it, and its page count is close to the median.

**Simulated cold latency**

- A fetch is one ranged GET: 30 ms to the first byte, then 100 MiB/s, for a run of missing 128 KiB units that touch.
- Cold means each query runs alone on an empty cache. The index is as indexed.
- "Serial" blocks on each miss. "16 in flight" and "no limit" start a GET as soon as the page that points to it has arrived; they ignore dependencies between lookups, so they are lower bounds.
- "Critical path" is the number of GETs on the longest chain of dependent fetches.
- ESCI's latencies come from 1,000 of its 8,956 queries, drawn at random.

| Dataset | Critical path, p50 / p99 | GETs, p50 / p99 | Serial, p50 / p99 | 16 in flight, p50 / p99 | No limit, p50 / p99 | Whole file, 16 streams |
|---|---|---|---|---|---|---|
| NFCorpus | 5 / 6 | 73 / 151 | 2.3 / 4.7 s | 281 / 500 ms | 156 / 188 ms | 0.07 s |
| SciFact | 6 / 7 | 131 / 222 | 4.1 / 6.9 s | 469 / 719 ms | 188 / 220 ms | 0.09 s |
| FiQA | 6 / 7 | 319 / 443 | 10.0 / 13.8 s | 1.06 / 1.41 s | 188 / 220 ms | 0.36 s |
| ESCI | 6 / 9 | 315 / 716 | 9.9 / 22.4 s | 1.16 / 2.41 s | 189 / 282 ms | 2.6 s |

- The critical path is 5 to 9 GETs on every dataset, from 69 MiB to 4 GiB.
- Compaction removes about 20% of the fetches: on ESCI, 315 to 246 GETs at p50, and 1.16 to 0.85 s with 16 in flight. The critical path does not change.
- Units of 256 KiB cut the serial time by 7 to 20%; units of 64 KiB raise it by 10 to 15%.
- With the queries run in order on one cache, the median query fetches nothing on NFCorpus, SciFact and FiQA, and about 8 units on ESCI.
- Up to a few hundred MiB, downloading the whole file with 16 streams is faster than one cold query with 16 fetches in flight.

**Limits**

- Keyword queries only. Vector and hybrid queries, and an index near 20 GiB, are not traced.
- The two parallel models are lower bounds. How much of them a real engine keeps is not known.
- No fetch against real object storage was made.

## Not measured yet

- **LIRA against Meilisearch: indexing time, search latency, throughput, memory and disk size.** The IRBench lab protocol exists (`irbench run --engines meili,lira --datasets scifact,fiqa,nfcorpus,esci`, 3 repetitions), but no run is recorded.
- A snapshot made on ZeroDB compared with one made on LMDB.
- The update and delete workloads, the `kill -9` loop on LIRA, map-full handling and a 24-hour soak planned in the storage design.
- hannoy and cellulite performance on ZeroDB.
