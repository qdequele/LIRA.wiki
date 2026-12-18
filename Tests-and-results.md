# Tests and results

Every test and measurement recorded for LIRA, with where its result is. Rows 1 to 38 reflect the state on 2026-12-14 at `c316e9b26`. Rows 39 to 43 were measured on 2026-12-18 using a local branch based on LIRA `main` commit `cd392a58c`.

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
| 9 | `byPosition` proximity precision | 2026-12-05 | Speed, size | Import 2.5× faster, index −25%, search 8 to 15× slower; same results | Removal tested locally, see row 44 | [Indexing](Tests-Indexing) |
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
| 24 | Spilled extraction caches sorted and written in parallel (`--experimental-parallel-cache-freeze`) | 2026-12-09, 2026-12-11 | Speed | TREC-COVID import 26.0 → 16.1 s at 16 threads and 23.4 → 14.2 s at 32, unchanged at 8; hackernews 1M 57.9 → 40.6 s at 16 threads; search answers identical. One binary, option off and on, 16 threads: 23.6 → 15.3 s and 54.1 → 38.1 s | Merged, [#48](https://github.com/qdequele/LIRA/pull/48) and [#50](https://github.com/qdequele/LIRA/pull/50), off by default | [Indexing](Tests-Indexing) |
| 25 | Word pairs computed on word numbers (`--experimental-word-pair-ids`) | 2026-12-10 | Speed | "Extracting words" median 6.41 → 5.78 s, batch 13.57 → 13.01 s on TREC-COVID; answers to 100 queries identical. 32-core server (2026-12-11): "extracting words" about 10% shorter, batch 23.6 → 23.1 s and hackernews 54.1 → 51.2 s, within the spread of the runs | Merged, [#53](https://github.com/qdequele/LIRA/pull/53), off by default | [Indexing](Tests-Indexing) |
| 26 | Word and facet docids sent to the database in key order (`--experimental-ordered-index-writes`) | 2026-12-10, 2026-12-11 | Speed | Laptop: import into an empty index 15.2–16.0 → 12.3–13.1 s, waiting for database writes 3.17–3.42 → 0.51–0.54 s; update 9.9–10.9 → 9.2–10.6 s; answers identical. 32-core server: TREC-COVID 23.6 → 22.9 s, hackernews 54.1 → 58.4 s (slower): the wait for the writer drops by 75% but "merging word proximity" grows by 37 to 74% | Merged, [#52](https://github.com/qdequele/LIRA/pull/52), off by default | [Indexing](Tests-Indexing) |
| 27 | Index batches on different indexes at the same time (`--experimental-max-concurrent-index-batches`) | 2026-12-09, 2026-12-11 | Speed | Two imports into two indexes: median 31.0 → 26.0 s with 2 batches at a time and 6 threads; 34.1 → 22.8 s with 12 threads (1 run). 32-core server (2026-12-11), four imports into four indexes: 92.7 → 69.2 s with 4 batches at a time; 36.8 s with the three other options too; peak memory 10.3 → 14.2 GB | Merged, [#51](https://github.com/qdequele/LIRA/pull/51), defaults to 1 | [Indexing](Tests-Indexing) |
| 28 | Indexing threads chosen from the search load (`--experimental-adaptive-indexing-threads`) | 2026-12-11 | Speed | 32-core server, 1M hackernews import while TREC-COVID is searched: without searches 38.3 → 35.9 s; 2 search clients 38.1 → 35.5 s, searches -5% (-17% with fixed 32 threads); 8 clients: 15 threads, searches unchanged, import +1.6%. A first rule of one thread per search cost searches 20% | Merged, [#55](https://github.com/qdequele/LIRA/pull/55), off by default | [Indexing](Tests-Indexing) |
| 29 | Ordered index writes sent in batched frames (`--experimental-ordered-index-writes`) | 2026-12-11 | Speed | 32-core server, hackernews 1M, medians of three runs: ordered writes alone 60.5 → 47.5 s; with the parallel cache freeze and word pair ids 45.1 → 30.8 s. TREC-COVID 22.9 → 17.8 s and 14.5 → 9.0 s. The cause, profiled: one BBQueue grant and commit per entry | Merged, [#56](https://github.com/qdequele/LIRA/pull/56), off by default | [Indexing](Tests-Indexing) |
| 30 | Word caches keyed on word numbers (`--experimental-numeric-cache-keys`) | 2026-12-13 | Speed | Laptop, local and indicative (6 threads, load average 5 to 11, TREC-COVID, medians): batch 14.48 → 13.18 s and "extracting words" 6.51 → 5.37 s against the old path; 13.86 → 13.16 s and 5.77 → 5.40 s against `--experimental-word-pair-ids` alone; peak footprint +23 to +86 MB; answers identical in 22 runs; every database identical in a unit test. Server, 2026-12-13, c8gd.8xlarge, 3 rounds, on top of the three options: import −3.3% on hackernews 1M (30.77 → 29.75 s) and −5.6% on TREC-COVID (10.85 → 10.24 s), ranges do not overlap | Merged, [#57](https://github.com/qdequele/LIRA/pull/57), off by default | [Indexing](Tests-Indexing) |
| 31 | Extraction caches split into key ranges before the merge (`--experimental-range-cache-buckets`) | 2026-12-13 | Speed | Laptop, local and indicative (TREC-COVID, ordered writes on, medians of 4 runs): batch 16.8 → 23.6 s, "merging word proximity" 3.78 → 7.98 s; databases and answers identical | Dropped, code removed (last commit `a63f1cdaa`) | [Indexing](Tests-Indexing) |
| 32 | Size of the queue between the merge and the writer (`--experimental-merge-queue-size`) | 2026-12-13 | Speed | Laptop, same method, 4 GiB queue: batch 16.8 → 18.2 s, within noise; the merge never waited for the writer | Dropped, code removed (last commit `a63f1cdaa`) | [Indexing](Tests-Indexing) |
| 33 | ZeroDB's leaf finger for the database writer (`--experimental-writer-leaf-finger`) | 2026-12-13 | Speed | Server, 2026-12-13, c8gd.8xlarge, 3 rounds, on top of the three options: import −9.3% on hackernews 1M (30.77 → 27.92 s) and −15.1% on TREC-COVID (10.85 → 9.21 s); with numeric cache keys too, −11.9% and −20.7%; ranges do not overlap; peak memory unchanged. Laptop: "waiting for database writes" 1.05 → 0.06 s. Same database entries off and on | Merged, [#58](https://github.com/qdequele/LIRA/pull/58) | [Indexing](Tests-Indexing) |
| 34 | Fields filtered only for equality keep only what equality needs (`--experimental-equality-only-number-levels`, `--experimental-equality-only-facet-values`) | 2026-12-13 | Size, speed | Laptop under load, WANDS with 6 equality-only fields: index 643 → 310 MB (−52%) with the facet values option, "extracting facets" 0.67 → 0.32 s; number facet database 1.09 → 0.53 MB with the levels option; filters unchanged, same documents; facet counts identical, number order can differ; facet distribution +0.15 to 0.3 ms over many candidates and 3× faster over 1,261; search-time `distinct` up to +1.3 ms | Merged, [#60](https://github.com/qdequele/LIRA/pull/60), off by default | [Indexing](Tests-Indexing) |
| 35 | Documents compressed with a zstd dictionary (`--experimental-documents-compression`) | 2026-12-13 | Size, speed | Laptop under load (5.7 to 7.3), TREC-COVID, medians of 4 alternated runs: `documents` 363.9 → 129.1 MB (−65%), index file 1,702.9 → 1,457.4 MB (−14.4%); import 15.60 → 15.91 s, 10% update 3.20 → 3.21 s; search median +5% at 20 hits and +11% at 100 hits (2.26 → 2.51 ms); responses and exported documents byte-identical; switching an index on 1.94 s, off 1.36 s; a dump of a compressed index imports with the same documents | Merged, [#61](https://github.com/qdequele/LIRA/pull/61), off by default | [Storage](Tests-Storage) |
| 36 | An index without proximity or words by attribute (`proximityPrecision: none`, `wordAttributeIndex: whenNeeded`) | 2026-12-13 | Size, speed, relevance | Laptop under load (3.6 to 6.6), TREC-COVID, minimal settings with `rankingRules: ["words"]`, medians of 3 alternated runs: indexing 3.58 → 2.81 s (−22%), everything but `documents` 124.2 → 61.9 MB (−50%), index file 481.7 → 430.8 MB (−10.6%); search mean 0.79 → 0.34 ms. Of 200 responses, 84 identical, 60 differ only inside ties, 56 only by split words (`byAttribute` approximates them per attribute); nDCG@10 0.1895 → 0.1910. With the default rules: same size, nDCG@10 0.2021 → 0.1962 without proximity. Settings changes build `word-field-id-docids` in 3.74 s with the same entries, clear it in 0.02 s | Merged, [#62](https://github.com/qdequele/LIRA/pull/62), opt-in | [Indexing](Tests-Indexing) |
| 37 | Word positions only for the rules that read them (`wordPosition.index: whenNeeded`) | 2026-12-14 | Size, speed | Laptop under load (10 to 32), TREC-COVID, `rankingRules: ["words", "typo", "proximity", "sort"]`, medians of 5 alternated runs: index file 1,560.7 → 1,365.5 MB (−12.5%), everything but `documents` 1,202.2 → 1,003.9 MB, `word-position-docids` (114 MB) and `word-prefix-position-docids` (84 MB) gone; indexing 17.40 → 16.11 s, within the noise of the run; 200 of 200 responses identical, nDCG@10 unchanged. Default rules: same databases. Adding the rules back builds them in 5.5 to 8.0 s with the same entries, removing them clears them in 0.03 s. Fixes `word-prefix-position-docids` left empty when `wordPosition.enabled` is set back to `true` | Merged, [#63](https://github.com/qdequele/LIRA/pull/63), opt-in | [Indexing](Tests-Indexing) |
| 38 | Documents written in id order and appended (`--experimental-ordered-document-writes`) | 2026-12-14 | Size, speed | Laptop under load, TREC-COVID, 6 alternated rounds (times from the 3 at load 6 to 8), medians: `documents` 354.4 → 283.2 MB (−20%), the same in every run; with `--experimental-documents-compression` 123.7 → 88.1 MB (−29%); index file 1,694.8 → 1,623.4 MB (−4.2%), 1,451.3 → 1,414.6 MB with compression; import 15.09 → 14.94 s and 10% update 3.02 → 3.02 s, within noise; peak footprint 3,362 → 3,225 MB; exported documents byte-identical in 24 runs; two payloads in one batch give the same 283.2 MB | Open, [#65](https://github.com/qdequele/LIRA/pull/65), off by default | [Storage](Tests-Storage) |
| 39 | Search concurrency and permit handoffs | 2026-12-18 | Correctness, latency | With 24 clients, single-search p95 was 4.72 → 4.73 ms at 48 slots. For 16-query multi-search it was 15.24 → 7.18 ms at 24 clients and 12 slots, but 30.14 → 46.35 ms at 72 clients and 48 slots. A separate 72-client test at 12 slots measured 21.19 ms on the branch | Open [#66](https://github.com/qdequele/LIRA/pull/66) | [Search](Tests-Search-and-relevance) |
| 40 | Reuse unchanged dictionaries during document updates | 2026-12-18 | Correctness, speed | At 400k background rows, existing-word title edits became searchable in 85.4 → 25.4 ms and metadata in 82.3 → 20.8 ms. With five writes/s, search p95 was 0.94 → 1.59 ms at 800 reads/s and 0.80 → 0.76 ms at 3,200 reads/s | Open [#66](https://github.com/qdequele/LIRA/pull/66) | [Indexing](Tests-Indexing) |
| 41 | Search latency during incremental indexing | 2026-12-18 | Latency, correctness | 800 reads/s and five edits/s over 12 s. Search p95 was 0.879 → 1.229 → 0.811 ms on main, the first patch and the revision. First correct hit was 88.7 → 27.6 → 21.8 ms. Four-second p95 still exceeded main by 0.127 ms. | Open [#66](https://github.com/qdequele/LIRA/pull/66) | [Search](Tests-Search-and-relevance#7-search-latency-during-incremental-indexing) |
| 42 | Local multi-search under contention | 2026-12-18 | Latency, throughput | 16 queries per batch, 72 clients and 48 slots. Main → first patch → revision gave p95 of 31.67 → 44.92 → 17.01 ms and 3,506 → 3,599 → 5,566 requests/s. | Open [#66](https://github.com/qdequele/LIRA/pull/66) | [Search](Tests-Search-and-relevance#8-local-multi-search-under-contention) |
| 43 | Assign document IDs only when needed and buffer small prefix updates | 2026-12-18 | Speed, correctness | At 800 reads/s with 1.1 million background documents, main → first patch → revision took 160.3 → 31.3 → 22.6 ms to the first correct search result after a title edit. | Open [#66](https://github.com/qdequele/LIRA/pull/66) | [Indexing](Tests-Indexing#18-assign-document-ids-only-when-needed-and-buffer-small-prefix-updates) |
| 44 | Retire positional proximity | 2026-12-19 | Migration, API | 371 milli unit tests passed, 3 ignored. 11 targeted HTTP tests passed. Old settings remain readable. | Local change, pending merge | [Indexing](Tests-Indexing#19-retire-the-experimental-positional-proximity-mode) |

## Where the tests ran

| Machine | Used for |
|---|---|
| 12-core Apple Silicon Mac, 32 GiB RAM, macOS 27.3 | Rows 39 to 43. Same host for client and server, four indexing threads |
| MacBook, Apple Silicon, 12 cores, macOS | Rows 1 to 3, 7 to 11, 15, 16, 20, 25 to 27, 30 to 32, 34 to 36 and 44. For rows 8 to 10, 25 to 27, 30 to 32 and 34 to 36 the machine was not idle |
| AWS c8gd.8xlarge (Graviton4, 32 cores, local NVMe) | Rows 24 to 29 |
| AWS c7i.4xlarge, IRBench's reference profile | Rows 13 and 19 |
| IRBench `local` profile (macOS, Docker) | Row 12 |
| AWS c8g.xlarge (Graviton4), EBS gp3 | Row 17 |
| GitHub Actions runners | Row 21 |
| AWS c7i.4xlarge, no CPU pinning, IRBench lab mode | Row 22 |
| AWS c7i.4xlarge, engine pinned to 8 vCPUs, open-loop load generator | Row 23 |
| Not recorded | Rows 4, 5 and 6 |

## Datasets

- **Deterministic synthetic documents** for rows 39 to 43. Search used 80,000 titles of 32 words each. Point updates used 400,000 background titles and tags plus control documents. Row 41 also varies index size and uses two signed tenant restrictions.
- **Movies** in rows 40, 41 and 43. The file referenced by `workloads/movies.json` has 31,968 rows and 31,944 distinct IDs. Eight queries come from `workloads/search/movies.json` and `workloads/search/filterable-movies.json`.
- **TREC-COVID** (171,332 documents, 218 MB of NDJSON): rows 7 to 10, 29 to 32 and 35, searched during the imports of row 28.
- **hackernews** (1,000,000 documents, ten files of 100,000): rows 24 to 26, 28 and 29.
- **CQADupStack** (89,008 documents): row 9.
- **IRBench scenarios** (product-search, community-qa, web-questions, covid-papers, covid-papers-abstracts) with bge-small-en-v1.5 vectors: rows 12, 13 and 19.
- **IRBench lab datasets** (WANDS, BEIR SciFact, FiQA, NFCorpus, ESCI and the scenario corpora): rows 4, 5 and 6.
- **WANDS** (42,994 products, 104 MB of NDJSON), with six fields filterable for equality only: row 34. SciFact, NFCorpus, FiQA and ESCI: row 22.
- **Amazon ESCI products** (300,000 US products, as one index and as three shards): row 23.

## Not measured yet

- The equality-only facet options (row 34) on a dataset with many distinct numbers, on updates, deletions and settings changes, and on a server.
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
- Why `--experimental-ordered-index-writes` changes the size of the database directory (row 26). The time of each merge step with the batched frames (row 29).
- Rows 25 to 27 with document updates and deletions on a server, and at 32 indexing threads.
- Document updates and deletions with `--experimental-word-pair-ids`.
- `--experimental-numeric-cache-keys`: the speed of document updates and deletions (row 30).
- `--experimental-adaptive-indexing-threads` with expensive searches (filters, facets, vectors), with concurrent index batches, and its behaviour during a burst under the new margin.
- `--experimental-max-concurrent-index-batches` with indexes of different sizes, with more than four batches at a time, and its search answers on the server runs.
- `--experimental-merge-queue-size` (dropped, row 32) on a server where the writer is the limit.
- `--experimental-writer-leaf-finger` (row 33): document updates on a server, the finger without ordered writes, and its cost on the databases whose puts arrive in no order.
- `--experimental-documents-compression` (row 35): memory, a server run, other datasets and larger documents, compression levels other than 3, the conversion of a large index, and retraining the dictionary.
- `proximityPrecision: none` and `wordAttributeIndex: whenNeeded` (row 36): document updates, deletions and dumps of such an index (tested, not timed), other datasets, a server run, search under load.
- `wordPosition.index: whenNeeded` (row 37): indexing time and search latency on an idle machine or a server, other datasets, document updates and deletions of such an index (tested, not timed).
- Which part of the search time of `none` with the default rules (row 36) comes from skipping the proximity rule and which from not computing split words.

## Adding a result

Add the entry to `CHANGES.md` in the pull request, with the date and the method, then copy it to the page of its area and add a row to the table above.
