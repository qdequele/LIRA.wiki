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
| LIRA on ZeroDB against Meilisearch on LMDB | 2026-12-06 | Same rankings; indexing, latency, throughput, memory and disk within noise on four datasets |
| Documents compressed with a zstd dictionary (`--experimental-documents-compression`) | 2026-12-13 | TREC-COVID: `documents` −65%, index file −14.4%; import +2%, search +5 to 11%; responses byte-identical |
| Documents written in id order and appended (`--experimental-ordered-document-writes`) | 2026-12-14 | TREC-COVID: `documents` 354.4 → 283.2 MB (−20%), 88.1 MB with compression (−29%); index file −4.2%; import and update times unchanged; same documents |
| Right-edge writes and key prefixes | 2026-12-24 | FiQA import 9.179 → 8.027 s, addition 2.805 → 3.127 s. Rankings unchanged. |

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

Speed, memory and disk size were measured on 2026-12-06: see [section 6](#6-lira-on-zerodb-against-meilisearch-on-lmdb).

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

## 6. LIRA on ZeroDB against Meilisearch on LMDB

Measured on 2026-12-06 with IRBench's lab mode, run `20261206T102844Z-meili-lira_zerodb-lira_main`.

**What was compared**

| Engine | Commit | Storage |
|---|---|---|
| Meilisearch v1.60.0 | `94a613c79`, the fork point | LMDB |
| LIRA at the ZeroDB port | `c801170a3`, the merge of [#7](https://github.com/qdequele/LIRA/pull/7) | ZeroDB |
| LIRA main | `9fc8e3f65` | ZeroDB |

The first two differ only by the storage port, so their difference is the cost of ZeroDB. The third adds what LIRA merged after the port up to that commit (the `frequency` matching strategy, the search quick wins, one tokenization, and the rest).

**Method**

- `irbench run --engines meili,lira_zerodb,lira_main --datasets scifact,nfcorpus,fiqa,esci --reps 3`, IRBench at `cf95bca`, patched so that each engine builds in its own target directory.
- Each engine is built from source on the machine: `cargo build --release --locked -p meilisearch --no-default-features`.
- AWS c7i.4xlarge (Intel Xeon Platinum 8488C, 16 vCPUs, 31 GiB), Ubuntu 24.04, kernel 7.0. The engines were not pinned to CPUs, and the load generator ran on the same machine.
- 3 repetitions per engine and dataset, engines interleaved. All 36 measurements completed.
- Keyword search, top 100, engine defaults except the searchable attributes.
- Throughput is a closed loop at concurrency 1 to 32, 10 s per step; a step counts while p99 is at most 500 ms.
- A cell is the median of the 3 repetitions. IRBench calls a difference a change only when the ranges of the repetitions do not overlap and the medians differ by at least 5%.

**Result: ZeroDB against LMDB**

The rankings are byte-identical (same `rankings_sha256` for the two engines in every repetition), so nDCG@10, MRR@10 and Recall@100 are equal. Every performance difference is within noise by IRBench's rule.

| Dataset | Documents | Metric | Meilisearch (LMDB) | LIRA at the port (ZeroDB) | Difference |
|---|---:|---|---:|---:|---:|
| scifact | 5,183 | Indexing time | 2.0 s | 2.0 s | −0.2% |
| | | Latency p50 / p95 / p99 | 4.03 / 9.26 / 14.72 ms | 4.05 / 9.21 / 14.74 ms | +0.6% / −0.4% / +0.2% |
| | | Max QPS | 2,639 | 2,616 | −0.9% |
| | | Peak RSS | 773 MiB | 810 MiB | +4.7% |
| | | Index size on disk | 97.1 MiB | 97.3 MiB | +0.2% |
| nfcorpus | 3,633 | Indexing time | 1.5 s | 1.5 s | 0.0% |
| | | Latency p50 / p95 / p99 | 2.75 / 5.73 / 8.27 ms | 2.81 / 5.74 / 8.25 ms | +2.4% / +0.2% / −0.3% |
| | | Max QPS | 4,832 | 4,758 | −1.5% |
| | | Peak RSS | 981 MiB | 982 MiB | +0.1% |
| | | Index size on disk | 68.1 MiB | 68.7 MiB | +0.9% |
| fiqa | 57,638 | Indexing time | 10.7 s | 10.7 s | 0.0% |
| | | Latency p50 / p95 / p99 | 9.70 / 39.10 / 63.13 ms | 9.73 / 38.62 / 60.32 ms | +0.3% / −1.2% / −4.5% |
| | | Max QPS | 752 | 752 | +0.1% |
| | | Peak RSS | 1,707 MiB | 1,717 MiB | +0.6% |
| | | Index size on disk | 518.4 MiB | 526.6 MiB | +1.6% |
| esci | 482,105 | Indexing time | 87.2 s | 85.9 s | −1.5% |
| | | Latency p50 / p95 / p99 | 7.19 / 21.54 / 33.09 ms | 7.33 / 21.97 / 33.53 ms | +2.1% / +2.0% / +1.4% |
| | | Max QPS | 1,192 | 1,158 | −2.8% |
| | | Peak RSS | 5,660 MiB | 5,474 MiB | −3.3% |
| | | Index size on disk | 4,046.4 MiB | 4,105.4 MiB | +1.5% |

**Result: LIRA main against Meilisearch**

| Dataset | nDCG@10 | Recall@100 | Indexing time | Latency p50 | Latency p99 | Max QPS | Peak RSS | Index size on disk |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| scifact | 0.3775 → 0.4665 | 0.5318 → 0.5993 | 2.0 → 2.0 s | 4.03 → 2.35 ms | 14.72 → 4.88 ms | 2,639 → 6,838 | 773 → 1,849 MiB | 97.1 → 96.1 MiB |
| nfcorpus | 0.2568 → 0.2686 | 0.1707 → 0.1570 | 1.5 → 1.5 s | 2.75 → 2.10 ms | 8.27 → 4.62 ms | 4,832 → 8,324 | 981 → 1,635 MiB | 68.1 → 68.6 MiB |
| fiqa | 0.0633 → 0.1163 | 0.1396 → 0.2951 | 10.7 → 10.2 s | 9.70 → 5.22 ms | 63.13 → 42.98 ms | 752 → 1,300 | 1,707 → 2,773 MiB | 518.4 → 525.1 MiB |
| esci | 0.3148 → 0.3238 | 0.3819 → 0.4086 | 87.2 → 74.3 s | 7.19 → 6.46 ms | 33.09 → 21.68 ms | 1,192 → 1,477 | 5,660 → 6,180 MiB | 4,046.4 → 4,092.4 MiB |

- nDCG@10 is higher on the four datasets, and throughput is 1.24 to 2.59 times Meilisearch's.
- **Peak RSS is higher on the four datasets**, by 9% (esci) to 139% (scifact). The cause was not looked for.
- Recall@100 is lower on nfcorpus (0.1707 → 0.1570) and higher on the three others.
- Indexing time is lower only on esci (−14.8%); elsewhere it is within noise.

**Limits**

- One machine and one run. No CPU pinning, so this is not IRBench's reference hardware profile.
- Keyword search only: no vectors, no filters, no facets, no geo.
- Documents are indexed once: no updates, no deletions, no settings changes.
- The largest dataset has 482,105 documents and a 4 GiB index, which fits in the machine's memory. Nothing here measures an index larger than memory or a cold cache.
- Which change after the port explains each difference of LIRA main was not measured here.

## 7. Documents compressed with a zstd dictionary, behind `--experimental-documents-compression`

Status: merged on 2026-12-13 ([#61](https://github.com/qdequele/LIRA/pull/61)). Off by default. Copied from `CHANGES.md` entry 21.

**What**

- With the option on, each index stores the entries of its `documents` database as zstd frames (level 3) compressed with a dictionary of at most 64 KiB, trained on up to 10,000 of its documents (at most 32 MiB). The dictionary is kept in the `main` database under `document-compression-dictionary`. An index with no dictionary stores the obkvs as Meilisearch does, and no index holds both kinds of entries, so the format of an index with the option off is unchanged and needs no migration.
- The dictionary is trained in the write transaction of the first batch that brings the index to 1,000 documents or more, on the obkvs of the documents already stored and then of the batch's insertions and updates, built as the documents extractor builds them (`compress_documents.rs`). Below 1,000 documents the documents stay uncompressed.
- At the start of a batch that runs the indexer (documents or a settings change that reindexes), the indexer brings the index to the format the option asks for, in the batch's transaction: on, it trains a dictionary and compresses every stored document; off, it decompresses them and deletes the dictionary. The converted entries go to a temporary file, then the database is cleared and filled again in document id order. Rewriting them in place left the leaves as many as before and partly empty: 267 MB instead of 91 MB on TREC-COVID.
- Every reader of `documents` decompresses: `Index::document`, `documents`, `iter_documents` and `all_documents` return a `StoredDocument` (an owned or borrowed obkv); `DocumentFromDb` decompresses into the document's bump allocator, so the extractors of updates, deletions and settings changes read the old versions unchanged; search hits, the documents routes, chat, render, dumps, exports and `meilitool` go through these functions. A search request reads the dictionary once (`HitMaker`, the hydration of foreign documents). Snapshots copy the data file, with the dictionary. Decoder dictionaries are prepared once per index and dictionary id; zstd contexts are per thread.
- The index of dynamic search rules is never compressed. Clearing the documents deletes the dictionary.
- Launch option `--experimental-documents-compression` (environment variable `MEILI_EXPERIMENTAL_DOCUMENTS_COMPRESSION`, configuration key `experimental_documents_compression`), through `IndexerOpts`, `StaticIndexerConfig` and `GrenadParameters`.
- milli depends on `zstd` 0.14.5, already in the tree through `include-flate`: no new crate in `Cargo.lock`.
- Upstream Meilisearch had the same idea on an unmerged branch (`document-dictionary-compression-mk2`, around v1.12, for the legacy indexer). It was not ported: the indexer it changed no longer exists. Its ideas kept here: a sample extractor that stops early, the dictionary in `main`, the existing documents compressed when the dictionary is created.

**Why**

The `documents` database is the second largest of an index (354 MB of 1,555 MB on TREC-COVID with default settings, 74% of the index with the minimal settings). Documents of one index share their field names and much of their vocabulary, which a dictionary captures where per-document compression cannot.

**Result**

Measured on 2026-12-13 on a MacBook (Apple silicon, 12 cores), local and indicative only: other sessions were building and testing on the machine (load average 5.7 to 7.3). One release binary of commit `2eb97a37e`, option off and on, four rounds of each, alternated with the order swapped each round, each on a fresh database. TREC-COVID from IRBench (171,331 documents, 218 MB), default settings, one request. "Update" sends 17,134 documents (every tenth line, title changed) to the imported index. Sizes come from `zerodb-tools stat` after the update. Searches: the 100 TREC-COVID queries, after one warm-up pass, five passes on one keep-alive connection, after a server restart; the hits carry the whole documents. "Export" reads the 171,331 documents through `GET /documents`, 1,000 at a time. Each cell gives the median of the four runs and their range.

| | Off | On |
|---|---|---|
| `documents` database | 363.9 MB (354.5–389.4) | 129.1 MB (113.1–131.5), −65% |
| Index data file (`real_disk_size`) | 1,702.9 MB (1,694.2–1,729.5) | 1,457.4 MB (1,438.7–1,460.1), −14.4% |
| `usedIndexSize` in `/stats` | 1,566.1 MB | 1,332.7 MB, −14.9% |
| Import, batch duration | 15.60 s (15.55–16.28) | 15.91 s (15.86–16.85), +2% |
| Update of 10%, batch duration | 3.20 s (3.17–3.42) | 3.21 s (3.12–3.23) |
| Search, 20 hits, median of 500 requests | 1.26 ms (1.24–1.26) | 1.32 ms (1.27–1.38), +5% |
| Search, 100 hits, median of 500 requests | 2.26 ms (2.19–2.35) | 2.51 ms (2.45–2.58), +11% |
| Search, 100 hits, mean `processingTimeMs` | 2.73 ms | 3.04 ms |
| Export of all documents | 0.68 s (0.64–0.70) | 0.92 s (0.91–0.95) |

- Responses are byte-identical in all eight runs, off and on: the 1,000 search responses of each run (20 and 100 hits, `processingTimeMs` and `requestUid` set aside) and the export of every document.
- In the import, "extracting documents" goes from 0.06 s to 0.57–0.64 s: the sampling pass and the training. The rest of the import overlaps with it; the ranges of the two imports overlap.
- Decompression costs about 3 µs per search hit and 1.4 µs per exported document.
- The size of the compressed database varies from run to run (113 to 132 MB), as the extraction threads sample different documents and the writer receives the documents in a different order. The uncompressed database varies too (354 to 389 MB).
- Switching an existing index, from run "off2": with the option on, a batch of one document took 1.94 s (training, compression of 171,331 documents, rewrite) and left the `documents` database at 91.0 MB; with the option off again, 1.36 s and 283.6 MB. The export is identical before, between and after. Rewritten in id order, the leaves are full: 91 MB compressed and 284 MB uncompressed, against 129 and 364 MB after an import.
- A dump of a compressed index, imported on a server without the option, exports the same documents byte for byte.
- An earlier build that read the dictionary from `main` for each hit cost 17% at 100 hits (2.05 → 2.41 ms); reading it once per request brought it to 11%.
- A milli test (`documents_compression::tests`) indexes 2,000 documents with the option off and on, then replaces 400, updates 100 partially, deletes 200, changes the searchable attributes, switches the option off and on again; after each step it checks with snapshots whether the index is compressed and finds the documents, the word and facet databases identical in both indexes. milli and index-scheduler tests, the integration `documents::`, `search::`, `dumps::`, `snapshot::` and `stats::` tests, fmt and clippy on both editions pass.

**Limits**

- An index is converted only by its next batch that runs the indexer: a settings change that does not reindex, or no batch at all, leaves it in its previous format. Reading is correct in both formats.
- `rawDocumentDbSize` and `avgDocumentSize` in `/stats` report the stored, compressed size.
- The dictionary is trained once and never again: an index whose documents change shape keeps a dictionary trained on the old ones. Retraining is not implemented.
- The conversion happens in the batch's write transaction, holding a copy of the converted documents in a temporary file; its time and disk space grow with the number of documents. Not measured on a large index.
- Each extractor that reads the old version of an updated document decompresses it again.
- Not measured yet: memory, a server run, larger documents, other datasets, compression levels other than 3, and the zstd training time apart from the sampling pass.
- Outside this change: an import leaves the leaves of the `documents` database about 78% full, as the documents reach the writer in no order (364 MB against 284 MB once rewritten in id order, uncompressed).

## 8. Documents written in id order and appended, behind `--experimental-ordered-document-writes`

Status: merged on 2026-12-14 ([#65](https://github.com/qdequele/LIRA/pull/65)). Off by default. Copied from `CHANGES.md` entry 24.

**What**

- With the option on, the documents pass of the indexer sends the writes of the `documents` and `external-documents-ids` databases in the order of the document changes, and the writer puts each document whose id is greater than every id of the `documents` database with `PutFlags::APPEND`.
- **Order of the changes.** `IndexOperations::into_changes` sorts the changes of existing documents by payload position, as Meilisearch does, then puts the new documents after them, in id order (`set_new_documents_in_id_order`). Without this, two payloads in one batch give runs of new ids that are not ascending.
- **Order of the writes.** `extract_in_order` (`document_changes.rs`) runs the documents extractor on windows of chunks of 100 changes. The chunks of a window are extracted in parallel; each records its writes in a buffer (`DocumentWrites`, `channel.rs`) instead of sending them. The calling thread sends the buffers of a window chunk after chunk, through one BBQueue producer, while the next window is extracted (`rayon::join` runs its first closure on the calling thread). The first window has one chunk per thread; the next ones are sized from the bytes of the previous one, to about 32 MiB of writes, between one and 16 chunks per thread. At most two windows of writes are held in memory.
- **Appends.** The writer reads the last key of `documents` once per transaction and appends every document above it (`DocumentsAppend`, `write.rs`). The others, updates of existing documents, are put as before. A deletion between two appends does not lower the recorded key, which is still above every key.
- Deletions keep their order with the puts: a document deleted then added again in one batch is written in the order of its changes. The vector deletion of a deleted document is sent after the writes of its chunk that come before it.
- The database format is unchanged: no migration. An index built with the option on reads the same with the option off.
- Launch option `--experimental-ordered-document-writes` (environment variable `MEILI_EXPERIMENTAL_ORDERED_DOCUMENT_WRITES`, configuration key `experimental_ordered_document_writes`), through `IndexerOpts`, `StaticIndexerConfig` and `GrenadParameters`. It applies with and without `--experimental-documents-compression` (entry 21).

**Why**

An import leaves the leaves of the `documents` database about 78% full (entry 21, Limits). Measured on TREC-COVID on 2026-12-14: rewritten by `zerodb-tools dump` and `load`, which put the keys in ascending order with plain puts, the database stays the same size (355.5 → 353.6 MB); rewritten in id order with `PutFlags::APPEND`, as the conversion of entry 21 does, it is 284 MB. The order alone does not fill the leaves; the append does.

ZeroDB splits a full leaf as LMDB does (SPEC 03 §6.4): when a put lands at the end of a full leaf, an append keeps every entry on the left page and starts the right page with the new key, and a plain put moves the last entry to the new page with the new one. A `documents` leaf holds about five entries (values above 2,030 bytes go to overflow pages), so ascending plain puts leave each leaf one entry short of full, and puts in no order leave it about as full.

The other under-filled databases, from the same measurement (leaves of the database after a TREC-COVID import and a 10% update, against the same database rewritten in key order with plain puts): `word-pair-proximity-docids` 70%, `word-position-docids` 67%, `word-field-id-docids` 69%, `word-docids` 69%, `word-prefix-field-id-docids` 72%, `word-prefix-docids` 79%, `word-prefix-position-docids` 81%, `external-documents-ids` 69%, `field-id-word-count-docids` 73%. The word databases are written in key order by `--experimental-ordered-index-writes` (entry 15), which was off in this measurement. `external-documents-ids` is keyed by external id, in no order that the indexer knows; its gain would be about 1.7 MB here.

**Result**

Measured on 2026-12-14 on a MacBook (Apple silicon, 12 cores), local and indicative only: other sessions were building and testing on the machine. One release binary of commit `4221d9456`, four configurations: the option off and on, each without and with `--experimental-documents-compression`. Six alternated rounds, the order reversed every other round, each run on a fresh database. TREC-COVID from IRBench (171,331 documents, 218 MB), default settings, one request; "update" then sends 17,134 documents (every tenth line, title changed). Sizes are pages times 4 KiB from `zerodb-tools stat`. Rounds 1 to 3 ran at a load average of 11 to 64 and give sizes only; the times come from rounds 4 to 6, at a load average of 6.3 to 8.0. Each cell gives the median and the range.

| | Off | On | Compression, off | Compression, on |
|---|---|---|---|---|
| `documents` after the import, 6 runs | 354.4 MB (352.7–375.2) | 283.2 MB in every run, −20% | 123.7 MB (108.2–129.0) | 88.1 MB (87.7–88.9), −29% |
| `documents` leaf pages after the import | 61,245 (60,837–66,267) | 44,118 in every run | 29,777 (26,014–31,076) | 21,232 (21,124–21,424) |
| `documents` after the update | 355.0 MB (353.3–375.7) | 285.1 MB in every run | 123.7 MB (108.2–129.0) | 89.9 MB (89.3–90.3) |
| Index data file after the update, 6 runs | 1,694.8 MB (1,688.4–1,716.0) | 1,623.4 MB (1,623.0–1,624.0), −4.2% | 1,451.3 MB (1,434.1–1,457.3) | 1,414.6 MB (1,413.2–1,415.3), −2.5% |
| Import, batch duration, rounds 4–6 | 15.09 s (14.79–17.75) | 14.94 s (14.73–15.18) | 15.35 s (15.27–15.45) | 15.20 s (15.12–15.39) |
| Update of 10%, batch duration, rounds 4–6 | 3.02 s (2.98–3.09) | 3.02 s (3.00–3.46) | 3.24 s (3.01–3.40) | 3.03 s (3.01–3.20) |
| Peak memory footprint of the server, rounds 4–6 | 3,362 MB (3,354–3,363) | 3,225 MB (3,216–3,226) | 3,206 MB (3,206–3,213) | 3,214 MB (3,214–3,215) |

- The documents exported through `GET /documents` are byte-identical in all 24 runs.
- With the option on, the `documents` database has the same pages in every run: the documents reach the writer in id order whatever the threads do. Off, it varies by 22 MB from run to run (by 21 MB with compression). 44,118 leaves is what the conversion of entry 21 gives when it rewrites the documents in id order with appends (284 MB).
- The update leaves the option's gain in place: the 17,134 replaced documents are put without append and split 268 leaves.
- The overflow pages do not change (24,840 after the import, off and on): 14.5% of the documents are larger than 2,030 bytes and take whole pages of their own.
- Import and update times do not move beyond the noise. "Extracting documents" stays under 0.1 s off and on without compression, and about 0.6 s with it, as in entry 21; "waiting for database writes" stays at 3.0 to 3.4 s. In rounds 1 to 3, under a load average of 31 to 33, two runs with both options took 6.4 and 7.6 s waiting for the writes; the third, at 11, took 3.4 s; rounds 4 to 6 took 3.0 to 3.3 s.
- The peak footprint is lower with the option on, without compression (−137 MB); with compression it does not change. Not explained.
- Two payloads in one batch (the first 85,666 documents and the rest, enqueued while another index imported 50,000 documents; the batch held both tasks), two runs each: `documents` 366.6 and 375.9 MB off, 283.2 MB on, as with one payload; the second index, 50,000 documents in one payload, 105.2 and 106.7 MB off, 82.0 MB on. Same documents off and on.
- A milli test (`indexer::write::tests::ordered_document_writes_store_the_same_entries`) imports 3,000 documents on 4 threads with the option off and on, then deletes 200, adds 400, replaces 300 and updates 100 partially; every database has the same entries in both indexes, and the option leaves 600 `documents` leaves, fewer than without it. `document_operation::tests::new_documents_in_id_order` checks the order of the changes with two payloads. milli (345 unit tests, 92 in `tests/`) and index-scheduler (87) pass; fmt and clippy pass on both editions.

**Limits**

- The documents pass of a settings change that reindexes is not ordered: it rewrites existing documents in place, which appends do not help.
- An update of existing documents gains nothing: their keys are below the last key.
- A write too large for the BBQueue goes through the large-entry channel, which the writer can read before the frames already queued: such a document can be written before the documents sent ahead of it, which are then put without append.
- The first window holds one chunk per thread whatever the size of the documents.
- `external-documents-ids` is still about 69% full.
- Values between 2,031 and 4,096 bytes take a whole overflow page each. Packing them, or splitting dense on a plain put at the end of a leaf, is a change to ZeroDB's format or split rule and needs an ADR there; not attempted here.

## 9. Check the right edge on writes and compare long key prefixes

Merged on 2026-12-24 in [#70](https://github.com/qdequele/LIRA/pull/70) at `e3d4a5e71`.

### What

LIRA uses the core from ZeroDB `3e1a34bcb` in `external-crates/zerodb-core`.
The root Cargo patch selects it for all storage consumers. The core enables
`right-edge` and `key-prefix` by default, including in a server built with
`--no-default-features`. The other ZeroDB crates keep their original Git pin.

### Why

An increasing run of keys can skip binary search when the final separator
or leaf key determines the insertion path. For long byte keys, including
word pairs, comparing the first eight bytes as big-endian integers can skip
a full slice comparison. Equal prefixes still require comparing the tails.

### Result

On 2026-12-24, three rotating rounds per scenario on a shared Apple M6
compared release builds of Meilisearch `94a613c79`, LIRA `e9d8a81a3` and
the same LIRA with both changes. All used eight indexing threads, a 16 GiB
budget, no server default features, the same allocation and RSS probe,
and identical query and index settings per corpus. Times are medians from
local HTTP submission through task completion, including all three
successive batches for FiQA. The addition measures only the second of
two interleaved halves of FiQA, adding 28,819 new documents.

| Workload | Meilisearch | LIRA before | LIRA after |
|---|---:|---:|---:|
| FiQA, 57,638 documents | 9.803 s | 9.179 s | 8.027 s |
| SciFact | 1.572 s | 1.457 s | 1.333 s |
| NFCorpus | 1.729 s | 0.992 s | 1.049 s |
| FiQA addition | 2.885 s | 2.805 s | 3.127 s |

On the three-batch import, server CPU time fell from 20.86 to 20.05 s
in LIRA, against 23.49 s in Meilisearch. Median sampled peak RSS was
1,700.6 MiB before and 1,702.5 MiB after, against 1,256 MiB in Meilisearch.
The warm pass over 648 FiQA queries took 2.538 s before and 2.482 s
after, against 5.044 s in Meilisearch. Within each scenario the ordered
top 100 document IDs matched across all runs and engines.

### Verification

On 2026-12-24 the vendored core passed 361 standalone tests including integration tests and a doctest. Its 246 unit tests also passed with both features disabled. All seven active checks on [PR #70](https://github.com/qdequele/LIRA/pull/70) passed.

The HTTP benchmark used IRBench 906d652, title and text, frequency matching, English stop words on FiQA and SciFact, and no stemming. FiQA used batches of 20,000, 20,000 and 17,638 documents. The warm pass repeated each query sequentially after a first pass. RSS was sampled about every 10 ms. These measurements predate the change to the default extraction budget.

### Limits

The machine was busy. The original LIRA took 8.62 to 16.06 s for the
three-batch import, so the elapsed-time differences need confirmation
on an isolated host. The extra comparison can cost time on unordered writes.
This experiment measures both changes together. Updating ZeroDB now requires
rebasing the vendored core and keeping its standalone tests in sync.

## Not measured yet

- LIRA against Meilisearch with vectors, filters or facets, with updates and deletions, and on an index larger than memory. [Section 6](#6-lira-on-zerodb-against-meilisearch-on-lmdb) measures keyword search after one import.
- Why LIRA main uses more memory than Meilisearch in that run.
- A snapshot made on ZeroDB compared with one made on LMDB.
- The update and delete workloads, the `kill -9` loop on LIRA, map-full handling and a 24-hour soak planned in the storage design.
- hannoy and cellulite performance on ZeroDB.
- `--experimental-documents-compression` ([section 7](#7-documents-compressed-with-a-zstd-dictionary-behind---experimental-documents-compression)): memory, a server run, other datasets and larger documents, compression levels other than 3, the conversion of a large index, and retraining the dictionary.
- `--experimental-ordered-document-writes` ([section 8](#8-documents-written-in-id-order-and-appended-behind---experimental-ordered-document-writes)): a server run, other datasets and larger documents, a settings change that reindexes, why the peak footprint is lower without compression.
