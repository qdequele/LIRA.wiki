# Tests and results

Every test and measurement recorded for LIRA, with where its result is. State of 2026-12-10, LIRA `main` at `a1cbb7622`.

The rule of `CHANGES.md` applies here too: a result is on these pages only when it was measured, with its date and its method. What is not measured is listed at the end.

| # | Test | Date | Kind | Result | Status | Page |
|---|---|---|---|---|---|---|
| 1 | LIRA's test suites on ZeroDB | 2026-12-04 | Correctness | Every suite passes; 1 test that reads LMDB data is ignored | Merged, [#7](https://github.com/qdequele/LIRA/pull/7) | [Storage](Tests-Storage) |
| 2 | cellulite 0.4.0 ported to ZeroDB | 2026-12-04 | Correctness | Same answers as on LMDB; 2 soundness fixes | Merged with #7 | [Storage](Tests-Storage) |
| 3 | hannoy 0.3.0 ported to ZeroDB | 2026-12-04 | Correctness | HNSW graphs identical to LMDB's | Merged with #7 | [Storage](Tests-Storage) |
| 4 | Pages read per query, simulated cold latency | 2026-12-05 | Measurement | 73 to 319 fetches per cold query at p50, 5 to 9 of them dependent | Design note | [Storage](Tests-Storage) |
| 5 | `matchingStrategy: frequency` by default | 2026-12-05 | Relevance | nDCG@10 +0.016 to +0.092 on five datasets | Merged, [#9](https://github.com/qdequele/LIRA/pull/9) | [Search](Tests-Search-and-relevance) |
| 6 | Query-time stemming | 2026-12-05 | Relevance, speed | nDCG@10 +0.0002 to +0.0109; p50 up to +37% | Merged, [#6](https://github.com/qdequele/LIRA/pull/6), off by default | [Search](Tests-Search-and-relevance) |
| 7 | Search quick wins | 2026-12-05 | Speed | Keyword query mean 3.23 → 1.93 ms; responses byte-identical | Merged, [#10](https://github.com/qdequele/LIRA/pull/10) | [Search](Tests-Search-and-relevance) |
| 8 | One tokenization for words and proximities | 2026-12-05 | Speed | Import 16.51 → 15.34 s; responses byte-identical | Merged, [#13](https://github.com/qdequele/LIRA/pull/13) | [Indexing](Tests-Indexing) |
| 9 | `byPosition` proximity precision | 2026-12-05 | Speed, size | Import 2.5× faster, index −25%, search 8 to 15× slower; same results | Merged, [#14](https://github.com/qdequele/LIRA/pull/14), opt-in | [Indexing](Tests-Indexing) |
| 10 | Prefix databases after deletions | 2026-12-06 | Correctness, speed | Bug fixed; prefix step 7 to 10× shorter for 10 new documents; no gain shown on a batch | Merged, [#16](https://github.com/qdequele/LIRA/pull/16) | [Indexing](Tests-Indexing) |
| 11 | Rescoring, recall on synthetic vectors | 2026-12-05 | Relevance | recall@10 0.162 → 0.343 | Merged, [#12](https://github.com/qdequele/LIRA/pull/12) | [Vector search](Tests-Vector-search) |
| 12 | Rescoring, relevance in IRBench | 2026-12-05 | Relevance | 93 to 100% of the lost nDCG@10 recovered | Merged, #12 | [Vector search](Tests-Vector-search) |
| 13 | Rescoring, latency and disk in IRBench | 2026-12-05/06 | Speed, size | +0 to 8% p50 over binary quantization; index as large as float | Merged, [#18](https://github.com/qdequele/LIRA/pull/18) | [Vector search](Tests-Vector-search) |
| 14 | Windows jobs | 2026-12-05 | CI | Cannot build; removed | Merged, [#11](https://github.com/qdequele/LIRA/pull/11) | [CI](Tests-CI-and-dependencies) |
| 15 | Pull requests test only the affected crates | 2026-12-06 | CI | 1 to 12 crates of 27, by changed crate | Merged, [#15](https://github.com/qdequele/LIRA/pull/15) | [CI](Tests-CI-and-dependencies) |
| 16 | Dependency and toolchain update | 2026-12-06 | Correctness | 1,782 tests pass; no snapshot changed | Merged, [#17](https://github.com/qdequele/LIRA/pull/17) | [CI](Tests-CI-and-dependencies) |
| 17 | ZeroDB against LMDB | 2026-11-12 | Speed | Meilisearch v1.55.0 indexing 0.98×, search 1.00× | ZeroDB repository | [ZeroDB engine](Tests-ZeroDB-engine) |
| 18 | ZeroDB hardening run | 2026-11-20 | Correctness | 1,185 tests and 6,793 crash cycles pass; 1 fuzz step failed on the runner | ZeroDB repository | [ZeroDB engine](Tests-ZeroDB-engine) |
| 19 | Meilisearch v1.60.0 baseline in IRBench | 2026-11-06/07 | Relevance, speed | The reference for rows 5 and 6 | IRBench | [Search](Tests-Search-and-relevance) |
| 20 | The legacy indexer is removed | 2026-12-06 | Correctness | milli, index-scheduler, dump and the `meilisearch` integration tests pass without it | Merged, [#21](https://github.com/qdequele/LIRA/pull/21) | [Indexing](Tests-Indexing) |
| 21 | Shorter pull request CI | 2026-12-06 | CI | Before: longest job 53 min, x86 test jobs 37 and 38 min; after: not measured | Merged, [#19](https://github.com/qdequele/LIRA/pull/19) | [CI](Tests-CI-and-dependencies) |
| 22 | LIRA on ZeroDB against Meilisearch on LMDB | 2026-12-06 | Speed, memory, size | Storage port alone: rankings identical, everything within noise (max QPS −0.9 to −2.8%, disk +0.2 to +1.6%). LIRA main: max QPS ×1.24 to ×2.59, peak RSS +9 to +139% | Measured; `CHANGES.md` entry open in [#35](https://github.com/qdequele/LIRA/pull/35) | [Storage](Tests-Storage) |
| 23 | Search requests on several threads (`--experimental-search-threads`) | 2026-12-09 | Correctness, speed | Same responses with and without the pool (444 tests at 0 and 4). Below saturation p90 −45 to −60% for 8 facets, a multi-search of 5 queries and a federated search over 3 indexes; hybrid −2 to 3 ms; highest rate served unchanged; +36% embedder calls at 8 threads | Merged, [#49](https://github.com/qdequele/LIRA/pull/49), off by default | [Search](Tests-Search-and-relevance) |
| 24 | Spilled extraction caches sorted and written in parallel (`--experimental-parallel-cache-freeze`) | 2026-12-09 | Speed | TREC-COVID import 26.0 → 16.1 s at 16 threads and 23.4 → 14.2 s at 32, unchanged at 8; hackernews 1M 57.9 → 40.6 s at 16 threads; search answers identical | Merged, [#48](https://github.com/qdequele/LIRA/pull/48) and [#50](https://github.com/qdequele/LIRA/pull/50), off by default | [Indexing](Tests-Indexing) |
| 25 | Word pairs computed on word numbers (`--experimental-word-pair-ids`) | 2026-12-10 | Speed | "Extracting words" median 6.41 → 5.78 s, batch 13.57 → 13.01 s on TREC-COVID; answers to 100 queries identical | Merged, [#53](https://github.com/qdequele/LIRA/pull/53), off by default | [Indexing](Tests-Indexing) |
| 26 | Word and facet docids sent to the database in key order (`--experimental-ordered-index-writes`) | 2026-12-10 | Speed | Import into an empty index 15.2–16.0 → 12.3–13.1 s, waiting for database writes 3.17–3.42 → 0.51–0.54 s; update 9.9–10.9 → 9.2–10.6 s; answers identical | Merged, [#52](https://github.com/qdequele/LIRA/pull/52), off by default | [Indexing](Tests-Indexing) |
| 27 | Index batches on different indexes at the same time (`--experimental-max-concurrent-index-batches`) | 2026-12-09 | Speed | Two imports into two indexes: median 31.0 → 26.0 s with 2 batches at a time and 6 threads; 34.1 → 22.8 s with 12 threads (1 run) | Merged, [#51](https://github.com/qdequele/LIRA/pull/51), defaults to 1 | [Indexing](Tests-Indexing) |

## Where the tests ran

| Machine | Used for |
|---|---|
| MacBook, Apple Silicon, 12 cores, macOS | Rows 1 to 3, 7 to 11, 15, 16, 20, 25 to 27. For rows 8 to 10 and 25 to 27 the machine was not idle |
| AWS c8gd.8xlarge (Graviton4, 32 cores, local NVMe) | Row 24 |
| AWS c7i.4xlarge, IRBench's reference profile | Rows 13 and 19 |
| IRBench `local` profile (macOS, Docker) | Row 12 |
| AWS c8g.xlarge (Graviton4), EBS gp3 | Row 17 |
| GitHub Actions runners | Row 21 |
| AWS c7i.4xlarge, no CPU pinning, IRBench lab mode | Row 22 |
| AWS c7i.4xlarge, engine pinned to 8 vCPUs, open-loop load generator | Row 23 |
| Not recorded | Rows 4, 5 and 6 |

## Datasets

- **TREC-COVID** (171,332 documents, 218 MB of NDJSON): rows 7 to 10.
- **CQADupStack** (89,008 documents): row 9.
- **IRBench scenarios** (product-search, community-qa, web-questions, covid-papers, covid-papers-abstracts) with bge-small-en-v1.5 vectors: rows 12, 13 and 19.
- **IRBench lab datasets** (WANDS, BEIR SciFact, FiQA, NFCorpus, ESCI and the scenario corpora): rows 4, 5 and 6. SciFact, NFCorpus, FiQA and ESCI: row 22.
- **Amazon ESCI products** (300,000 US products, as one index and as three shards): row 23.

## Not measured yet

- LIRA against Meilisearch with vectors, filters or facets, with updates and deletions, and on an index larger than memory. Row 22 measures keyword search after one import.
- Why LIRA main uses more memory than Meilisearch in row 22.
- Throughput under concurrent load for the search quick wins and for `byPosition`.
- The search thread pool with a local embedder, with more than 8 cores, and with a multi-search of more than 5 queries.
- Latency and throughput of `matchingStrategy: frequency`.
- Memory while serving searches with rescoring.
- CI time with the affected-crates selection, and pull request CI time after #19.
- The effect of `opt-level = 3` on the tests of hannoy, arroy and cellulite.
- Build time, binary size and CI time without the legacy indexer.
- The 5% share of the indexing memory given to the grenad sorters, chosen for the legacy indexer.
- The cost of stemming's `disableOnAttributes`.
- Updates, deletions and settings changes with `byPosition`; dumps with `byPosition`.
- A snapshot made on ZeroDB compared with one made on LMDB.
- hannoy and cellulite speed on ZeroDB.
- The four indexing options of rows 24 to 27 turned on together.
- Rows 25 to 27 on a server, and with more than 12 indexing threads.
- Row 24 with one binary and the option off and on: it was measured with two binaries, before and after the change.
- Document updates and deletions with `--experimental-word-pair-ids`.
- More than two indexes, or more than two batches at a time, with `--experimental-max-concurrent-index-batches`.

## Adding a result

Add the entry to `CHANGES.md` in the pull request, with the date and the method, then copy it to the page of its area and add a row to the table above.
