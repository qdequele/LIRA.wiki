# Tests: indexing

| Test | Date | Result | Status |
|---|---|---|---|
| One tokenization for words and proximities | 2026-12-05 | Document import 16.51 → 15.34 s on TREC-COVID (−7%) | Merged, [#13](https://github.com/qdequele/LIRA/pull/13) |
| `byPosition` proximity precision | 2026-12-05 | Import 2.5 times faster, index 25% smaller, search 8 to 15 times slower | Removal tested locally on 2026-12-19, pending merge |
| Prefix databases after deletions | 2026-12-06 | A bug fixed; the prefix step is 7 to 10 times shorter for 10 new documents; no gain shown on a whole batch | Merged, [#16](https://github.com/qdequele/LIRA/pull/16) |
| The legacy indexer is removed | 2026-12-06 | Every suite run passes without it; about 9,100 lines removed. No speed or size measured | Merged, [#21](https://github.com/qdequele/LIRA/pull/21) |
| Spilled extraction caches sorted and written in parallel | 2026-12-09, 2026-12-11 | TREC-COVID import on a 32-core server: 26.0 → 16.1 s at 16 threads, 23.4 → 14.2 s at 32; no change at 8 threads. One binary, option off and on: 23.6 → 15.3 s, hackernews 54.1 → 38.1 s | Merged, [#48](https://github.com/qdequele/LIRA/pull/48) and [#50](https://github.com/qdequele/LIRA/pull/50), off by default |
| Word pairs computed on word numbers | 2026-12-10, 2026-12-11 | "Extracting words" 10 to 13% shorter, batch 4 to 8% shorter on TREC-COVID (laptop, 6 threads). On a 32-core server "extracting words" is about 10% shorter and the batch does not get measurably shorter | Merged, [#53](https://github.com/qdequele/LIRA/pull/53), off by default |
| Word and facet docids sent to the database in key order | 2026-12-10, 2026-12-11 | Import into an empty index 15.2–16.0 → 12.3–13.1 s; waiting for database writes 3.17–3.42 → 0.51–0.54 s; an update gains little (laptop). On a 32-core server: no gain on TREC-COVID (23.6 → 22.9 s) and slower on hackernews (54.1 → 58.4 s), because the merges take longer. With batched frames (2026-12-11): hackernews 60.5 → 47.5 s with the option alone, 45.1 → 30.8 s with the three options (medians) | Merged, [#52](https://github.com/qdequele/LIRA/pull/52), off by default; batched frames merged, [#56](https://github.com/qdequele/LIRA/pull/56) |
| Index batches on different indexes at the same time | 2026-12-09 | Two TREC-COVID imports into two indexes: median 31.0 → 26.0 s with 2 batches at a time (laptop, 6 threads). On a 32-core server, four imports into four indexes: 92.7 → 69.2 s with 4 batches at a time, 36.8 s with the three other options too | Merged, [#51](https://github.com/qdequele/LIRA/pull/51), off by default |
| Indexing threads chosen from the search load | 2026-12-11 | On a 32-core server, hackernews 1M import: 38.3 → 35.9 s without searches; 38.1 → 35.5 s with 2 search clients (searches -5%); with 8 clients 15 threads, searches unchanged, import 38.5 → 39.1 s | Merged, [#55](https://github.com/qdequele/LIRA/pull/55), off by default |
| Word caches keyed on word numbers | 2026-12-13 | Laptop, local and indicative (6 threads, TREC-COVID): "extracting words" 14 to 18% shorter and the batch 8 to 9% shorter than the old path; 6% and 5% shorter than `--experimental-word-pair-ids` alone; peak footprint +23 to +86 MB. Not measured on a server yet | Merged, [#57](https://github.com/qdequele/LIRA/pull/57), off by default |
| Fields filtered only for equality keep only what equality needs | 2026-12-13 | WANDS, 6 equality-only fields, laptop under load: index 643 → 310 MB (−52%) with `--experimental-equality-only-facet-values`, "extracting facets" 0.67 → 0.32 s; number facet database 1.09 → 0.53 MB with `--experimental-equality-only-number-levels`; filters unchanged and identical; facet distribution +0.15 to 0.3 ms over many candidates, 3× faster over few; search-time `distinct` up to +1.3 ms | Merged, [#60](https://github.com/qdequele/LIRA/pull/60), off by default |
| An index without proximity or words by attribute (`proximityPrecision: none`, `wordAttributeIndex: whenNeeded`) | 2026-12-13 | TREC-COVID, laptop under load, minimal settings ranked by the words: indexing 3.58 → 2.81 s (−22%), everything but the documents 124.2 → 61.9 MB (−50%), index file 481.7 → 430.8 MB; search mean 0.79 → 0.34 ms; same results except split words, nDCG@10 0.1895 → 0.1910 | Merged, [#62](https://github.com/qdequele/LIRA/pull/62), opt-in |
| Word positions only for the rules that read them (`wordPosition.index: whenNeeded`) | 2026-12-14 | TREC-COVID, laptop under load, ranking rules without `attribute`, `wordPosition` and `exactness`: index file 1,560.7 → 1,365.5 MB (−12.5%), the two position databases (198 MB) gone; same results (200 of 200 responses); indexing time within the noise. Adding a rule back builds them in 5.5 to 8.0 s | Merged, [#63](https://github.com/qdequele/LIRA/pull/63), opt-in |
| Reuse unchanged dictionaries during document updates | 2026-12-18 | At 400k background rows, existing-word title edits became searchable in 85.4 → 25.4 ms and metadata in 82.3 → 20.8 ms. With five writes/s, search p95 was 0.94 → 1.59 ms at 800 reads/s and 0.80 → 0.76 ms at 3,200 reads/s | Merged, [#66](https://github.com/qdequele/LIRA/pull/66) |
| Assign document IDs only when needed and buffer small prefix updates | 2026-12-18 | At 800 reads/s with 1.1 million background documents, main → first patch → revision took 160.3 → 31.3 → 22.6 ms to the first correct search result after a title edit. | Merged, [#66](https://github.com/qdequele/LIRA/pull/66) |
| Twenty indexes under sustained writes | 2026-12-10 | At 5,000 documents/s, the median wait for a marker by ID was 14.1, 2.1 and 1.1 s at batch limits of 1, 4 and 20. At 20,000 documents/s, 4 beat 20. | Earlier [measurement](https://github.com/qdequele/LIRA/commit/21367fd91), code merged in [#51](https://github.com/qdequele/LIRA/pull/51) |
| FiQA import memory | 2026-12-23 | LIRA default → six options and 4 GiB budget, 7.37 → 4.97 s and 2,637 → 1,509 MiB. | Main, experimental options |
| Split the extraction budget on AWS | 2026-12-24 | Peak import RSS fell by 33–42% on FiQA, SciFact and NFCorpus, and 4% on ESCI. | Main, opt-in |
| Import optimizations on a changing product catalog | 2026-12-19 | All 13 WANDS runs agreed on fetched documents and search results after each stage. Median import was 4.05 → 3.20 s with four options. Ranges overlapped. | Existing options, local check |
| Document metadata and task completion | 2026-12-19 | Dates stayed user supplied. The task stream returned an extra UID. | Observed on a local build |
| Automatic batching and concurrent index batches | 2026-12-19 | All 2,700 additions appeared in search. One index took 1,476 ms for 100 separate requests and 30 ms for one bulk request. | Existing behavior, local check |

## 1. One tokenization for the word and proximity databases

Merged on 2026-12-05 in [#13](https://github.com/qdequele/LIRA/pull/13). The entry of `CHANGES.md`:

> **One tokenization for the word and proximity databases** (`CHANGES.md`, section 3)

**What**

- The indexer tokenized every document twice: once to fill the word databases, once to fill the word pair proximities. A new extractor, `WordsAndProximityExtractor`, tokenizes each document once and fills both sets of caches.
- It runs when the proximity precision is `byWord`, the default. With `byAttribute` the word extraction runs alone, as before.
- The word pair proximities keep their own allocator on each thread, so their entries do not sit between the entries of the word caches.
- The step "extracting word proximity" no longer appears in the progress of a document task: its work is in "extracting words". "merging word proximity" is unchanged.
- The settings path, which rebuilds the proximities alone, is unchanged.

**Why**

Tokenization is the same work for both databases, and the proximity extraction is the longest step of a document import.

**Result**

Measured on 2026-12-05, on a 12-core Apple Silicon laptop that ran other work at the same time (load average 6 to 8). Method: TREC-COVID from IRBench (171,332 documents, 218 MB of NDJSON) sent in one request to an empty index with default settings; three rounds, the two builds alternated; times are from the progress trace of the batch.

| | Before | After | Change |
|---|---|---|---|
| Batch, wall time (mean of 3) | 16.51 s | 15.34 s | -7% |
| Word and proximity extraction | 8.42 s | 7.13 s | -15% |
| CPU time of the process | 73.5 s | 66.2 s | -10% |
| Resident memory after the batch | 1,161 MB | 1,220 MB | +5% |

- The 200 search responses of 100 TREC-COVID queries (ranking score details on 200 hits, and highlight with crop) are byte-identical on an index built by each build.
- milli: 274 unit tests and 92 `tests/` pass. Clippy passes on both editions.
- A first version put both caches in one allocator. It saved the same CPU time but no wall time: the merge of the word caches went from 1.35 s to 2.10 s. The separate allocator brought it back to 1.38 s.
- Three other ideas were measured on the unchanged build and dropped. `--max-indexing-threads 12` instead of the default 6: 20.8 s against 17.0 s. `--max-indexing-memory 200Gb`: 18.9 s, no gain. Skipping the read of the current value when the database is empty was not built: the read is on an empty tree.

**Limits**

- The gain is small. Tokenization is a minor part of the proximity extraction; building and hashing the word pairs is the rest, and it is unchanged.
- During the extraction a thread now holds the two sets of caches at once, each with the memory limit it had before. The peak memory of the extraction step can be up to twice what one extraction used.
- One dataset, one machine, three rounds, and the machine was not idle.
- No fast path for Latin script: tokenization is in charabia, an external crate, and is not changed here.
- Document updates and deletions are covered by milli's tests but their speed is not measured.

## 2. `byPosition` proximity precision

**Historical experiment.** The [removal and migration](#19-retire-the-experimental-positional-proximity-mode) passed local tests on 2026-12-19. The original measurements follow.

Merged on 2026-12-05 in [#14](https://github.com/qdequele/LIRA/pull/14). The entry of `CHANGES.md`:

> **`byPosition` proximity precision: word proximity without the pair database** (`CHANGES.md`, section 4)

**What**

- `proximityPrecision` accepts a third value, `byPosition`. It is opt-in: the default stays `byWord`.
- With `byPosition` the index does not build the word pair proximity database. It stores, for each document, the words of the document with their positions, in a new database `docid-word-positions` (`crates/milli/src/docid_word_positions.rs`).
- The search computes from these positions the proximities that the pair database would hold, for the documents it ranks (`crates/milli/src/search/new/positional_proximity.rs`). The proximity ranking rule, phrase search and split words use them.
- The results are the results of `byWord`: same documents, same order, same scores.
- The words extraction writes the positions, so documents are still tokenized once. Document updates rewrite the positions of the document; deletions remove them.
- A settings change to or from `byPosition` builds or clears the two databases. A change of the searchable fields or of the tokenizer settings rebuilds the positions.

**Why**

The word pair proximity database is the largest cost of indexing: on TREC-COVID it is about two thirds of the time of a document import and half of the disk. `byAttribute` removes it but makes phrase search approximate. `byPosition` removes it and keeps exact phrases and word-level proximity, and pays for it at search time.

**Result**

Measured on 2026-12-05, on a 12-core Apple Silicon laptop that ran other work at the same time (load average 7 to 8). Method: IRBench datasets sent in one request to an empty index, `proximityPrecision` set before the documents, other settings default; times from the progress trace of the batch. Search latency is one sequential pass over the queries, with only `id` retrieved.

TREC-COVID (171,332 documents, 218 MB of NDJSON), indexing is the mean of three alternated rounds:

| | `byWord` | `byPosition` | Change |
|---|---|---|---|
| Batch, wall time | 16.19 s | 6.51 s | 2.5 times faster |
| CPU time of the process | 72.5 s | 27.8 s | -62% |
| Resident memory after the batch | 1.14 GB | 0.53 GB | -54% |
| Index size | 1.56 GB | 1.16 GB | -25% |
| Search, mean (100 queries) | 3.2 ms | 41.4 ms | 13 times slower |
| Search, p95 | 7.6 ms | 110.7 ms | 15 times slower |
| Search, mean, keyword queries (50) | 1.9 ms | 15.0 ms | 8 times slower |
| Search, mean, question queries (50) | 4.5 ms | 67.8 ms | 15 times slower |

CQADupStack (89,008 documents), one round:

| | `byWord` | `byPosition` | Change |
|---|---|---|---|
| Batch, wall time | 7.03 s | 2.79 s | 2.5 times faster |
| Data directory | 606 MB | 443 MB | -27% |
| Search, mean (400 queries) | 2.6 ms | 22.4 ms | 9 times slower |
| Search, p95 | 6.0 ms | 66.7 ms | 11 times slower |

- Same results: 700 responses on TREC-COVID and 1,400 on CQADupStack are byte-identical between an index built with each precision. For each query the responses cover ranking score details on 200 hits, `matchingStrategy: all`, a query without prefix search, two phrase queries, a query with two words joined, and `attributesToSearchOn`.
- Tests: milli compares the two precisions on the indexes of the proximity tests through setting switches, additions, updates, deletions and changes of the searchable fields. An integration test compares them through the HTTP API. milli: 279 unit tests and 92 `tests/` pass. meilisearch `tests/integration.rs`: 1,017 pass. Clippy passes on both editions.
- A first format, with words stored as differences and read in order, gave a mean search of 106 ms on TREC-COVID. The offsets for a binary search and one read of a document per search gave 41 ms.

**Limits**

- **Search is 8 to 15 times slower on these datasets.** To know how close two words are in a document, the search must read the document's positions, so the cost grows with the number of documents that contain both words. The pair database is the same answer computed at indexing time. Queries with frequent words ("what is the origin of") are the slowest. Stop words reduce this; it is not measured.
- A phrase of frequent words reads all the documents that contain all its words.
- The indexing gain is on document imports. The speed of updates, deletions and settings changes is not measured.
- The positions take 2 bytes per word more than they need, for the binary search. No compression.
- Dump export and import with `byPosition` are not tested.
- Two datasets, one machine, and the machine was not idle. Search latency is a single pass, not a load test.
- Ideas that are not built: keep computed pairs across searches until the next commit; store the pair database only for pairs of frequent words and use the positions for the rest.

## 3. Prefix databases: correct after deletions, updated from the changed words

Merged on 2026-12-06 in [#16](https://github.com/qdequele/LIRA/pull/16). The entry of `CHANGES.md`:

> **Prefix databases: correct after deletions, updated from the changed words on additions** (`CHANGES.md`, section 7)

**What**

- **Bug fix.** When a batch removed the last document of a word, the indexer deleted the entries of every stored prefix of that word, and of every stored prefix that starts with it, and did not compute them again. A prefix search then missed the documents of the other words with that prefix until a later batch wrote one of these words. Now the prefixes of a deleted word are computed again from the word database, and an entry is deleted only when its prefix leaves the list of stored prefixes, by its exact key (`crates/milli/src/update/new/words_prefix_docids.rs`).
- **All four databases are tracked.** Only the words written to `word_docids` selected the prefixes to update. A batch that changed a word only in the exact word, word field or word position databases left their prefix databases stale. The merge of each of these databases now records its own written and deleted words (`OtherDatabasesChangedWords` in `crates/milli/src/update/new/indexer/word_delta.rs`).
- **Additions update a prefix without reading all its words.** Before, each prefix touched by a batch was computed again as the union of all its words. Now, for each written word, the indexer compares the entry before the batch (read from the last commit) with the entry after it. When the new entry contains the old one, it adds the difference to the prefixes of the word. When documents left the entry, or a key was deleted, the prefixes of the word are computed again in full.
- The full computation is still used for prefixes that enter the list of stored prefixes, for settings changes, and when the batch writes more than half of the words of the index.
- No change to the database format.

**Why**

After the first import, the prefix databases were the largest part of the post-processing of a small batch: a batch of 10 documents touches common prefixes ("a", "co", "the"), and each one was computed again from thousands of words. The bug was found while reading this code: on TREC-COVID, after the deletion of one document that held a unique word starting with "z", the prefix search `z` returned 1,629 documents instead of 14,481.

**Result**

Measured on 2026-12-06, on a 12-core Apple Silicon laptop that ran other work at the same time. Method: TREC-COVID (IRBench), default settings; all but the last 2,000 documents sent in one request (169,332 documents), then four batches: 1,000 new documents, 10 new documents, 1,000 existing documents replaced by other text, 1,000 documents deleted. Times from the progress trace of each batch. "Prefix databases" is the sum of the word prefix, word prefix field id and word prefix position steps. Two alternated rounds, both shown (round 1 / round 2).

| Batch | Prefix databases, before | Prefix databases, after | Batch duration, before | Batch duration, after |
|---|---|---|---|---|
| Add 10 documents | 0.47 s / 0.70 s | 0.05 s / 0.07 s | 0.95 s / 1.48 s | 0.53 s / 2.28 s |
| Add 1,000 documents | 0.30 s / 0.65 s | 0.17 s / 0.25 s | 2.04 s / 2.76 s | 2.44 s / 3.00 s |
| Replace 1,000 documents | 0.64 s / 0.78 s | 0.70 s / 0.89 s | 3.27 s / 3.72 s | 3.71 s / 4.11 s |
| Delete 1,000 documents | 0.65 s / 0.92 s | 0.86 s / 0.88 s | 2.55 s / 3.06 s | 3.12 s / 3.31 s |

- The prefix step is 7 to 10 times shorter for a batch of 10 new documents and about 2 times shorter for 1,000 new documents.
- Replacements and deletions are not faster: documents leave the entries of their words, so their prefixes are computed in full. Part of the time of "before" on these batches is the bug: it deleted entries without computing them.
- **The batch durations do not show a gain.** They vary more between rounds than the prefix step weighs: the commit of the 10-document batch took 0.11 s in one round and 1.55 s in the other. The gain on a whole batch is not established by this measure.
- Tests: `assert_prefix_databases_are_consistent` compares each prefix database with the union computed from its word database, for every stored prefix. Seven tests use it: deletion of a word, additions, a word that moves between documents, replacements and deletions, prefixes that stop being stored, exact attributes, and 40 random batches of additions, replacements and deletions. The first one fails on the code before this change.

**Limits**

- One dataset, two rounds, and the machine was not idle.
- Replacements and deletions keep the full computation. A subtraction is not possible from the prefix entry alone: a document removed from one word can still hold another word with the same prefix.
- The threshold for the full computation (more than half of the words written) is not tuned.
- The words FST is still built again at each batch (0.1 to 0.6 s here), and is now the largest step of the post-processing of a small batch. The commit is not changed.
- Settings changes compute the prefixes in full, as before.
- An index that already has wrong prefix entries from the bug is not repaired by this change. The entries of a prefix become correct when a later batch computes that prefix in full; a full reimport repairs all of them.
- The facet search databases are not changed.

## 4. The legacy indexer is removed

Merged on 2026-12-06 in [#21](https://github.com/qdequele/LIRA/pull/21). The entry of `CHANGES.md`:

> **The legacy indexer is removed** (`CHANGES.md`, section 8)

**What**

- `crates/milli/src/update/index_documents/` is deleted: the extractors, the transform, the typed chunks and the document enrichment of the indexer that preceded `update/new/`.
- Settings changes always go through `update/new/`. `Settings::legacy_execute`, the `--experimental-no-edition-2024-for-settings` option, its `MEILI_EXPERIMENTAL_NO_EDITION_2024_FOR_SETTINGS` variable and its analytics field are removed.
- Code that only the legacy indexer called is removed with it: `WordPrefixDocids`, `WordPrefixIntegerDocids`, `FacetsUpdate`, `FacetsUpdateIncremental`, `UpdateIndexingStep`, the `UsingStableIndexer` progress step, some del/add and merge helpers, and milli's dependencies on `flatten-serde-json` and `json-depth-checker`.
- The error code `unsupported_setting_for_legacy_indexer` is removed, and so is the refusal of `byPosition` with the legacy indexer.
- What the rest of milli shared with it moved: the grenad helpers and merge functions to `update/helpers/`, the document types (`IndexDocumentsMethod`, `MissingDocumentPolicy`, `DocumentAdditionResult`, `DocumentId`) to `update/document_types.rs`, and its tests, which already ran on `update/new/`, to `update/test_documents.rs`.
- `milli::update::request_threads` is now the pool of `update/new/`. The export task and the indexer shared two pools of the same size; they share one.
- The CI job `test-legacy-indexer` is removed.

66 files, +345 / −9,106 lines before this entry.

**Why**

- Only settings changes could still reach the legacy indexer, and only with an opt-in option that existed as a fallback. LIRA keeps no fallback: each storage or indexing experiment had to be written twice, or refused on that path as `byPosition` and `wordPosition` were.
- The pull request test suite ran the `meilisearch` tests one more time for it.

**Result**

Correctness only, on a debug build on macOS (2026-12-06):

| Check | Result |
|---|---|
| milli, unit tests | 300 pass, 3 ignored |
| milli, `tests/` | 92 pass |
| index-scheduler | 80 pass |
| dump | 24 pass |
| meilisearch, `tests/integration.rs` | 1,038 pass, 10 ignored |
| `cargo clippy --all-targets`, with and without `enterprise` | pass |
| `cargo build --no-default-features --all` | pass |

With the `enterprise` feature, the milli and index-scheduler tests passed before `main` was merged in (293 milli unit tests at that point); they and the `meilisearch` tests were not run with it afterwards. **Build time, binary size and CI time are not measured yet.**

**Limits**

- An instance started with `--experimental-no-edition-2024-for-settings`, or with the variable set, no longer starts: the option is unknown.
- `update/facet/incremental.rs` stays, compiled for tests only: the facet search tests build their databases with it.
- The crates `flatten-serde-json` and `json-depth-checker` stay in the workspace; no crate depends on them.
- The grenad sorters of `update/new/` still get 5% of the indexing memory, a share chosen when the legacy indexer needed the rest. It is not measured again.

## 5. Spilled extraction caches sorted and written in parallel

The parallel freeze was merged on 2026-12-10 in [#48](https://github.com/qdequele/LIRA/pull/48), and its launch option `--experimental-parallel-cache-freeze` (off by default) in [#50](https://github.com/qdequele/LIRA/pull/50). The entry of `CHANGES.md`:

> **Spilled extraction caches are sorted and written in parallel (experimental)** (`CHANGES.md`, section 13)

**What**

- After an extraction, each indexing thread holds one cache per database, split into buckets. A cache that went over its memory limit also holds one grenad sorter per bucket, with the entries it spilled.
- Before the merge, `transpose_and_freeze_caches` freezes every cache. For a cache that spilled, this sorts the entries each sorter still holds in memory and writes them to a temporary file.
- This runs one cache after the other, on one thread. A new launch option, `--experimental-parallel-cache-freeze` (environment variable `MEILI_EXPERIMENTAL_PARALLEL_CACHE_FREEZE`, configuration key `experimental_parallel_cache_freeze`), off by default, finishes the sorters of all the caches on the indexing thread pool at once. The in-memory maps are still frozen in a loop, which is cheap.
- With the option off, the sorters are finished in the same order as in Meilisearch v1.60.0, on the calling thread.
- The change is in `crates/milli/src/update/new/extract/cache.rs`. The option reaches it through `GrenadParameters` and the merge functions of `crates/milli/src/update/new/merger.rs`.

**Why**

A profile of a document import on a 32-core server showed one thread working alone at the start of each merge, while the other indexing threads and the database writer waited: 8 s of a 24 s batch on TREC-COVID with 16 indexing threads, in `Sorter::write_chunk` under `transpose_and_freeze_caches`. The step grew with the number of threads: "merging word proximity" took 2.9 s with 12 threads and 11.2 s with 16.

**Result**

Measured on 2026-12-09 on an AWS `c8gd.8xlarge` (Graviton4, 32 vCPU, 64 GiB, local NVMe, Ubuntu 24.04) that ran nothing else. Release builds of commit `b67f7aa` with and without the change, alternated: two binaries, measured before the launch option existed. "After" is what the option turns on. The comparison with one binary and the option off and on is below. Times go from the first request to the end of the last task, on an empty database.

TREC-COVID from IRBench (171,331 documents, 218 MB), one request, default settings:

| Indexing threads | Before | After | Change | Runs each |
|---|---|---|---|---|
| 8 | 21.9 s | 22.0 s | 0% | 1 |
| 12 | 19.5 s | 18.3 s | -6% | 1 |
| 16 (default on this machine) | 26.0 s | 16.1 s | -38% | 3 |
| 32 | 23.4 s | 14.2 s | -39% | 3 |

Hackernews (1,000,000 documents in ten files of 100,000, 460 MB), every field searchable, `by` filterable, `score` and `time` sortable:

| | Before | After | Change | Runs each |
|---|---|---|---|---|
| Ten requests enqueued together, 16 threads | 57.9 s | 40.6 s | -30% | 2 |
| Ten requests enqueued together, 32 threads | 54.9 s | 36.6 s | -33% | 2 |
| One request at a time, 16 threads | 108.8 s | 106.0 s | -3% | 1 |

- On TREC-COVID with 16 threads, "merging word proximity" goes from 12.0 s to 3.0 s and "merging word caches" from 1.8 s to 0.7 s. The other steps do not move.
- Peak resident memory is unchanged: 7.4 GB before and 7.3 GB after on TREC-COVID with 16 threads, 12.0 GB and 11.9 GB on hackernews with 32.
- The answers to the 100 TREC-COVID queries (50 hits, ranking score details) are identical on an index built by each build, in the three runs with 16 threads.
- A unit test fills the caches of four threads, makes every entry spill, and checks that the merge gives the same entries with the serial freeze, with the parallel one, and with no spill.
- milli's tests pass. Clippy passes on both editions.

Measured again on 2026-12-11 on the same instance type (AWS `c8gd.8xlarge`, nothing else running), with one release binary of `main` at `a1cbb76` and the option off and on. Three rounds, with the configurations alternated in each round; default indexing threads (16); empty database; same datasets and settings as above; times from the first request to the end of the last task. Entries 14, 15 and 16 were measured in the same rounds. Each cell gives the three runs and their median.

| | No option | Parallel cache freeze | Change |
|---|---|---|---|
| TREC-COVID, one request | 23.3, 23.6, 24.8 s (23.6 s) | 15.1, 15.3, 16.2 s (15.3 s) | -35% |
| Hackernews, ten requests enqueued together | 51.6, 54.1, 54.8 s (54.1 s) | 37.9, 38.1, 38.4 s (38.1 s) | -30% |

- Median step times: "merging word proximity" goes from 10.3 s to 3.4 s on TREC-COVID and from 17.0 s to 6.1 s on hackernews, "merging word caches" from 1.8 s to 0.8 s and from 9.6 s to 4.4 s. The other steps do not move.
- Peak resident memory is unchanged: 7.4 GB and 7.3 GB on TREC-COVID, 9.4 GB on hackernews.
- No task failed. The answers to the 100 TREC-COVID queries (50 hits, ranking score details) are identical with the option off and on, in the three rounds.
- With the options of entries 14 and 15 also on: 13.7, 14.1, 14.5 s (median 14.1 s, -40%) on TREC-COVID and 43.0, 45.3, 46.6 s (median 45.3 s, -16%) on hackernews. On hackernews this is slower than the cache freeze alone; entry 15 explains why.

**Limits**

- No gain when no cache spills: small batches, or few threads on this dataset. The memory of the extraction is shared between the threads, so more threads spill sooner.
- After the change, the database writer is the longest serial step: 6 s of the 16 s TREC-COVID batch and 11 s of the 36 s hackernews batch run on its single thread, with the indexing threads idle.
- The option is off by default: an instance must opt in.
- One machine, Arm only. Runs repeat within 1.7 s before and 0.3 s after on TREC-COVID.
- Document updates and deletions were not measured.

## 6. Word pairs computed on word numbers

Merged on 2026-12-10 in [#53](https://github.com/qdequele/LIRA/pull/53), behind `--experimental-word-pair-ids`, off by default. The entry of `CHANGES.md`:

> **Word pairs computed on word numbers, behind `--experimental-word-pair-ids`** (`CHANGES.md`, section 14)

**What**

- A document import extracts the words and the word pairs of each document in one pass (`WordsAndProximityExtractor`). For the pairs, the old path copies every token into an `Rc<str>`, keeps a window of the last positions, and collects `(Rc<str>, Rc<str>)` pairs with their proximity. It then sorts and deduplicates the pairs by comparing strings.
- With `--experimental-word-pair-ids` (or `MEILI_EXPERIMENTAL_WORD_PAIR_IDS`), each distinct word of a document gets a `u32` number the first time it appears. The word is stored once, in the document's bump allocator. The window, the sort and the deduplication then work on pairs of numbers, and the database keys are built from the stored words.
- The settings path and the old path are unchanged. The option goes through `IndexerOpts`, `StaticIndexerConfig` and `GrenadParameters`, like `--experimental-parallel-cache-freeze`.
- Files: `extract/searchable/extract_word_pair_proximity_docids.rs` and `extract/searchable/extract_words_and_proximity.rs`, plus the option plumbing. The database format does not change.

**Why**

A profile of a TREC-COVID import on `main` (macOS `sample` at 5 ms, 6 indexing threads) put 17.5% of the extraction CPU in the word-pair code. Most of it was sorting the pairs by string (835 samples), the position window (318), building keys (204) and allocating the `Rc<str>` (183).

**Result**

Measured on 2026-12-10 on a MacBook (12 cores, 32 GiB) that was also running other sessions, with a load average of 2.8 to 6.4. One release binary, option off and on, alternated, 5 runs each. TREC-COVID from IRBench (171,331 documents), one request, empty index, default settings, 6 indexing threads. Peak memory is the footprint that `/usr/bin/time -l` reports.

| Indexing memory | Option | Batch | Extracting words | Peak footprint |
|---|---|---|---|---|
| Default (1.07 GiB for the extractors) | off | 13.05–14.07 s (median 13.57) | 6.02–6.76 s (median 6.41) | 3,187–3,214 MB |
| Default | on | 12.60–13.27 s (median 13.01) | 5.54–5.87 s (median 5.78) | 3,185–3,208 MB |
| `--max-indexing-memory 2GiB` (caches spill) | off | 13.36–14.08 s (median 13.93) | 6.22–6.64 s (median 6.48) | 2,366–2,387 MB |
| `--max-indexing-memory 2GiB` | on | 12.49–13.01 s (median 12.83) | 5.48–5.78 s (median 5.64) | 2,360–2,382 MB |

- "Extracting words" is 10% to 13% shorter, and the batch 4% to 8% shorter. The ranges do not overlap.
- The other steps ("merging word caches", "merging word proximity", "waiting for database writes") and the peak memory do not move.
- All 171,331 documents are indexed. The answers to the 100 TREC-COVID queries (50 hits, ranking score details) are identical with the option off and on, at both memory settings.
- A unit test indexes, updates and deletes documents with the option off and on, and compares the six word databases entry by entry.

Measured on 2026-12-11 on an AWS `c8gd.8xlarge` (32 vCPU, 16 indexing threads), one binary of `main` at `a1cbb76`, option off and on, three alternated rounds; method in entry 13. Each cell gives the three runs and their median.

| | Option off | Option on | Change of the median |
|---|---|---|---|
| TREC-COVID, batch | 23.3, 23.6, 24.8 s (23.6 s) | 22.9, 23.1, 24.4 s (23.1 s) | -2% |
| TREC-COVID, "extracting words" | 3.68, 3.78, 4.14 s | 3.30, 3.35, 3.53 s | -11% |
| Hackernews, ten requests, batches | 51.6, 54.1, 54.8 s (54.1 s) | 50.6, 51.2, 55.5 s (51.2 s) | -5% |
| Hackernews, "extracting words" | 8.31, 8.37, 8.74 s | 7.52, 7.64, 8.62 s | -9% |

- "Extracting words" is shorter, with ranges that do not overlap on TREC-COVID and that overlap on hackernews. The batch times overlap on both datasets: with 16 threads the extraction is 3.8 s of a 23.6 s batch, so the gain does not show on the whole batch.
- Peak resident memory does not move (7.4 GB, 9.4 GB). No task failed, and the answers to the 100 TREC-COVID queries are identical with the option off and on.

**Limits**

- The laptop measurement is one machine, Arm, 6 threads, with other work running on it. On the 32-vCPU server the batch does not get measurably shorter.
- Only document imports with proximity precision `byWord` use this path. Settings changes keep the old path.
- Document updates and deletions were tested for equality only; their speed was not measured.

## 7. Word and facet docids reach the database in key order

Merged on 2026-12-10 in [#52](https://github.com/qdequele/LIRA/pull/52), behind `--experimental-ordered-index-writes`, off by default. The batched frames that fix its slow merge were merged on 2026-12-13 in [#56](https://github.com/qdequele/LIRA/pull/56). The entry of `CHANGES.md`:

> **Word and facet docids reach the database in key order** (`CHANGES.md`, section 15)

**What**

- Behind an experimental launch option, off by default: `--experimental-ordered-index-writes` (environment variable `MEILI_EXPERIMENTAL_ORDERED_INDEX_WRITES`, configuration key `experimental_ordered_index_writes`). With the option off, the merge and the writer behave as in Meilisearch v1.60.0. The option is carried like the parallel cache freeze of entry 13 (`StaticIndexerConfig`, then `GrenadParameters`, then a parameter of the merge functions), and the two options work independently.
- With the option on, the merge of the word and facet caches sends each database its keys in ascending order. Before, each bucket of a merge was sent as the spilled entries first, then the leftovers of every in-memory map, each sorted on its own, and the buckets were interleaved as their threads went. The database writer saw many short sorted runs mixed together.
- Each bucket now comes out of `merge_caches_sorted` as one sorted stream. The spilled entries and the keys of the in-memory maps share one heap. The keys of the maps are sorted range by range, about 131,072 keys at a time, so that the sorted vectors stay small.
- The buckets are still merged in parallel, one thread each. They write their entries into bounded queues of 256 KiB chunks, and the calling thread interleaves the queues by key before it sends the entries to the writer. The buckets hold disjoint keys, so the result is one ascending stream per database.
- Until section 13, the word and facet databases turned on ZeroDB's sequential writes (`Env::set_sequential_writes`, ZeroDB ADR-0015) right before the merge wrote them, so that a put whose key sorts after the last key of the tree skipped the descent from the root. Since section 13 this option only orders the keys; ZeroDB's finger is the separate option `--experimental-writer-leaf-finger`, so that each can be measured alone.
- A merged entry whose key is longer than 65,535 bytes, or whose value is longer than 4 GiB, is refused with an internal error, because the chunk header stores the lengths on two and four bytes.
- The thread that interleaves the queues sends the entries to the writer in batched frames ([#56](https://github.com/qdequele/LIRA/pull/56)). A new frame kind, `EntryHeader::DbOperations`, holds many operations, each with its database, its key, and its value or a deletion. `DbOperationsBatch` fills a frame of up to 64 KiB (less if the BBQueue max grant is smaller) and sends it with one grant and one commit, where each entry used to take its own. An entry too large for a batch, or with a key the database refuses, goes through the single-entry path after the pending batch, so the order is kept. The writer applies each operation with the same put, delete and error handling. With the option off, nothing of this is used.
- Files changed: `crates/milli/src/update/new/extract/cache.rs`, `crates/milli/src/update/new/merger.rs`, `crates/milli/src/update/new/channel.rs`, `crates/milli/src/update/new/indexer/write.rs` (batched frames), `crates/milli/src/index.rs`, `crates/milli/src/update/indexer_config.rs`, and the option in `crates/meilisearch/src/option.rs`, `lib.rs` and the analytics. Meilisearch v1.60.0 sends the keys in the old order and has no sequential writes (LMDB has none).

**Why**

During an import the indexing threads wait on the single database writer at the end of a batch ("waiting for database writes"). An instrumented build counted the puts of a TREC-COVID import on an empty index: about half of the puts in each word database came after the previous put's key, and about 15% after the largest key of the tree, the only ones ZeroDB's rightmost-leaf finger can take. Replaying the captured puts into ZeroDB alone, outside Meilisearch, took 5.4 s of CPU as received, 3.3 s once sorted, and 1.3 s sorted with sequential writes.

**Result**

Measured on 2026-12-10 on a MacBook (Apple silicon, 12 cores, other work running at the same time). One release binary of this change, rebased on entry 13, run with the option off and on (parallel cache freeze off), alternated, three runs each. TREC-COVID from IRBench (171,331 documents), default settings, one request per file. "Update" adds the even lines of the file to an index of the odd lines. Peak memory is the "peak memory footprint" of `/usr/bin/time -l` for the whole server; its maximum resident size is not used because it counts the pages of the memory-mapped database.

| Case | Batch, off | Batch, on | Waiting for database writes, off | On |
|---|---|---|---|---|
| Whole file, empty index | 15.2–16.0 s | 12.3–13.1 s | 3.17–3.42 s | 0.51–0.54 s |
| Odd lines, empty index | 8.7–9.8 s | 6.6–7.2 s | 2.05–2.10 s | 0.43–0.54 s |
| Even lines, update | 9.9–10.9 s | 9.2–10.6 s | 2.63–3.25 s | 1.85–2.20 s |

- Peak memory footprint: 3,185–3,203 MB off and 3,089–3,101 MB on for the whole file; 2,893–2,917 MB and 2,800–2,814 MB for the two imports.
- The same comparison on the binary before the rebase, the day before, gave the same picture: waiting 3.15–3.52 s off and 0.50–0.63 s on for the whole file, 2.64–2.73 s and 1.83–1.87 s for the update. Both runs vary with the load of the machine; off and on were always alternated.
- The four combinations of this option and the parallel cache freeze (entry 13), each importing the odd lines into an empty index once: every batch succeeds, the index holds 85,666 documents, and the answers to the 100 queries are identical.
- With the option off, the numbers are in the range of commit `adb50c4`, before the change, measured the same way on 2026-12-09: batch 14.2–15.5 s and waiting 3.07–3.14 s for the whole file, 7.8–8.5 s and about 2.0 s for the odd lines, 9.0–9.4 s and 2.55–2.86 s for the update.
- The answers to the 100 TREC-COVID queries (50 hits, ranking score details) are identical with the option off and on, for the whole file and after the update.
- The puts each database receives are the same: an order-independent fingerprint of every (database, key, value) put is identical before and after, for the whole file and for both halves. The answers to the 100 TREC-COVID queries (50 hits, ranking score details) are identical.
- A new unit test merges 300,000 keys from three sources, one of which spills, over two key ranges, and checks that they come out once each, in order, with the merged values.
- milli tests, clippy on both editions and the OpenAPI summary check pass. The existing tests run with the option off; the new unit test covers the sorted merge.

Measured on 2026-12-11 on an AWS `c8gd.8xlarge` (32 vCPU, 16 indexing threads), one binary of `main` at `a1cbb76`, option off and on, three alternated rounds; method in entry 13. Each cell gives the three runs and their median.

| | Option off | Option on | Change of the median |
|---|---|---|---|
| TREC-COVID, batch | 23.3, 23.6, 24.8 s (23.6 s) | 22.3, 22.9, 23.1 s (22.9 s) | -3% |
| TREC-COVID, "waiting for database writes" | 5.6, 6.0, 6.2 s | 1.4, 1.4, 1.4 s | -77% |
| TREC-COVID, "merging word proximity" | 9.8, 10.3, 10.5 s | 13.5, 14.1, 14.3 s | +37% |
| Hackernews, ten requests, batches | 51.6, 54.1, 54.8 s (54.1 s) | 58.2, 58.4, 63.0 s (58.4 s) | +8% |
| Hackernews, "waiting for database writes" | 11.9, 12.0, 12.7 s | 3.1, 3.1, 3.1 s | -74% |
| Hackernews, "merging word proximity" | 15.2, 17.0, 17.3 s | 29.5, 29.5, 33.6 s | +74% |

- **On this server the option does not shorten the import, and it lengthens it on hackernews.** The wait for the database writer drops as on the laptop, but the merge of the word proximity takes longer by as much or more. "Merging word caches" also grows on hackernews (9.6 s to 11.3 s).
- With the parallel cache freeze and the word pair ids also on, the same happens: "merging word proximity" is 6.4 s on TREC-COVID and 20.2 s on hackernews, against 3.4 s and 6.1 s with the cache freeze alone, and the hackernews import takes 45.3 s against 38.1 s.
- The size of the database directory after the import changes: 1,215 MB against 1,505 MB on TREC-COVID, 4,429 MB against 4,138 MB on hackernews. The cause was not looked for.
- Peak resident memory does not move (7.4 GB, 9.4 GB). No task failed, and the answers to the 100 TREC-COVID queries are identical with the option off and on.

Cause of the slower merge, profiled on 2026-12-11 on the same server: one hackernews import with the option on, under `perf record` at 199 Hz. The thread that interleaves the queues and sends the entries to the writer spent 3,177 samples, about 16 s, in the BBQueue `grant` called from `write_key_value`, most of them spinning on its atomic swap. It took one grant and one commit per entry. The batched frames described in "What" fix this.

Batched frames, measured on 2026-12-11 on an AWS `c8gd.8xlarge` in `eu-west-1` (32 vCPU). Two binaries, `main` at `7459e16` and the same commit with the batched frames, three rounds; in each round every configuration ran once, one after the other. Hackernews: 1,000,000 documents in ten files of 100,000, sent as ten requests to one index with `by` filterable and `score` and `time` sortable; the time runs from the first request to the end of the last task. Each cell gives the three runs and their median.

| Hackernews, ten requests | Before the batched frames | After | Change of the median |
|---|---|---|---|
| Ordered writes alone | 60.1, 60.5, 60.7 s (60.5 s) | 46.9, 47.5, 48.0 s (47.5 s) | -21% |
| Parallel cache freeze, word pair ids and ordered writes | 44.3, 45.1, 45.5 s (45.1 s) | 30.6, 30.8, 31.8 s (30.8 s) | -32% |

- In the same rounds, all options off took 53.5, 54.1 and 54.3 s (54.1 s), and the parallel cache freeze alone 38.3, 38.3 and 38.4 s (38.3 s). With the batched frames, ordered writes alone are now faster than all options off, and the three options together faster than the cache freeze alone.
- TREC-COVID, in the same rounds (one request, 171,331 documents): ordered writes alone 22.5, 22.9, 23.1 s (22.9 s) before and 17.6, 17.8, 17.8 s (17.8 s) after; the three options 14.5 s before and 9.0 s after in all three runs.
- No task failed. On hackernews, peak resident memory (`VmHWM`) stays at 9.0–9.1 GiB and the database directory at 4,400–4,454 MiB, before and after.

**Limits**

- The update case gains little. Its keys land inside the tree, between existing keys, where the rightmost-leaf finger does not apply, and each put still descends from the root: about 70% of the replayed put time is that descent. A prototype of a finger that serves any leaf, in ZeroDB (draft ADR-0053, not merged, needs approval), brings "waiting for database writes" in the update case from 1.81 s to 1.13–1.21 s and the batch from 8.7–8.9 s to 7.4–7.8 s, with the same answers, measured the same way through a local `[patch]` against ZeroDB `462d66f`. LIRA does not use it.
- Each merge starts one thread per bucket, so as many threads as rayon has, next to the rayon pool, and one thread interleaves their output. Without the batched frames, the interleaving thread spends its time in the BBQueue grant of each entry (see the result). With them, ordered writes are faster on the 32-vCPU server; the time of each merge step with the batched frames was not broken down.
- Replacing the lock taken by `flume`'s `len` on every frame with an atomic flag was tried and dropped: no measurable change (indexing 10.76 s against 10.90 s, minimum of three runs), likely because each merge now sends its frames from one thread.
- Not measured yet: document updates and deletions on a server, and the time of each merge step with the batched frames.

## 8. Index batches on different indexes at the same time

Merged on 2026-12-10 in [#51](https://github.com/qdequele/LIRA/pull/51), behind `--experimental-max-concurrent-index-batches`, which defaults to 1 (one batch at a time). The entry of `CHANGES.md`:

> **Index batches on different indexes at the same time (experimental)** (`CHANGES.md`, section 16)

**What**

- A new launch option, `--experimental-max-concurrent-index-batches <N>` (environment variable `MEILI_EXPERIMENTAL_MAX_CONCURRENT_INDEX_BATCHES`, configuration key `experimental_max_concurrent_index_batches`). It defaults to 1, which keeps the upstream behavior: one batch at a time.
- With N > 1, when the scheduler builds a batch of document or settings operations on one index, it adds up to N - 1 more such batches, each on a different index. Every other kind of batch runs alone. A task never overtakes an earlier task that is not a single-index document or settings operation, nor an earlier task on its own index.
- Each batch runs on its own thread with its own write transaction on its index. The batches share the indexing thread pool and split `--max-indexing-memory` between them. Their results are written to the task queue one after the other, once all of them have finished. A batch that fails or panics marks only its own tasks as failed.
- `GET /batches` and `GET /tasks` show every running batch, each with its own progress. A task cancelation stops every running batch, and the batches that were not canceled are retried.
- Only `crates/index-scheduler` and the option plumbing in `crates/meilisearch` change. The task queue format does not change.

**Why**

The scheduler runs one batch at a time. When several indexes receive documents at once, each waits for the others, and the indexing threads sit idle during the serial steps of a batch (the database writer, the merges).

**Result**

Measured on 2026-12-09 on a 12-core Apple M6 Mac (32 GiB) that was running other work (load average 6 to 19). Release build of commit `fa60bc8`, default settings, empty database. Method: an index receives the first 40,000 TREC-COVID documents so that the scheduler is busy, then TREC-COVID from IRBench (171,331 documents, 218 MB) is sent to two other indexes at the same time. The time is from the start of the first of the two batches to the end of the last. N=1 and N=2 runs were alternated.

| | N=1 | N=2 | Change | Runs each |
|---|---|---|---|---|
| Default indexing threads (6) | 28.7, 30.8, 31.2, 32.5 s (median 31.0 s) | 23.9, 24.8, 27.1, 32.5 s (median 26.0 s) | -16% | 4 |
| 12 indexing threads | 34.1 s | 22.8 s | -33% | 1 |

- With N=2 the two batches start together; each takes 24 to 33 s, against 14 to 18 s alone. "extracting words" goes from 6.5 to 9 s alone to 6.5 to 13 s together, and "merging word proximity" from 2.3 to 3.3 s to 2.9 to 5.4 s.
- Peak resident memory, sampled every 0.2 s: 3.6 to 4.1 GiB with N=1, 3.3 to 4.9 GiB with N=2; 5.0 and 5.1 GiB with 12 threads.
- Both indexes hold 171,331 documents in every run, and the top 10 hits of 6 queries are the same on both indexes and in all runs.
- index-scheduler: 7 new tests (two indexes together, the default of one batch per tick, a barrier task, an earlier task on the same index, a failing and a panicking batch, cancelation); the existing snapshots do not change.

Measured on 2026-12-11 on an AWS `c8gd.8xlarge` (32 vCPU, 64 GiB, 16 indexing threads) that ran nothing else, one binary of `main` at `a1cbb76`, three alternated rounds; method in entry 13. TREC-COVID (171,331 documents) is sent to four empty indexes at the same time; the time goes from the first request to the end of the last task. "Three options" are the parallel cache freeze, the word pair ids and the ordered index writes (entries 13 to 15). Each cell gives the three runs and their median.

| | Time | Change of the median | Peak resident memory |
|---|---|---|---|
| N=1, no option | 91.0, 92.7, 99.8 s (92.7 s) | | 10.3 GB |
| N=4 | 68.9, 69.2, 75.3 s (69.2 s) | -25% | 14.2 GB |
| N=1, three options | 55.3, 56.3, 56.7 s (56.3 s) | -39% | 7.7 GB |
| N=4, three options | 35.9, 36.8, 47.1 s (36.8 s) | -60% | 15.8 GB |

- No task failed, and every index holds its documents. Search answers were not compared in these runs.
- The second round of "N=4, three options" took 47.1 s against 35.9 and 36.8 s for the others; the cause was not looked for.

**Previously unmerged 20-index measurements.** The [measurement commit](https://github.com/qdequele/LIRA/commit/21367fd91) records experiments run on 2026-12-10 on an idle AWS `c8gd.8xlarge` with 32 vCPUs, 64 GiB of RAM and local NVMe. The release build `888938d` predates ordered writes and used 16 indexing threads. Each request ended with a marker document. The client timed from the start of the request until a document lookup found the marker, polling every 20 ms. This measures visibility by ID. The test did not issue a keyword query.

TREC-COVID was divided between 20 indexes. Each case ran three times with the batch limit rotated. The table gives the median of the runs. Starting all 20 imports at once sent 8,566 documents per index. The streams sent 500 or 2,000 documents per index every two seconds for 120 seconds.

| Input across the 20 indexes | One batch | Four batches | Twenty batches |
|---|---:|---:|---:|
| Burst, median time to marker | 16.5 s | 10.9 s | 11.2 s |
| 5,000 documents/s, median | 14.1 s | 2.1 s | 1.1 s |
| 5,000 documents/s, p99 | 37.2 s | 6.0 s | 2.7 s |
| 20,000 documents/s, median | 54.3 s | 23.7 s | 37.3 s |
| 20,000 documents/s, p99 | 131.3 s | 52.0 s | 89.7 s |
| 20,000 documents/s, achieved rate | 10,593/s | 15,428/s | 13,313/s |

Every index held the expected document count in all 27 runs. No configuration kept up with the heavier stream. Peak resident memory across cases reached 8.5 GiB with one batch, 14.9 GiB with four and 19.3 GiB with twenty. These numbers come from the earlier build. The 20-index test did not cover updates, mixed index sizes or different memory limits.

**Limits**

- A tick waits for its slowest batch: no new batch starts when one finishes early. The `finishedAt` of every batch of a tick is the end of the tick.
- A cancelation stops every running batch, not only the one that holds the canceled tasks.
- Settings batches that reindex do not split the memory budget. Each batch keeps its own floor of 50 MiB of writer buffer per thread, so two batches use twice that floor.
- The ordering rule is stricter than needed: any earlier task that is not a single-index document or settings operation stops the search for more batches.
- An index evicted from the index cache while a concurrent batch uses it was not tested.
- The laptop runs vary by up to 9 s. The two server tests used one dataset and equally sized indexes. The builds and workloads differ.

## 9. Indexing threads chosen from the search load

Merged on 2026-12-11 in [#55](https://github.com/qdequele/LIRA/pull/55), behind `--experimental-adaptive-indexing-threads`, off by default. The entry of `CHANGES.md`:

> **Indexing threads chosen from the search load (experimental)** (`CHANGES.md`, section 17)

**What**

- A new launch option, `--experimental-adaptive-indexing-threads` (environment variable `MEILI_EXPERIMENTAL_ADAPTIVE_INDEXING_THREADS`, configuration key `experimental_adaptive_indexing_threads`). With the option off, the search queue records nothing and every batch uses the indexing thread pool built at startup, as in Meilisearch v1.60.0.
- With the option on, the search queue records the number of search requests in the instance (running and waiting) every time it changes, in a `SearchLoad` (`crates/milli/src/search_load.rs`). It keeps the peak of each of the last 60 seconds; a level holds until the next change.
- At its start, each indexing batch (documents, settings, document edition and deletion, dynamic search rules, removal of shards) takes `threads = clamp(cap - 2 * peak - 1, max(1, cap / 4), cap)` threads, where `cap` is `--max-indexing-threads` when it is set and the number of logical cores otherwise, and `peak` is the search peak of the last 60 seconds: two threads per search request in the window, and one for the database writer. With no search in the window, the batch takes `cap` threads. A first rule, `cap - peak - 1`, left one thread per search request: measured on 2026-12-11 with the method of the Result section and 8 search clients, it chose 23 threads, and searches lost 20% of their throughput (3,211 searches/s against 4,020 with 16 threads; p99 8.7 against 7.2 ms).
- A rayon pool cannot be resized, so the batch gets a pool of that size. The last pool built is kept: a batch that chooses the same size reuses it, so batches processed at the same time (`--experimental-max-concurrent-index-batches`) share one pool. A replaced pool stops when the last batch that uses it ends. The whole batch, its settings update included, runs on the pool it took at its start. A debug log, target `indexing::threads`, gives the threads and the search peak of each batch.
- The pool built at startup (half the cores by default) is still built with the option on: the dump import, the upgrade of the dynamic search rules and the settings applied outside a batch use it.
- Files changed: `crates/milli/src/search_load.rs`, `crates/milli/src/update/indexer_config.rs`, `crates/index-scheduler/src/scheduler/process_batch.rs`, `process_index_operation.rs`, `process_upgrade.rs`, `enterprise_edition/network.rs`, `crates/meilisearch/src/search_queue.rs`, `main.rs`, and the option in `option.rs` and the analytics.

**Why**

The indexing thread pool has half the cores by default, so that searches find free cores during an import. When nobody searches, the other half stays idle. Measured on 2026-12-11 on an AWS `c8gd.8xlarge` (32 vCPU), with the three other indexing options on (entries 13 to 15), 32 indexing threads instead of 16 shortened the TREC-COVID import from 9.0 to 7.1 s and the import of 1,000,000 hackernews documents from 30.2 to 28.0 s (best of two runs).

**Result**

Measured on 2026-12-11 on an AWS `c8gd.8xlarge` (32 vCPU, 64 GiB). Each run imports the 1,000,000 hackernews documents (ten requests of 100,000) into one index while closed-loop clients search a second index, TREC-COVID (171,331 documents), with its 100 queries. `--experimental-parallel-cache-freeze` and `--experimental-word-pair-ids` are on in every run. The import time runs from the first document request to the end of the last task; the search figures cover the requests sent during the import. Medians of three alternated runs. t16 is the default (16 threads on 32 vCPU), t32 is `--max-indexing-threads 32`. The indexing threads were counted every half second. Every import indexed the 1,000,000 documents and no search request failed. Without an import, 8 clients get 4,260 searches/s, p50 1.5 ms and p99 7.1 ms.

| Search load | Configuration | Indexing threads | Import | Searches/s | Search p99 / p99.9 | Peak RSS |
|---|---|---|---|---|---|---|
| None | t16 | 16 | 38.3 s | | | 10.5 GB |
| None | t32 | 32 | 36.0 s | | | 12.9 GB |
| None | adaptive | 32 | 35.9 s | | | 12.9 GB |
| 2 clients | t16 | 16 | 38.1 s | 1,089 | 7.1 / 7.4 ms | 10.6 GB |
| 2 clients | t32 | 32 | 36.2 s | 899 | 8.2 / 14.6 ms | 13.2 GB |
| 2 clients | adaptive | 27 | 35.5 s | 1,031 | 7.2 / 7.9 ms | 12.3 GB |
| 8 clients | t16 | 16 | 38.5 s | 4,076 | 7.2 / 7.6 ms | 10.7 GB |
| 8 clients | t32 | 32 | 37.2 s | 3,216 | 9.9 / 16.6 ms | 13.3 GB |
| 8 clients | adaptive | 15 | 39.1 s | 4,099 | 7.2 / 7.6 ms | 10.2 GB |

A burst of 32 clients for 15 s, starting 5 s into the import after a minute without searches (search p99 and maximum during the import):

| Configuration | Indexing threads | Import | Searches/s | Search p99 / max | Peak RSS |
|---|---|---|---|---|---|
| t16 | 16 | 38.4 s | 3,416 | 22 / 37 ms | 10.8 GB |
| t32 | 32 | 37.1 s | 2,657 | 37 / 203 ms | 13.4 GB |
| adaptive | 32 | 37.2 s | 2,751 | 36 / 191 ms | 13.4 GB |

The rows without searches and the burst were measured with the first rule; with no search in the last minute, both rules give `cap`, so they apply to the current rule.

- Without searches, the import is 6% shorter than with the default, for 2.4 GB more peak memory.
- With 2 search clients, the import is 7% shorter than with the default, and searches lose 5% of their throughput (17% with 32 threads); their p99 does not move.
- With 8 search clients, searches lose nothing, and the import is 1.6% longer than with the default: 15 threads instead of 16.
- During a burst that starts in a batch, the batch already holds every core: adaptive behaves like t32.
- In each 2-client adaptive run, one half-second sample at the start of the import counted 44 to 49 threads: the pool of the setup indexing was stopping while the new pool started. Every other sample counted 27.

**Limits**

- The decision is taken at the start of a batch: a burst of searches that arrives during a batch competes with it for the cores until the batch ends.
- The signal counts requests, not their CPU cost: a cheap search and an expensive one count the same, and a request waiting in the queue counts as one.
- The window (60 s), the margin (two threads per search request and one for the database writer) and the floor (a quarter of `cap`) are fixed.
- The pool built at startup stays alive with the option on, with its idle threads.
- With `--experimental-max-concurrent-index-batches`, a batch that starts while another runs and chooses a different size gets its own pool: until the first batch ends, the two pools together can hold more threads than `cap`.

## 10. Word caches keyed on word numbers

Merged on 2026-12-13 in [#57](https://github.com/qdequele/LIRA/pull/57), behind `--experimental-numeric-cache-keys`, off by default. The entry of `CHANGES.md`:

> **Word caches keyed on word numbers, behind `--experimental-numeric-cache-keys`** (`CHANGES.md`, section 18)

**What**

- A document import gathers the docids of every word in per-thread caches (`BalancedCaches`), one hash map per bucket, before merging them across threads and writing them. The keys of these maps are byte strings: the word, the word followed by a field id or a position, or a proximity byte and two words.
- With `--experimental-numeric-cache-keys` (or `MEILI_EXPERIMENTAL_NUMERIC_CACHE_KEYS`), each extraction thread gives a `u32` number to each distinct word it sees (`WordInterner`, in `extract/numeric_keys.rs`). The caches of the word, exact word, word field id, word position and word pair proximity databases are keyed on a fixed-size key of two numbers and a `u16` (`NumericKey`), hashed with FxHash.
- The bytes of a key are rendered from the thread's words in two places only: when an entry spills to the grenad sorters, and when the caches of all threads are merged. The merge orders the keys of each range by their exact byte order without rendering them (`cmp_keys`). The bucket of a key is computed from the hashes of its words, so a key lands in the same bucket on every thread.
- The word pairs use the thread's word numbers, so the option includes what `--experimental-word-pair-ids` does.
- The settings path, the `fid_word_count` cache and the old path are unchanged. The option goes through `IndexerOpts`, `StaticIndexerConfig` and `GrenadParameters`. The database format does not change.

**Why**

On the old path every token copies its word into the cache key buffer, hashes the whole string, and compares strings in the map. Word pairs build a key of two words for each pair in the window. A fixed-size key hashes and compares in a few instructions, and each thread stores the bytes of a word once.

**Result**

Measured on 2026-12-13 on a MacBook (12 cores, 32 GiB) that was also running other sessions, with a load average of 5.1 to 10.6. This is local and indicative only. One release binary of the branch, the option off and on, alternated. TREC-COVID from IRBench (171,331 documents), one request, empty index, default settings, 6 indexing threads. Peak memory is the footprint that `/usr/bin/time -l` reports. Each cell gives the range and the median.

| Baseline | Indexing memory | Runs | Option | Batch | Extracting words | Waiting for database writes | Peak footprint |
|---|---|---|---|---|---|---|---|
| Old path | Default | 4 | off | 14.28–14.59 s (14.48) | 6.29–6.67 s (6.51) | 3.09–3.13 s | 3,344–3,352 MB |
| Old path | Default | 4 | on | 13.07–13.24 s (13.18) | 5.27–5.43 s (5.37) | 2.74–2.83 s | 3,402–3,430 MB |
| Old path | `--max-indexing-memory 2GiB` (caches spill) | 3 | off | 15.11–15.33 s (15.31) | 6.32–6.58 s (6.44) | 2.80–3.01 s | 2,493–2,499 MB |
| Old path | `--max-indexing-memory 2GiB` | 3 | on | 14.01–14.11 s (14.04) | 5.43–5.66 s (5.57) | 2.60–2.71 s | 2,522–2,527 MB |
| `--experimental-word-pair-ids` | Default | 4 | off | 13.69–14.30 s (13.86) | 5.72–5.79 s (5.77) | 3.07–3.55 s | 3,341–3,349 MB |
| `--experimental-word-pair-ids` | Default | 4 | on | 12.86–13.32 s (13.16) | 5.30–5.49 s (5.40) | 2.67–2.78 s | 3,408–3,418 MB |

- Against the old path, "extracting words" is 14% to 18% shorter and the batch 8% to 9% shorter. Against `--experimental-word-pair-ids` alone, which this option includes, "extracting words" is 6% shorter and the batch 5% shorter. The ranges do not overlap in any of the three comparisons.
- "Waiting for database writes" is 0.2 to 0.4 s shorter. "Merging word caches" (1.49 to 1.54 s at default memory) and "merging word proximity" (2.43 to 2.55 s) do not get shorter, though the merge now renders the keys.
- The peak footprint is 23 to 86 MB higher with the option on: the word tables of each thread.
- All 171,331 documents are indexed in every run. The answers to the 100 TREC-COVID queries (50 hits, ranking score) are identical in all 22 runs.
- A unit test indexes, updates and deletes documents with the option off and on, with proximity by word and by attribute, and compares every database of the index entry by entry. A cache-level test compares the merged entries of numeric and byte caches with no spill, a full spill and a partial spill.

Measured on 2026-12-13 on an AWS `c8gd.8xlarge` in `eu-west-1` (32 vCPU, Graviton4, local NVMe for the database), default indexing threads (16). One release binary with frame pointers, of commit `de31b8d96`. Three alternated rounds; each configuration ran on a fresh server and database. Hackernews: 1,000,000 documents in ten files of 100,000, enqueued together, after setting `by` filterable and `score` and `time` sortable. TREC-COVID: 171,331 documents in one request. The time runs from the first request to the end of the last task. "Three options" is `--experimental-parallel-cache-freeze`, `--experimental-word-pair-ids` and `--experimental-ordered-index-writes`. Each cell gives the three runs and their median.

| Configuration | Hackernews 1M | TREC-COVID | Peak resident memory, hackernews / TREC-COVID |
|---|---|---|---|
| All options off | 54.8, 54.9, 55.2 s (54.94 s) | 24.8, 24.8, 25.2 s (24.80 s) | 9.4 / 7.4 GB |
| Three options | 30.8, 30.8, 31.0 s (30.77 s) | 10.9, 10.9, 11.1 s (10.85 s) | 9.5 / 7.4 GB |
| Three options and numeric cache keys | 29.6, 29.8, 30.4 s (29.75 s) | 10.2, 10.2, 10.4 s (10.24 s) | 9.8 / 7.4 GB |
| Three options and the writer leaf finger | 27.7, 27.9, 28.1 s (27.92 s) | 9.2, 9.2, 9.2 s (9.21 s) | 9.5 / 7.4 GB |
| All five | 26.9, 27.1, 27.1 s (27.10 s) | 8.6, 8.6, 8.6 s (8.60 s) | 9.8 / 7.3 GB |

- On top of the three options, the numeric cache keys make the import 3.3% shorter on hackernews and 5.6% shorter on TREC-COVID (medians). Together with the writer leaf finger (entry 19), 11.9% and 20.7%. The run ranges do not overlap between any two configurations.
- Peak resident memory is about 0.3 GB higher on hackernews with the numeric cache keys (9.8 against 9.5 GB); it does not change on TREC-COVID.
- No task failed in any run, and the answers to the 100 TREC-COVID queries are identical in all 15 TREC-COVID runs.

**Limits**

- The server measurement is one machine type and two imports into an empty index, with the option on top of the three options only.
- Only document imports use the numeric keys. Settings changes keep the byte keys.
- The word numbers are per thread and live for the whole extraction, so a thread's word table grows with the distinct words it sees. It sits in the same allocator as the caches and counts toward their memory limit, but a spill does not free it: on a corpus with many distinct words, the caches spill earlier than on the old path.
- A spill renders the key of every new entry once, which costs the time the old path spent on building the key.
- Document updates and deletions were tested for equality only; their speed was not measured.

## 11. Extraction caches split into key ranges before the merge (dropped)

Dropped on 2026-12-13: never merged, and the code was removed. It was the option `--experimental-range-cache-buckets`, off by default, on the branch `qdequele/merge-range-buckets-c66e5c`, last commit `a63f1cdaa` (local only, never pushed; the branch was deleted, so the commit can be found only by its SHA until git prunes it).

**What was tried**

- With ordered writes (section 7), every hash bucket of the extraction caches holds keys from the whole key space, so the writer receives a merge of all the buckets, and the slowest bucket holds back the others.
- The option split the buckets again when the caches were frozen, into as many key ranges as there were buckets. The bounds were quantiles of a sample of the keys held in memory: 256 samples per range, taken from each cache in proportion to its size. Each in-memory entry went to its range; the spilled files were shared by every range, and each range read them from its lower bound to its upper bound.
- Each range was merged on its own thread. With ordered writes, the ranges went to the writer one after the other, with no key-order sequencer; a range that was ahead buffered its share of 256 MiB. Without ordered writes, the ranges were merged in parallel.
- The databases were byte-identical with the option on and off (a milli test compared every database).

**Result**

Measured on 2026-12-13 on a MacBook (Apple M6, 12 cores, 32 GiB), local and indicative: other sessions used the machine during the runs (load average 4 to 10). Import of TREC-COVID (171,331 documents) with `--experimental-ordered-index-writes`, 4 runs of each configuration, alternated with the option off and with section 12. Medians from the batch progress trace:

| Configuration | Batch | Merging word caches | Merging word proximity | Extracting words | Peak memory |
|---|---|---|---|---|---|
| Off | 16.8 s | 2.46 s | 3.78 s | 7.76 s | 3.24 GB |
| Range buckets | 23.6 s | 3.15 s | 7.98 s | 7.92 s | 3.29 GB |

- The import was 40% longer with the option on. Merging the word proximity caches took twice as long, and every run with the option on was slower than every run without it.
- The answers to the 100 TREC-COVID queries were the same.
- "Waiting for database writes" stayed under 0.1 s in every run: on this machine the writer was not the limit.

**Why it was dropped**

It was slower, with no case where it helped. The likely cause, not profiled: the split ran on one thread (the in-memory caches cannot move between threads), with one more pass over every entry, and with ordered writes the ranges reached the writer one at a time, so the merge of the next range could not overlap much with the current one.

**What it would take to revisit**

- A split that runs in parallel, or bucketing by range at insertion instead of at freeze time.
- Ranges merged ahead of the writer with a deeper lookahead, and a profile of the merge step to confirm the cause.
- A measurement on a server where the writer is the limit.

## 12. Size of the queue between the merge and the writer (dropped)

Dropped on 2026-12-13: never merged, and the code was removed. It was the option `--experimental-merge-queue-size`, a byte size, unset by default, on the same branch as section 11 (last commit `a63f1cdaa`).

**What was tried**

- The queue (BBQueue) between the extraction threads and the database writer takes the larger of 5% of the indexing memory and 50 MiB per thread. The option replaced this size, with a floor of 1 MiB per indexing thread.
- The idea: when the writer is slower than the merge, the merge threads wait for room in the queue; a larger queue lets them finish sooner.
- The databases were byte-identical with a 4 MiB queue and with the default.

**Result**

Measured on 2026-12-13 with the method of section 11 (local and indicative), with `--experimental-merge-queue-size 4GiB`:

| Configuration | Batch | Merging word caches | Merging word proximity | Extracting words | Peak memory |
|---|---|---|---|---|---|
| Default | 16.8 s | 2.46 s | 3.78 s | 7.76 s | 3.24 GB |
| 4 GiB | 18.2 s | 2.84 s | 3.19 s | 8.61 s | 3.42 GB |

- No gain: the differences are within the noise of the machine, and peak memory was 0.2 GB higher. The answers to the 100 queries were the same.

**Why it was dropped**

No gain was measured. "Waiting for database writes" stayed under 0.1 s with the default size, so the merge never waited for room in the queue: a larger queue had nothing to remove.

**What it would take to revisit**

It was measured only where the writer was never the limit. On a server where the writer is the limit and the queue fills (for example hackernews 1M on the c8gd.8xlarge), a larger queue could still show a gain: measure "waiting for database writes" there first.

## 13. ZeroDB's leaf finger for the database writer

Merged on 2026-12-13 in [#58](https://github.com/qdequele/LIRA/pull/58), behind `--experimental-writer-leaf-finger`, off by default. The entry of `CHANGES.md`:

> **ZeroDB's leaf finger for the database writer, behind `--experimental-writer-leaf-finger`** (`CHANGES.md`, section 19)

**What**

- LIRA pins ZeroDB at `3e1a34b`, the merge of ZeroDB [#203](https://github.com/qdequele/ZeroDB/pull/203) on `main`. It holds `zerodb-typed` and ADR-0053's leaf finger ([#202](https://github.com/qdequele/ZeroDB/pull/202)) with its back-off when puts arrive in no order (#203). The previous pin, `8372b98`, is its ancestor. Outside the finger, the engine changes it brings are page tracing behind `--cfg zerodb_page_trace`, which LIRA does not set.
- With the finger on, a ZeroDB write transaction keeps the path to the leaf of the last put of each database. A put whose key falls in that leaf, checked against the separators on the path, goes there without descending from the root. The finger served only the rightmost leaf before ADR-0053; it now serves any leaf, so keys that land inside the tree, as in an update, can skip the descent too.
- Behind an experimental launch option, off by default: `--experimental-writer-leaf-finger` (environment variable `MEILI_EXPERIMENTAL_WRITER_LEAF_FINGER`, configuration key `experimental_writer_leaf_finger`). It goes through `IndexerOpts`, `StaticIndexerConfig` and `GrenadParameters` to `write_to_db`. It is meant to be used with `--experimental-ordered-index-writes` (entry 15), which sends the keys in order.
- When the writer starts, it turns ZeroDB's sequential writes (`Env::set_sequential_writes`) on for the 18 databases it fills (`Index::set_writer_sequential_writes`), and back off when it returns, on error too. A write transaction reads the setting of a database the first time it touches it, so the finger applies to the databases that the batch's transaction touches from the writer on, until the transaction ends, and to no later transaction. The setting is not stored in the file.
- Ordered index writes no longer turn sequential writes on (entry 15 did, for 11 word and facet databases). On this pin that setting is the any-leaf finger, so leaving it in entry 15's option would have made the two impossible to measure apart.
- Files changed: `Cargo.toml`, `Cargo.lock`, `crates/milli/src/index.rs`, `crates/milli/src/update/new/indexer/write.rs` and `mod.rs`, `crates/milli/src/update/new/merger.rs` (two calls removed), `crates/milli/src/update/indexer_config.rs`, `crates/milli/src/update/helpers/grenad_helpers.rs`, and the option in `crates/meilisearch/src/option.rs`, the analytics, the test server and `config.toml`.

**Why**

A 2026-12-11 profile of a 1M-document hackernews import on an AWS `c8gd.8xlarge` found the single database writer thread to be the limit, on one core, with about 30% of its time spent descending the B+tree from the root on each put (`search_path_into`, `leaf_lookup`). Entry 15's Limits records that a prototype of the any-leaf finger lowered "waiting for database writes" in the update case. ZeroDB has since accepted ADR-0053 and merged it.

**Result**

Measured on 2026-12-13 on a MacBook (Apple silicon, 12 cores), local and indicative only: other sessions were building and testing on the machine (load average 6 to 13). One release binary of commit `a2d66d4` (this change, before main's entry 18 was merged in), run with the finger off and on, alternated, the order swapped each round, four rounds. TREC-COVID from IRBench (171,331 documents), default settings, one request per file. "Full" imports the whole file into an empty index; "update" adds the even lines to an index of the odd lines and records the second batch. Times are the batch duration and its "waiting for database writes" step from `/batches`. "Ordered" is `--experimental-ordered-index-writes` alone; "all" adds `--experimental-word-pair-ids` and `--experimental-parallel-cache-freeze`. Each cell gives the runs and their median.

| Case | Batch, finger off | Batch, finger on | Waiting for database writes, off | On |
|---|---|---|---|---|
| Ordered, full | 15.95, 17.93, 18.06, 18.39 s (18.00 s) | 16.69, 17.00, 17.76, 18.14 s (17.38 s) | 0.00, 0.95, 1.14, 1.41 s (1.05 s) | 0.00, 0.00, 0.12, 0.14 s (0.06 s) |
| Ordered, update | 10.91, 12.25, 13.50, 15.21 s (12.88 s) | 9.72, 11.72, 12.83, 13.68 s (12.27 s) | 1.35, 1.71, 1.73, 2.05 s (1.72 s) | 1.04, 1.17, 1.24, 1.28 s (1.21 s) |
| All, full | 13.13, 14.30, 16.72, 17.89 s (15.51 s) | 10.66, 13.20, 14.22, 17.07 s (13.71 s) | 0.00, 1.31, 1.47, 1.54 s (1.39 s) | 0.00, 0.00, 0.00, 0.18 s (0.00 s) |
| All, update | 8.63, 10.54, 11.17, 11.20 s (10.85 s) | 9.07, 9.34, 10.78, 12.25 s (10.06 s) | 0.82, 1.66, 1.78, 1.94 s (1.72 s) | 1.09, 1.29, 1.43, 2.88 s (1.36 s) |

- The wait for the writer drops in every case: to about zero for the full imports, by 0.4 to 0.5 s (median) for the updates. The batch medians are 0.6 to 1.8 s lower with the finger, but the runs overlap: on this loaded machine the batch times are not conclusive.
- The first "ordered, full, off" run failed on a client timeout before the import started (cause not looked for); it was run again after the four rounds, followed by one more "on" run, 13.67 s with no wait, not in the table.
- Peak memory footprint (`/usr/bin/time -l`, whole server): 3,232–3,251 MB for every full import and 2,920–2,978 MB for every update, finger off or on.
- Every import holds 171,331 documents. A new test (`writer_leaf_finger_stores_the_same_entries`) indexes the same documents, then an update of half of them, with the finger off and on, with ordered writes on and off, on four threads, and finds every entry of the 21 databases that the writer and the post-processing fill identical. The main database's timestamps and documents stats are left out: the stats are computed from the page count of the documents tree, which already varies from run to run with the finger off, because the extraction threads send the documents in a varying order.
- milli and index-scheduler tests, the integration `documents::` and `search::` tests, fmt and clippy on both editions pass.

Measured on 2026-12-13 on an AWS `c8gd.8xlarge` in `eu-west-1` (32 vCPU, Graviton4, local NVMe for the database), default indexing threads (16). One release binary with frame pointers, of commit `de31b8d96`. Three alternated rounds; each configuration ran on a fresh server and database. Hackernews: 1,000,000 documents in ten files of 100,000, enqueued together, after setting `by` filterable and `score` and `time` sortable. TREC-COVID: 171,331 documents in one request. The time runs from the first request to the end of the last task. "Three options" is `--experimental-parallel-cache-freeze`, `--experimental-word-pair-ids` and `--experimental-ordered-index-writes`. Each cell gives the three runs and their median.

| Configuration | Hackernews 1M | TREC-COVID | Peak resident memory, hackernews / TREC-COVID |
|---|---|---|---|
| All options off | 54.8, 54.9, 55.2 s (54.94 s) | 24.8, 24.8, 25.2 s (24.80 s) | 9.4 / 7.4 GB |
| Three options | 30.8, 30.8, 31.0 s (30.77 s) | 10.9, 10.9, 11.1 s (10.85 s) | 9.5 / 7.4 GB |
| Three options and numeric cache keys | 29.6, 29.8, 30.4 s (29.75 s) | 10.2, 10.2, 10.4 s (10.24 s) | 9.8 / 7.4 GB |
| Three options and the writer leaf finger | 27.7, 27.9, 28.1 s (27.92 s) | 9.2, 9.2, 9.2 s (9.21 s) | 9.5 / 7.4 GB |
| All five | 26.9, 27.1, 27.1 s (27.10 s) | 8.6, 8.6, 8.6 s (8.60 s) | 9.8 / 7.3 GB |

- **On the server the finger shortens the import:** on top of the three options, by 9.3% on hackernews and 15.1% on TREC-COVID (medians). With the numeric cache keys as well (all five), by 11.9% and 20.7%. All five against all options off: 51% shorter on hackernews, 65% on TREC-COVID. The run ranges do not overlap between any two configurations.
- Peak resident memory does not change with the finger (9.5 GB on hackernews, 7.4 GB on TREC-COVID).
- Steps of one hackernews round (round 1), three options against all five, totals from the batch progress traces: "merging word proximity" 10.01 → 8.24 s, "extracting words" 8.09 → 7.14 s, "merging word caches" 4.11 → 3.86 s, "waiting for database writes" 1.82 → 1.07 s, "post processing words" 2.47 → 2.50 s, "finalizing" 2.02 → 2.19 s. This round mixes the effects of the two options.
- No task failed in any run, and the answers to the 100 TREC-COVID queries are identical in all 15 TREC-COVID runs.

**Limits**

- The server measurement covers two imports into an empty index, with the finger on top of the three options only. Not measured yet: document updates on the server, where the any-leaf finger was meant to help most, and the finger without ordered writes.
- With ordered writes alone, entry 15's measurements had the rightmost-leaf finger on; they now have no finger. The two pins were not compared on the same machine and load.
- The finger also covers the databases whose keys ordered writes do not sort (documents, external document ids, the per-document facet values). Where their puts arrive in no order, ZeroDB's back-off bounds its cost; this was not measured apart.
- A database that the batch's transaction touched before the writer started keeps the finger off for that batch.

## 14. Fields filtered only for equality keep only what equality needs

Merged on 2026-12-13 in [#60](https://github.com/qdequele/LIRA/pull/60), behind `--experimental-equality-only-number-levels` and `--experimental-equality-only-facet-values`, both off by default. The entry of `CHANGES.md`:

> **Fields filtered only for equality keep only what equality needs, behind two options** (`CHANGES.md`, section 20)

**What**

A field whose filterable rule is `filter: {equality: true, comparison: false}`, with no facet search, not sortable, not in an `:asc`/`:desc` ranking rule, not the distinct attribute and not a geo field, is filtered with `=`, `!=`, `IN`, `NOT`, `EXISTS`, `IS NULL` and `IS EMPTY` only. These filters read level 0 of `facet_id_f64_docids` / `facet_id_string_docids` and the `exists`, `null` and `empty` bitmaps, nothing else. Two experimental launch options, one per structure:

- `--experimental-equality-only-number-levels` (`MEILI_EXPERIMENTAL_EQUALITY_ONLY_NUMBER_LEVELS`, `experimental_equality_only_number_levels`): such a number field gets no facet levels above level 0, as string fields already do in Meilisearch. Levels left by an earlier indexing are removed at its next indexing. A field that comes to need levels (made comparable or sortable) with only level 0 in the database gets its levels built in bulk; Meilisearch did not rebuild them on that settings change for strings, and with this option it does for numbers and strings.
- `--experimental-equality-only-facet-values` (`MEILI_EXPERIMENTAL_EQUALITY_ONLY_FACET_VALUES`, `experimental_equality_only_facet_values`): such a field keeps no per-document facet values (`field_id_docid_facet_f64s` and `field_id_docid_facet_strings`). The mode is decided when an indexing batch starts on an index with no document, and stored in the index (`equality-only-facet-values` in the main database): an index keeps the mode it was filled with when the option changes, so its databases stay consistent. A settings change that makes a field need its values back (distinct attribute, sort, comparison, facet search) extracts them again; one that removes the need deletes them.
- The readers of the per-document values were checked. Deletions and updates do not read them (the indexer extracts the old values from the stored document). Sort, geo and facet search (which reads the original strings) only run on fields that keep them. Two readers remain, and both read the facet bitmaps and the documents for these fields instead of refusing the request, so the API does not change:
  - **Facet distribution** (`facets`): these fields always take the path that walks the facet bitmaps, which Meilisearch already takes above 3,000 candidates. The original spelling of a string (the bitmaps hold it lowercased and NFKD-normalized) is read from one document that holds the value, instead of from `field_id_docid_facet_strings`. Refusing the distribution for these fields would have been an API change, and returning the normalized strings would have lost the spelling.
  - **Search-time `distinct`** on such a field, which Meilisearch allows on any filterable field: the values of the document are read from the document and their level-0 bitmaps excluded.
- The `exists` bitmap is kept: `EXISTS` is allowed as soon as a field is filterable, with no feature of its own to turn off, and `!=` / `NOT` do not read it (they subtract from all documents). It weighs 0.08 MB on WANDS.
- Files: `crates/milli/src/update/new/extract/faceted/extract_facets.rs`, `update/new/indexer/mod.rs` and `post_processing/mod.rs`, `update/settings.rs`, `fields_ids_map/metadata.rs` (`require_facet_docid_values`), `index.rs`, `search/facet/facet_distribution.rs` and `mod.rs` (`facet_values_from_document`), `search/new/distinct.rs`, the options in `meilisearch/src/option.rs`, the analytics, the test server and `config.toml`. Tests in `search/facet/equality_only_tests.rs`. No migration: an index without the stored key is in Meilisearch's mode.

**Why**

On a catalog filtered by attributes, the per-document facet values are the largest database of the index, though equality filters never read them. On WANDS with six equality-only fields, `field_id_docid_facet_strings` was 325 MB of a 643 MB index: one entry per (field, document, value), with the original string as the value.

**Result**

Measured on 2026-12-13 on a MacBook (Apple silicon, 12 cores, 32 GiB) that other sessions were loading (load average 13 to 28): local and indicative only. One release binary of this branch. WANDS from IRBench (42,994 products, 104 MB of NDJSON), one request into an empty index, `searchableAttributes: [name, description]`, `product_class`, `category`, `features`, `rating_count`, `average_rating`, `review_count` filterable with `{equality: true, comparison: false}` and no facet search, `maxTotalHits` 50,000. Database sizes from `zerodb-tools stat` (pages × 4 KiB).

| Database | Options off | Number levels | Facet values | Both |
|---|---|---|---|---|
| Whole index | 643.15 MB | 635.09 MB | 311.14 MB | 310.22 MB |
| `field_id_docid_facet_strings` | 325.28 MB (2,629,883 entries) | 319.18 MB | 0 | 0 |
| `field_id_docid_facet_f64s` | 6.12 MB (100,626 entries) | 6.28 MB | 0 | 0 |
| `facet_id_f64_docids` | 1.09 MB (6,902 entries) | 0.52 MB (5,180) | 1.09 MB | 0.53 MB (5,180) |
| `facet_id_string_docids` | 18.07 MB | 18.12 MB | 18.28 MB | 18.18 MB |
| `facet_id_exists_docids` | 0.08 MB | 0.08 MB | 0.08 MB | 0.08 MB |

- **The index is 52% smaller with `--experimental-equality-only-facet-values`** (643 → 311 MB). The number levels save 0.57 MB of the number facet database (−52% of it), which is small on WANDS: its three number fields have few distinct values. The other databases are within ±1.5% from run to run.
- **Import, 5 alternated rounds per configuration** (batch steps from `/batches`, medians): "extracting facets" 0.667 s off, 0.706 s with the number levels, 0.322 s with the facet values, 0.381 s with both; "finalizing" (the commit) 0.481, 0.396, 0.233, 0.277 s; "waiting for database writes" 0.537, 0.474, 0.411, 0.421 s. Facet post-processing stays under 30 ms in every configuration. The whole batch (medians 3.51, 4.00, 3.35, 3.00 s; minimums 3.12, 3.27, 2.61, 2.57 s) varied too much with the load to conclude, as did the "extracting words" step, which no option touches (0.74 to 1.01 s).
- **Search latency**, client side over keep-alive HTTP, 50 or 100 requests after 5 warm-ups, four rounds per configuration (one in a row, three alternated); each cell is the lowest of the four medians, in ms.

| Request | Off | Number levels | Facet values | Both |
|---|---|---|---|---|
| 16 filters (`=`, `!=`, `IN`, `NOT`, `AND`, `EXISTS` on strings and numbers, `q` empty and `bed`), range of the cells | 0.87–2.87 | 0.89–3.80 | 0.87–2.86 | 0.91–3.01 |
| Facet distribution of 4 fields, all documents | 0.37 | 0.32 | 0.64 | 0.63 |
| Same, `q=bed` | 0.73 | 0.53 | 0.88 | 0.87 |
| Same, `q=chair` | 0.58 | 0.48 | 0.74 | 0.75 |
| Same, `filter: product_class = "Beds"` (1,261 candidates) | 2.37 | 2.08 | 0.69 | 0.75 |
| Facet distribution sorted by count, all documents / `q=bed` / filter / `q=chair` | 0.63 / 0.81 / 0.94 / 0.67 | 0.73 / 0.93 / 1.07 / 0.76 | 0.87 / 1.10 / 0.99 / 1.00 | 0.89 / 1.09 / 0.85 / 1.01 |
| Search-time `distinct` on `product_class`, `q=chair` / `q=rug` | 1.29 / 0.92 | 1.24 / 0.91 | 1.50 / 1.08 | 1.54 / 1.13 |
| Search-time `distinct` on `average_rating`, `q=chair` / `q=rug` | 0.99 / 0.73 | 1.04 / 0.75 | 2.25 / 0.99 | 2.33 / 1.03 |

- Filters are as fast with the options as without: the cells of each filter are within 0.15 ms of each other across off, facet values and both. The higher cells of the number-levels column (up to +1.1 ms on string filters, which that option does not touch) come from the load.
- With the facet values off, the facet distribution costs 0.15 to 0.3 ms more over many candidates (one document read per string value shown) and is 3× faster over few candidates (the bitmap path instead of reading each candidate's values). A search-time `distinct` on such a field costs up to 1.3 ms more on 100 hits: it reads each document.
- **Same answers.** In every round, the 16 filters return the same documents and totals in all four configurations, and so do the `distinct` searches. Facet distributions with `maxValuesPerFacet` raised to 100,000, in both orders, give the same counts for every value of the six fields. The order differs on the number fields only: sorted by count, ties are broken in another order without levels; sorted by name over 3,000 candidates or fewer, the numbers come in numeric order (the bitmap path, as above 3,000 candidates in Meilisearch) instead of string order ("1018" before "2"). With the default `maxValuesPerFacet` of 100, this changes which 100 of `review_count`'s 2,311 values are shown in two of the eight distribution requests.
- Three unit tests compare an index with the options off and on: filters (`=`, `!=`, `IN`, `NOT`, `EXISTS`, `IS NULL`, `IS EMPTY`, on strings, numbers, booleans and nested fields), distributions in three orders over none, few and all candidates, and search-time distinct, after an import, after updates and deletions, and after settings changes that make fields comparable or distinct and back; they snapshot the per-document values and levels of each field. A fourth checks that an index keeps its mode when the option changes. milli tests, the `search::`, `settings::` and `documents::` integration tests, fmt and clippy on both editions pass.

**Limits**

- The facet values option applies to an index only when a batch starts with no document in it. An existing index must be emptied or rebuilt to switch, and an index filled with the option keeps it after the option is turned off.
- A facet distribution or a search-time `distinct` on such a field reads documents; on an index where these are frequent, the cost above applies to each request. Nothing refuses them or warns.
- The order of number values in a facet distribution can differ from Meilisearch's, as described above.
- A field with `facetSearch: true` keeps its per-document values: the facet search reads the original spelling of each string from `field_id_docid_facet_strings`.
- Only WANDS was measured, on a loaded laptop, with one import. Not measured yet: a dataset with many distinct numbers (where the levels matter), updates and deletions, the settings changes, and the time of a server-side import.

## 15. An index without proximity or words by attribute: `proximityPrecision: none` and `wordAttributeIndex: whenNeeded`

Merged on 2026-12-13 in [#62](https://github.com/qdequele/LIRA/pull/62). Two index settings, both opt-in: the defaults stay `byWord` and `always`. The entry of `CHANGES.md`:

> **`proximityPrecision: none` and `wordAttributeIndex: whenNeeded`: an index without proximity or words by attribute** (`CHANGES.md`, section 22)

**What**

Two index settings, each alone measurable:

- **`proximityPrecision: none`.** A fourth value: the index builds neither `word_pair_proximity_docids` (`byWord`) nor `docid_word_positions` (`byPosition`, entry 4). Changing to or from `none` builds or clears these databases, through the same settings path as `byPosition`.
  - The `proximity` ranking rule is skipped, as a disabled `wordPosition` skips its rule. It is not refused, so that `rankingRules` can stay the same when the precision changes.
  - A phrase of two words or more is refused with `invalid_search_q` and a message that names the setting. A phrase of one word, or of one word and stop words, is searched as that word. Verifying phrases by reading the candidate documents was not chosen: its cost grows with the number of documents that contain all the words, with no bound, and `byPosition`, which reads a structure made for it, is already 8 to 15 times slower (entry 4). A user who needs phrases without the pair database has `byPosition`; an error is better than results that are silently wrong.
  - Split words ("sunflower" also matched as "sun flower") are not derived: they need the proximity of two words. Concatenated words ("sun flower" also matched as "sunflower") are kept: they read `word_docids` only.
  - Stored with the other values of `ProximityPrecision`, appended at the end of the enum, so the values of existing indexes read as before. No migration.
- **`wordAttributeIndex: "always" | "whenNeeded"`.** With `whenNeeded`, the index builds `word_fid_docids` and `word_prefix_fid_docids` only when one of its settings reads them: the `attribute`, `attributeRank` or `exactness` ranking rule, `proximityPrecision: byAttribute`, or a non-empty `stemming.disableOnAttributes` (`crates/milli/src/word_attribute_index.rs`). `wordPosition`, `typo`, `words`, `sort` and `proximity` with `byWord` or `byPosition` do not read them.
  - A settings change that makes them needed builds them from the documents, then the prefix database from the prefix FST; one that makes them unneeded clears them. The extraction writes the words by attribute only when they are needed, on the document path and on the settings path.
  - `attributesToSearchOn` reads them. Without them it is refused with `invalid_search_attributes_to_search_on` and a message that names the setting, unless it lists all the searchable attributes, or `*`: that is searching all the attributes, and it falls back to no restriction.
  - An index setting rather than a launch option: it stays with the index, two indexes on one server can be compared, and the internal index of the dynamic search rules, which uses `byAttribute`, is not affected.
  - Stored as a key of the main database, absent for `always`; an index without the key reads as `always`, so no migration. `GET /settings` shows it only when it is `whenNeeded`, as LIRA's experimental stemming settings, so the settings of an index that does not use it read as in Meilisearch. Route `/indexes/{index_uid}/settings/word-attribute-index`, error code `invalid_settings_word_attribute_index`.
- `none` alone indexes as `byAttribute` does: neither builds a pair or position database. Its gain is to let `whenNeeded` drop the words by attribute, which `byAttribute` needs.
- Files changed: `crates/milli/src/proximity.rs`, `word_attribute_index.rs` (new), `update/settings.rs`, the word extractors in `update/new/extract/searchable/`, `update/new/indexer/mod.rs` and `post_processing/mod.rs`, the search in `search/new/` (`mod.rs`, `db_cache.rs`, `resolve_query_graph.rs`, `query_term/compute_derivations.rs`), `error.rs`; `meilisearch-types` (settings, error codes), the route and analytics in `meilisearch`, and the settings literals of `dump` and `index-scheduler`.

**Why**

The smallest index that LIRA could build for TREC-COVID before this change used `proximityPrecision: byAttribute`, prefix search off, `wordPosition` off, typo tolerance off and facet search off: 481 MB and 3.3 s of indexing on 2026-12-13, against 1,555 MB and 15.0 s with the defaults. Without the documents (357 MB), the largest database left was `word-field-id-docids` (62 MB, more than `word-docids`), kept for `byAttribute`. An index ranked by the words alone reads neither the word pairs nor the words by attribute.

**Result**

Measured on 2026-12-13 on a MacBook (Apple silicon, 12 cores), local and indicative only: other sessions were building and testing on the machine (load average 3.6 to 6.6 during the runs). One release binary of this branch. TREC-COVID from IRBench (171,331 documents), sent in one request to an empty index after its settings; one index per database and per run; three alternated rounds. Indexing time is the duration of the document task. Database sizes are pages times 4 KiB from `zerodb-tools stat`. "Minimal" is the setting set of the Why section; every variant except "default" starts from it.

| | Default | Minimal | Minimal, `rankingRules: ["words"]` | Minimal, `none`, `whenNeeded`, `["words"]` | Minimal, `none`, `whenNeeded`, default rules |
|---|---|---|---|---|---|
| Indexing, three runs (median) | 15.16, 15.47, 15.64 s (15.47 s) | 3.56, 3.58, 3.61 s (3.58 s) | 3.56, 3.58, 4.23 s (3.58 s) | 2.80, 2.81, 2.81 s (2.81 s) | 3.48, 3.59, 4.17 s (3.59 s) |
| Index file, median | 1,556.1 MB | 481.8 MB | 481.7 MB | 430.8 MB | 487.9 MB |
| `documents`, three runs | 353 to 355 MB | 354 to 371 MB | 357 to 374 MB | 360 to 391 MB | 357 to 373 MB |
| Everything but `documents` | 1,202 MB | 124.5 MB | 124.2 MB | 61.9 MB | 124.3 MB |
| `word-field-id-docids` | 62.4 MB | 62.5 MB | 62.3 MB | none | 62.3 MB |
| Search, mean, two rounds | 1.16, 1.15 ms | 0.86, 0.89 ms | 0.79, 0.79 ms | 0.34, 0.35 ms | 0.37, 0.43 ms |
| Search, p95, two rounds | 2.55, 2.41 ms | 1.41, 1.44 ms | 1.22, 1.23 ms | 0.45, 0.48 ms | 0.58, 0.65 ms |
| nDCG@10 (100 queries) | 0.3166 | 0.2021 | 0.1895 | 0.1910 | 0.1962 |

- **Against the minimal index ranked by the words, the same ranking without proximity and without the words by attribute** indexes 22% faster (3.58 → 2.81 s), and everything but the documents is half its size (124.2 → 61.9 MB, `word-field-id-docids` gone). The index file is 10.6% smaller at the median (481.7 → 430.8 MB); the size of `documents` varies by up to 37 MB from run to run with the same settings, because the documents reach the writer in no fixed order, and hides part of the gain in a single run.
- Search, 100 queries with 10 hits and only `id` retrieved, measured by the client over local HTTP, one warm-up pass then five passes; `processingTimeMs` rounds to 0 or 1 ms and is not used. With the words rule alone, the mean is 0.79 → 0.34 ms. The only search work that differs between these two indexes is split words, which `byAttribute` computes from the words by attribute and `none` does not compute.
- **Same results where they should be:** with `rankingRules: ["words"]`, the first 100 hits of the 200 responses (100 queries, `matchingStrategy` `last` and `all`), compared between the minimal index and the `none` + `whenNeeded` index: 84 identical; 60 with the same documents and scores, ordered differently inside a score; 56 that differ only by documents the minimal index ranked higher although they lack one of the query words. These are split words: `byAttribute` matches "causes" as "cause s" in any document with "cause" and a token "s" in the same attribute. No response has a document that ranks higher without split words. nDCG@10 is 0.1895 and 0.1910.
- With the default ranking rules, `none` + `whenNeeded` keeps the words by attribute (the `attributeRank` and `exactness` rules read them): same size and indexing time as the minimal index. It ranks without the proximity rule: nDCG@10 0.2021 → 0.1962.
- Settings changes on the `none` + `whenNeeded` index ranked by the words: the default ranking rules build `word-field-id-docids` in 3.74 s, with the 463,079 entries of the minimal index; `["words"]` again clears it in 0.02 s; `proximityPrecision: byWord` builds the word pairs in 18.0 s, and `none` clears them in 0.32 s.
- Tests: milli `search::new::tests::proximity_none` (ranking as without the proximity rule, phrases, split and concatenated words, settings changes to and from `none` against an index built with each precision) and `search::new::tests::word_attribute_index` (which rules and settings build the databases, same results without them through additions, updates and deletions, settings changes that build and clear them, compared entry by entry with an index that always builds them, word prefixes included, and `attributesToSearchOn`). An HTTP integration test covers the settings, the route, the errors and the searches. milli: 336 unit tests and 92 `tests/` pass; meilisearch `tests/integration.rs`: 1,062 pass under nextest; index-scheduler, dump and meilisearch-types pass. Clippy passes on both editions.

**Limits**

- **Ranking by the words alone costs relevance on TREC-COVID** (nDCG@10 0.3166 with the default settings, 0.19 with this index). The settings are for uses where the order of the hits matters little, or where the ranking comes from elsewhere (sort, a vector store, a reranker).
- Without proximity, phrases of two words or more are refused and split words are not matched.
- With `whenNeeded`, `attributesToSearchOn` is refused unless it lists all the searchable attributes. A dashboard that restricts searches to one attribute needs `always`.
- `field-id-word-count-docids` (0.8 MB here), read only by the `exactness` rule, is still built.
- Updates, deletions and dumps of these indexes are covered by tests, not measured. One dataset, one machine, and the machine was not idle. Search latency is sequential, not a load test.

## 16. Word positions only for the rules that read them: `wordPosition.index: whenNeeded`

Merged on 2026-12-14 in [#63](https://github.com/qdequele/LIRA/pull/63). An index setting, opt-in: the default stays `always`. The entry of `CHANGES.md`:

> **`wordPosition.index: whenNeeded`: word positions only for the rules that read them** (`CHANGES.md`, section 23)

**What**

- **A field `index` in the `wordPosition` setting: `{"enabled": true, "index": "always" | "whenNeeded"}`.** With `whenNeeded`, the index builds `word_position_docids` and `word_prefix_position_docids` only when its ranking rules contain `attribute`, `wordPosition` or `exactness` (`crates/milli/src/word_position_enabled.rs`). These are the only readers of the two databases: the position ranking rule (`search/new/ranking_rule_graph/position`, through `db_cache.rs` and `resolve_query_graph.rs`), which `attribute` and `wordPosition` add, and the exact attribute rule (`search/new/exact_attribute.rs`), which `exactness` adds. `attributeRank`, `attributesToSearchOn`, `stemming.disableOnAttributes`, filters, facets and highlighting do not read them. `enabled: false` still builds nothing, whatever the mode.
  - Searches give the same results with and without the mode: without these rules no search reads the databases, and with them the databases are built.
  - A settings change that makes them needed (a rule added, `enabled` set back to `true`, the mode set to `always`) builds them from the documents, then the prefix database from the prefix FST. One that makes them unneeded clears both, without reading the documents.
  - **A field of `wordPosition` rather than a new value of `wordAttributeIndex`.** One setting per optimization, so that each is measured alone; `wordAttributeIndex: whenNeeded` keeps the meaning measured in entry 22. A field rather than a new top-level setting, because `wordPosition` already governs exactly these two databases: the field reuses its route (`PATCH /indexes/{index_uid}/settings/word-position`) and its error code (`invalid_settings_word_position`).
  - Stored in the `wordPosition` value of the main database, without the field when it is `always`, and read as `always` when the field is absent: no migration. `GET /settings` shows `index` only when it is `whenNeeded`, so the settings of an index that does not use it read as in Meilisearch.
- **Fix: the word prefixes are rebuilt when the positions are.** On a settings change the indexer does not record which words each database changed, and the prefix pass saw no change: setting `wordPosition.enabled` back to `true` built `word_position_docids` again but left `word_prefix_position_docids` empty. The prefix database is now computed from the prefix FST whenever the positions are built by a settings change, as #62 does for the words by attribute.
- Files changed: `crates/milli/src/word_position_enabled.rs`, `update/settings.rs`, the word extractors in `update/new/extract/searchable/`, `update/new/indexer/mod.rs` and `post_processing/mod.rs`; `meilisearch-types` (settings, error message) and the analytics in `meilisearch`.

**Why**

`word_position_docids` and `word_prefix_position_docids` are built whenever `wordPosition.enabled` is `true`, its default, even when no ranking rule reads them. On TREC-COVID with the default settings they weigh 115 MB and 84 MB of a 1,555 MB index (measured on 2026-12-13 with `zerodb-tools stat`). An index ranked by `["words", "typo", "proximity", "sort"]`, or by `attributeRank` without `wordPosition`, pays for them without using them.

**Result**

Measured on 2026-12-14 on a MacBook (Apple silicon, 12 cores), local and indicative only: other sessions were building and testing on the machine (load average 10 to 32 during the runs). One release binary of this branch. TREC-COVID from IRBench (171,331 documents), sent in one request to an empty index after its settings; one index per database and per run; five alternated rounds. Indexing time is the duration of the document task. Database sizes are pages times 4 KiB from `zerodb-tools stat`. "Without positions" is `rankingRules: ["words", "typo", "proximity", "sort"]`; every other setting is the default.

| | Default rules, `always` | Default rules, `whenNeeded` | Without positions, `always` | Without positions, `whenNeeded` |
|---|---|---|---|---|
| Indexing, five runs (median) | 19.16, 20.10, 21.81, 25.03, 34.55 s (21.81 s) | 15.82, 17.01, 19.22, 19.26, 40.62 s (19.22 s) | 16.71, 16.78, 17.40, 18.28, 20.81 s (17.40 s) | 14.57, 15.89, 16.11, 17.76, 18.04 s (16.11 s) |
| Index file, median | 1,558.9 MB | 1,558.4 MB | 1,560.7 MB | 1,365.5 MB |
| Everything but `documents`, median | 1,201.9 MB | 1,201.2 MB | 1,202.2 MB | 1,003.9 MB |
| `word-position-docids` | 114.0 to 114.7 MB | 114.2 to 114.6 MB | 114.2 to 114.4 MB | none |
| `word-prefix-position-docids` | 83.6 to 83.8 MB | 83.6 to 83.8 MB | 83.6 to 83.8 MB | none |
| Search, mean (p95) | 1.55 ms (3.31 ms) | 2.04 ms (4.68 ms) | 1.23 ms (2.20 ms) | 0.97 ms (1.69 ms) |
| nDCG@10 (100 queries) | 0.3166 | 0.3166 | 0.2845 | 0.2845 |

- **With ranking rules that do not read the positions, the index is 195 MB smaller** (1,560.7 → 1,365.5 MB at the median, −12.5%; everything but the documents 1,202.2 → 1,003.9 MB, −16.5%). Both databases are absent in all five runs.
- **With the default ranking rules nothing changes**: `wordPosition` and `exactness` read the positions, and both modes build the same databases.
- **Indexing time: no conclusion.** Without the positions the median is 17.40 → 16.11 s, faster in four of the five paired rounds; but the two default variants, which do the same work, differ by 12% at the median (21.81 and 19.22 s) and by up to 25 s within a variant. The gain is smaller than the noise of this machine during the runs.
- **Same results:** for each pair, the first 100 hits and their ranking scores of the 200 responses (100 queries, `matchingStrategy` `last` and `all`) are identical: 200 of 200. Search latency, 100 queries with 10 hits and only `id` retrieved, measured by the client over local HTTP, one warm-up pass then five passes: no search reads these databases when they are skipped, so no change is expected; the differences in the table are noise (the two default variants serve the same index and differ by 31%).
- **Adding the rules back** (the default ranking rules on the index without positions in `whenNeeded`) builds the two databases in 8.00, 5.48 and 5.60 s (three copies of the same index), with the entries of the `always` index: 1,011,530 positions and 40,627 prefix positions. Removing them again clears both in 0.026 to 0.028 s. With `always`, these rule changes build nothing: the databases are already there.
- Tests: milli `search::new::tests::word_position_index` (which rules build the databases, `enabled: false`, same results through additions, updates and deletions, settings changes that build and clear them compared entry by entry with an index that always builds them, word prefixes included, `enabled` set back to `true` in both modes, and the stored value). The prefix fix is checked by the last two: with the prefix rebuild removed, both fail with an empty `word_prefix_position_docids`. An HTTP integration test covers the settings, the route, the error and the searches.

**Limits**

- The gain is only for indexes whose ranking rules contain none of `attribute`, `wordPosition` and `exactness`. Meilisearch's default rules contain two of them.
- Adding one of these rules back to an index of this kind rebuilds the positions from the documents: a few seconds on TREC-COVID, where `always` costs nothing.
- Indexing time and search latency were not measured on an idle machine. One dataset, one machine. Updates, deletions and dumps of these indexes are covered by tests, not measured.

## 17. Reuse unchanged dictionaries during document updates

> **Reuse unchanged dictionaries during document updates** (`CHANGES.md`, section 26)

Measured on 2026-12-18 with `9255c5eec` based on `cd392a58c`. [PR #66](https://github.com/qdequele/LIRA/pull/66) also includes the follow-up changes in sections 27–29.

**What**

- Document batches reuse word, stem and prefix dictionaries if no word enters or leaves the vocabulary. The indexer still updates prefix postings when a word moves between documents, exact attributes, fields or positions.
- Both facet merge paths pass along the string values gaining their first or losing their last document. A count change still updates bitmaps and facet levels. Up to 1,000 key changes go directly to the facet search builder. Above that bound, the indexer compares old and new values only in affected fields.
- Changing the spellings under one normalized key updates its list of spellings without rebuilding the field's dictionary. Removing the last spelling deletes the key. Settings changes keep full post-processing. The storage format and API are unchanged.

**Why**

Replacing one document used to rebuild the word finite-state transducer (FST) and compare every searchable facet value. For the large existing-word title edit below, the baseline batch traces attributed 49.25 ms to the word FST and 10.72 ms to facet search. Both steps disappeared for this edit. When a single value in the small facet changed beside the large one, facet search took 10.91 → 0.35 ms. A spelling-only change in the large facet took 50.04 → 0.19 ms in that step.

The old facet builder checked for an empty set after encoding it. The JSON representation `[]` is two bytes long, so the dictionary retained obsolete keys. A regression test follows `cafe` and `café` through removal and re-addition, checking the FST and the stored spellings.

**Result**

We compared locked release builds of `cd392a58c` and the local branch with both changes, using Rust 1.100.1. The client and server shared a 12-core Apple Silicon Mac with 32 GiB of RAM and macOS 27.3. We used four indexing threads and alternated build order across four pairs. Each fresh process created two indexes, each with 400,000 background documents and four controls. One-minute host load samples ranged from 3.44 to 5.21. Only `title` was searchable. `tag` and `group` were filterable. The large case used 400,000 distinct background titles and tags. The control used 64 of each. Each scenario had one warm-up and 12 measured one-document replacements per process. Cases were shuffled with a fixed seed.

Each time is the median of four per-process medians in milliseconds. Both timers start before the HTTP write. The client polled search with 2 ms pauses until the exact new document, including its revision, appeared. It then polled the task until success. Both measurements include polling delay.

| Change | First correct hit, main → branch | Observed task success, main → branch |
|---|---:|---:|
| Existing-word title, 64-value control | 25.5 → 23.7 | 41.0 → 38.9 |
| Existing-word title, large case | 85.4 → 25.4 | 101.1 → 41.3 |
| Metadata only | 82.3 → 20.8 | 98.2 → 35.7 |
| Move between two existing tags | 83.7 → 22.1 | 99.4 → 37.8 |
| Replace a distinct value in the small facet | 82.6 → 21.9 | 97.9 → 37.7 |
| Change only the spelling of a tag | 123.4 → 21.9 | 138.7 → 37.7 |
| Replace a distinct value in the large facet | 124.3 → 69.9 | 140.2 → 84.2 |
| Introduce a new word | 85.6 → 84.9 | 100.8 → 99.9 |

Time to the first correct hit fell 70.0–70.7% in all four pairs for existing-word title edits in the large case. The large import took 1,505 → 1,495 ms and the control import 657 → 661 ms. Initial import times changed by less than 1% in both comparisons. Replacing a word with a new one still required a dictionary rebuild.

**Larger batches.** Six alternating pairs used identical request bytes for a 400,000-document import, two replacements of every tenth document and a deletion of those same 40,000 documents. First the revisions changed, then the titles rotated among those documents. The client timed each write through observed task success and then ran 128 searches. Hits, scores, estimated totals and requested facet counts matched for every stage.

| Batch | Task success, ms, main → branch | Search p95 after success, ms |
|---|---:|---:|
| Initial import | 1,549.7 → 1,532.7 | 0.320 → 0.309 |
| Update metadata | 178.4 → 113.3 | 0.260 → 0.246 |
| Exchange titles | 274.8 → 217.3 | 0.267 → 0.265 |
| Delete documents | 491.9 → 490.9 | 0.275 → 0.261 |

A separate four-pair comparison isolated the facet change. Both builds reused the word dictionary and used the corrected queue with random handoffs. Passing individual keys to the builder and skipping spelling-only FST rebuilds, compared with scanning each affected field, brought first-hit time from 74.7 to 21.8 ms for a spelling change and from 76.1 to 69.0 ms for a distinct-value change in the large facet. Each process measured eight edits of each kind.

**Movies.** Four alternating pairs used the movies asset and the eight queries from `workloads/search/movies.json` and `workloads/search/filterable-movies.json`. The 31,968 rows contain 31,944 distinct IDs. Each process measured 12 edits of each kind. First correct hits took 34.4 → 22.8 ms for a title change, 31.5 → 19.0 ms for a revision and 31.6 → 18.9 ms for a genre change. Search p95 was 0.84 → 0.82 ms before the edits and 1.08 → 1.32 ms immediately after successful tasks, with 288 queries in each group. All returned hits and estimated totals matched.

**Reading during updates.** Four alternating pairs at each rate used four readers and a writer on one index with 400,000 distinct background titles and two controls. For four seconds, the writer replaced five titles per second using existing words. Readers cycled through 64 exact and prefix queries with a numeric filter and facets. The filter excluded both control documents. Each process checked 3,200 or 12,800 responses against warmed results and separately polled for all 20 updated revisions. The last two columns include delays in starting each scheduled request.

| Reads/s | Hit p50, main → branch | Task p50 | Search p50 | Search p95 | Search p99 | Scheduled p95 | Scheduled p99 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 800 | 92.0 → 30.6 | 107.3 → 46.4 | 0.47 → 0.75 | 0.94 → 1.59 | 1.14 → 1.83 | 2.68 → 2.96 | 3.05 → 3.50 |
| 3,200 | 87.0 → 24.8 | 102.0 → 40.0 | 0.39 → 0.37 | 0.80 → 0.76 | 0.93 → 0.90 | 1.05 → 1.04 | 1.27 → 1.74 |

At 800 reads/s, search p95 rose in all four pairs, with a 0.65 ms difference between the two medians. At 3,200 reads/s the client call itself was slightly faster at p95. Scheduled p99 varied more. It rose from 1.27 to 1.74 ms at 3,200 reads/s, including two branch runs above 2 ms.

A separate four-pair diagnostic at 800 reads/s used `showPerformanceDetails` for 1,600 queries per phase. During existing-word edits, p95 time in the queue fell from 17.3 to 2.7 microseconds while the server's `process` step rose from 0.76 to 1.26 ms. With no writes before that phase, the same step took 1.40 → 1.39 ms. With edits that introduced words it took 0.74 → 0.77 ms.

To check the effect of polling, another four alternating pairs at 800 reads/s deferred all visibility and task checks until each four-second phase ended. Search p95 was 1.73 → 1.76 ms before writes, 0.95 → 1.62 ms during existing-word edits, 1.77 → 1.83 ms after them and 0.94 → 0.96 ms during new-word edits. Both builds were faster during edits than during the read-only phases. The gap for existing-word edits persisted without polling. Its cause is unresolved.

**Correctness.** A separate differential test compared 1,816 search and facet outputs at 94 states against `main`, using default and ordered writes and switching binaries across two restarts. It covered empty indexes, additions, replacements, partial updates, deletions, stemming, localization, spelling collisions, both sides of the facet scan and stored-prefix thresholds and toggling prefix and facet search. All sampled outputs matched. The prefix regression compares all four derived posting tables with recomputation from their sources. A second test compares the facet dictionaries and spelling sets byte for byte with a rebuild after a 600-document change and a single replacement, using both write orders.

```sh
python3 workloads/benchmark_incremental.py ./main ./candidate --mode updates --pairs 4 --rows 400000 --rounds 12
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 4 --read-rate 800
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 4 --read-rate 3200
```

**Limits**

New words still require a dictionary rebuild. A change to the set of normalized facet keys still rebuilds the affected field's FST. Old empty entries are not removed retroactively. A merge bucket can copy up to 1,000 changed facet keys before switching to a list of fields. Removing a document from a stored prefix can still require scanning all words with that prefix. The measurements use one Mac. Gains depend on cardinality and on how often batches change the vocabulary and facet keys.

## 18. Assign document IDs only when needed and buffer small prefix updates

> **Assign document IDs only when needed and buffer small prefix updates** (`CHANGES.md`, section 29)

Measured on 2026-12-18 with `b2c97f169` based on `cd392a58c`. See [PR #66](https://github.com/qdequele/LIRA/pull/66).

**What**

A replacement batch creates an iterator of unused internal IDs only when it encounters a missing document. If every ID up to the maximum is present, the next ID follows that maximum. Otherwise the iterator finds holes with a bitmap range operation and returns them first.

For a small document batch that leaves the dictionary unchanged, retain the old and new document IDs for each affected word, exact word, field and position. Apply the difference to the corresponding prefix postings. Include words that the document kept. For example, removing *airport* must keep the document in the *air* results if *airline* is still present.

Only batches of at most 128 documents qualify. If any of the four databases would require more than 128 individual additions and removals, the indexer discards the partial lists and uses the existing prefix updater. That path now skips empty work lists, uses at most one worker per affected prefix and buffers up to 64 KiB per worker before spilling to disk.

**Why**

Even a single replacement used to construct the full set of possible IDs below the last ID, then subtract all existing documents. An index with no holes paid for a large temporary bitmap that supplied no IDs. Small prefix updates also allocated files for workers without any prefixes to process.

**Result**

Two rounds of the three release builds in section 27, with 12 timed replacements of each kind per process after warm-up. Each run uses 400,000 background documents plus controls. The success column includes a task status check after the correct search result. Both columns give **main → previous patch → revision** in milliseconds.

| Edit | First hit p50 | Success observed p50 |
| --- | ---: | ---: |
| Title, 64 background terms | 22.2 → 22.2 → 26.1 | 37.3 → 37.9 → 46.0 |
| Title, existing words | 86.6 → 23.2 → 19.6 | 102.2 → 39.1 → 34.0 |
| Metadata only | 84.0 → 19.6 → 17.2 | 99.8 → 34.5 → 33.0 |
| Facet count only | 84.6 → 19.9 → 19.6 | 100.3 → 35.3 → 34.4 |
| New key on a small facet | 84.3 → 20.0 → 19.4 | 100.3 → 35.9 → 35.2 |
| New key on a large facet | 128.6 → 63.8 → 60.9 | 143.0 → 78.6 → 76.4 |
| Spelling only | 126.4 → 19.8 → 19.7 | 141.5 → 35.8 → 35.4 |
| New word | 87.1 → 76.2 → 73.5 | 102.7 → 90.9 → 88.7 |

For an existing-word title replacement, the batch traces showed 1.373 → 1.333 → 0.015 ms assigning IDs and 53.215 → 2.583 → 0.093 ms processing word dictionaries and prefix postings. With 800 scheduled reads/s the first correct hit took 87.9 → 28.7 → 23.6 ms in the original test and 160.3 → 31.3 → 22.6 ms at 1.1 million background documents. The 64-term control showed no reliable gain. The revision measured 19.4 and 32.7 ms in its two runs, beating main once and trailing it once. These numbers include polling. They do not establish a general slowdown on low-cardinality data.

Two further tests used six alternating pairs of **main → revision**. For 40,000-document batches, time through task success was 190.2 → 114.1 ms for metadata, 299.8 → 232.2 ms for a title rotation and 533.6 → 522.9 ms for deletion. Search p95 after the metadata batch was 0.241 → 0.163 ms.

The Movies input had 31,968 rows and 31,944 unique IDs. Title edits reached the first correct search result in 32.7 → 19.8 ms, metadata in 30.8 → 17.1 ms and genre edits in 31.0 → 17.8 ms. Each process issued 288 queries before editing and 288 immediately after successful edit tasks. HTTP p95 was 0.874 → 0.603 ms before edits and 0.929 → 0.668 ms immediately afterward. The revision had lower p95 than main both before and after updates in all six pairs. The first query after an edit measured 1.004 → 0.709 ms at p95. Within the revision there was still a 0.065 ms rise from the pre-edit p95 to the full post-edit p95.

**Limits**

The comparison includes the search changes and the dictionary work in sections 25 and 26. The batch traces help distinguish ID assignment from the end-to-end effects. A batch that changes the vocabulary still needs to update the word dictionary. Large prefix updates still use temporary files. The prefix lists are bounded per merge bucket and again after the merge. A settings change always uses the existing prefix updater.

## 19. Retire the experimental positional proximity mode

### What

Removed `proximityPrecision: byPosition` from the API, indexer and search engine. On first open, LIRA rebuilds word pairs for indexes that used this mode, switches them to `byWord` and removes the obsolete database. Existing `none` settings retain their meaning.

### Why

The December 5, 2026 measurements showed 8–15× slower search despite faster imports and a smaller index. The [wiki preserves the original measurements and method](#2-byposition-proximity-precision).

### Result

On 2026-12-19, the local macOS debug build passed 371 milli unit tests (3 ignored) with `cargo test --locked -p milli --lib` and 11 HTTP integration tests filtered by `settings::proximity_settings` and `settings::word_attribute_index`. The migration test covers all four old enum values, repeats the migration and checks phrase search after rebuilding. The HTTP test checks rejection of new requests and compatibility with stored JSON settings. The generated OpenAPI enum contains only `byWord`, `byAttribute` and `none`.

### Limits

Rebuilding pairs on first open takes time and additional disk space. Back up the database before upgrading. Historical tasks and dumps decode the retired setting as `byWord`. New API requests must use a supported value.

## 20. Test the import optimizations on a changing product catalog

Local verification on 2026-12-19 of the options in `CHANGES.md` sections 13–15, 18, 19 and 24. No defaults changed.

### What

Compare five configurations of a single release binary. The four options in the proposed bulk import combination are `--experimental-parallel-cache-freeze`, `--experimental-word-pair-ids`, `--experimental-ordered-index-writes` and `--experimental-writer-leaf-finger`.

### Why

The server runs in `CHANGES.md` sections 18 and 19 timed imports into empty indexes. This check also compares results after partial edits, replacements, deletions and reinsertion with stemming enabled.

### Result

Measured on 2026-12-19 on a shared 12-core Apple Silicon Mac with 32 GiB of RAM. Local LIRA based on `41077f6b5` with the positional proximity removal, before the search optimization in `CHANGES.md` section 31. Release build with `--no-default-features`, four indexing threads. Each run started with an empty index. The two WANDS requests contained 21,497 documents each. Searchable fields in order were name, product class, category, features and description. Product class and two count fields were filterable. Both counts were sortable.

Each run then partially edited 1,000 products, replaced 400, deleted 300 and reinserted those 300. After import and each of the four subsequent stages, compare the complete ordered sequence from document fetches and the results of 101 searches including filters, facets, sorting and scores. Compare canonical JSON after excluding the request ID and processing time. All 13 runs agreed at each stage. The five stages contained 42,994, 42,994, 42,994, 42,694 and 42,994 products respectively.

Medians of the server-reported task durations in seconds. Import is the sum of the two import tasks per run. File size is the total length of the index data files after import in decimal MB.

| Configuration | Runs | Import (range) | Partial edit | Replace | Delete | Reinsert | File MB |
|---|---:|---:|---:|---:|---:|---:|---:|
| All options off | 3 | 4.05 (3.79–7.35) | 0.259 | 0.138 | 0.368 | 0.369 | 517.5 |
| Three options (omit word-pair IDs) | 2 | 3.68 (3.36–3.99) | 0.288 | 0.154 | 0.376 | 0.355 | 478.8 |
| Four options | 3 | 3.20 (3.18–4.47) | 0.245 | 0.131 | 0.349 | 0.317 | 478.8 |
| Four plus ordered document writes | 3 | 4.10 (3.15–4.14) | 0.310 | 0.161 | 0.373 | 0.371 | 464.5 |
| Four plus numeric cache keys | 2 | 3.57 (3.08–4.06) | 0.259 | 0.126 | 0.357 | 0.389 | 479.1 |

### Limits

One host, one dataset, two or three runs per configuration and varying background load, including compilation during the first series. The import times overlap. These measurements exercise the combination. They cannot establish an isolated speedup for a particular flag. The test compares API results across configurations. It does not test recovery after a crash, measure peak memory or establish that a cache spilled in each run.

## 21. Check document metadata and task completion

### What

Exercise local HTTP writes, document retrieval, keyword search and the experimental task stream on temporary indexes on 2026-12-19. Use synthetic documents on the development build based on `41077f6b5` with the positional proximity removal.

### Why

An index has timestamps and writes return task IDs. Check which of these properties exist on the documents themselves and when a client can observe a change.

### Result

- A write without the configured primary key failed with `missing_document_id`. With no primary key and no candidate field, it failed with `index_primary_key_no_candidate_found`.
- On a release build, inserting three documents left the first without dates and preserved the two pairs of supplied numeric timestamps. A partial update kept the old dates and a replacement that omitted them removed them. Filtering and sorting on supplied dates worked after configuring those fields.
- On a debug build, a partial stock update returned HTTP 202. On the same server, stock was 4 before the request and 7 when checked after the task succeeded.
- On a release build, a client opened `GET /tasks/stream?uids=2&statuses=succeeded` after enabling task streaming. It then submitted two document writes in order. The stream returned successful events for both tasks 1 and 2, including one outside the requested UID filter.

### Limits

These are single-server observations. They cover neither concurrent overwrites nor replica lag, reconnects or authorization boundaries. No new HTTP option was added.

## 22. Measure small writes with automatic batching and concurrent index batches

Local verification of the existing scheduler. No change to scheduling or defaults.

### What

Measure how quickly a keyword search can find new documents. Vary the number of documents in one HTTP request on a single index. Separately, vary the maximum number of index batches running at once across 20 indexes.

### Why

The scheduler can combine enqueued tasks. It still accepts each request separately. The earlier 20-index experiment in section 8 timed document lookup by ID. Here the client checks a full-text query and verifies the returned IDs.

### Result

Measured on 2026-12-19 on a shared 12-core Apple Silicon Mac with 32 GiB of RAM, using the release control from [the search test](Tests-Search-and-relevance#9-reuse-full-term-matches-for-stemming-and-frequency-ranking) and four indexing threads. Each run started a fresh local server. Each index began with 1,000 WANDS products, keeping ID, name, product class and description. Each new document had a unique ID and the same new marker word in its name. An independent client repeatedly searched for the completed word, requesting IDs. At the end, verify the expected IDs and document count per index and a successful task for every write.

**One index.** One client sent the same 100 new documents, waiting for the HTTP acknowledgment of each request before the next. Search polling targeted one request per 10 ms. Times start at the beginning of the first write. Each row gives the median of three runs in rotated order. The batch count is the number of different batch IDs in the write tasks.

| Requests × documents | Index batches in each run | All requests accepted | First hit | All 100 found |
|---|---:|---:|---:|---:|
| 100 × 1 | 21 | 1,437.7 ms | 41.4 ms | 1,476.3 ms |
| 10 × 10 | 3 | 129.1 ms | 44.4 ms | 161.6 ms |
| 1 × 100 | 1 | 8.6 ms | 30.3 ms | 30.3 ms |

**Twenty indexes.** Each run sent five waves of 20 individual requests, one per index per wave. Waves were scheduled 100 ms apart. A writer waited for each acknowledgment before its next request, so late waves could start late. One writer visited stores in sequence. The second test used one writer per store. The reader visited all 20 indexes in order, starting a new pass no sooner than 10 ms after the previous start. Times start at the actual start of each individual write. Each row pools 300 writes from three runs in rotated order.

| Writers | Batch limit | Batches per run | Median acknowledgment | Median first hit | p95 first hit |
|---:|---:|---|---:|---:|---:|
| 1 | 1 | 40, 40, 40 | 12.1 ms | 554.3 ms | 1,056.8 ms |
| 1 | 4 | 75, 68, 66 | 16.0 ms | 393.1 ms | 723.3 ms |
| 1 | 20 | 96, 94, 94 | 16.1 ms | 392.6 ms | 774.2 ms |
| 20 | 1 | 22, 22, 21 | 160.7 ms | 896.6 ms | 1,313.5 ms |
| 20 | 4 | 24, 24, 25 | 172.9 ms | 854.4 ms | 1,297.8 ms |
| 20 | 20 | 40, 31, 23 | 176.0 ms | 821.9 ms | 1,285.6 ms |

All 900 single-index additions and 1,800 multi-index additions across 27 runs were found. Every write task succeeded. With one writer across 20 indexes, going from one batch to four reduced median time to the first observed hit by 29%. With 20 writers the corresponding reduction was 4.7%.

### Limits

Observed search times include polling and contention with the reader. A pass over 20 stores took up to 117 ms. Small differences between limits are inconclusive. The tests used tiny additions and short bursts. They did not exercise cancellations, long backlogs, larger indexes, memory limits or crashes. The comparison with a single request assumes all 100 documents are available immediately. It does not measure a timed buffer or isolate the cost of file creation, durability or HTTP.

## 23. FiQA import memory and throughput

**What**

Measure import memory and time on 57,638 FiQA documents with the two engines in [the keyword comparison](Tests-Search-and-relevance#13-irbench-with-independently-tuned-keyword-search).

**Why**

The main run showed a higher peak RSS for LIRA during import. Separate anonymous and file-backed resident memory and vary the indexing budget, worker count and experimental options.

**Result**

On 2026-12-23, on the same c7i.4xlarge, three runs per configuration started from an empty index. Both engines used the same English stop words and frequency matching. Each import used batches of up to 20,000 documents. Time runs from the first enqueue to the last task finishing. Read Linux process status every 20 ms during indexing. Each column gives the median of three samples, taking the anonymous and file components at the time of each run's highest sampled RSS.

| Engine | Options | Seconds | Peak RSS (MiB) | Anonymous (MiB) | File (MiB) |
|---|---|---:|---:|---:|---:|
| lira | fast | 5.14 | 2603 | 2469 | 134 |
| lira | fast16 | 4.99 | 2588 | 2455 | 133 |
| lira | fast16_4GiB | 5.03 | 2574 | 2441 | 133 |
| lira | fast4GiB | 4.97 | 1509 | 1376 | 133 |
| lira | memory4 | 7.27 | 1607 | 1445 | 163 |
| lira | standard | 7.37 | 2637 | 2476 | 161 |
| lira | threads16 | 7.25 | 2667 | 2506 | 161 |
| lira | threads4 | 8.47 | 2492 | 2334 | 160 |
| meili | memory4 | 7.34 | 1087 | 926 | 160 |
| meili | standard | 7.35 | 1550 | 1392 | 159 |
| meili | threads16 | 7.30 | 1844 | 1797 | 46 |
| meili | threads16_4GiB | 7.28 | 1900 | 1853 | 46 |
| meili | threads4 | 8.80 | 1181 | 1094 | 88 |

All 39 imports produced identical top-100 rankings on the 648 queries. The largest observed reduction for LIRA came from lowering the indexing memory budget with the default thread count. Its median file-backed component stayed near 160 MiB while anonymous memory fell from 2,476 to 1,445 MiB.

`memory4` and the suffix `4GiB` use `--max-indexing-memory 4GiB`. The thread count is the default unless the name indicates 4 or 16. The fast group uses these options together.

```
--experimental-parallel-cache-freeze --experimental-word-pair-ids --experimental-numeric-cache-keys --experimental-ordered-index-writes --experimental-writer-leaf-finger --experimental-ordered-document-writes
```

**Limits**

One corpus and one machine. Anonymous memory does not identify a particular allocator or code path. These measurements do not separate the six options or establish performance during concurrent searches.

## 24. Split the extraction budget on AWS

**What**

Compare LIRA `adbfd4a3f` with and without the Cargo feature `milli/split-extraction-budget` and Meilisearch 1.60.0 at `94a613c79`. All three builds used release mode, locked dependencies and no default features. To activate the feature, use `cargo build --release --locked -p meilisearch -p milli --bin meilisearch --no-default-features --features milli/split-extraction-budget`.

**Why**

The opt-in change shares a spill threshold between the two caches. Check how it affects resident memory, import time and rankings on Linux.

**Result**

On 2026-12-23 and 2026-12-24 UTC, IRBench lab `906d652` ran on AWS c7i.4xlarge with gp3 in Ireland. ESCI ran on a second instance of the same type with identical binary hashes. Each result is a median of three fresh imports, rotating engine order. Server time spans the first enqueue through the last task completion.

In 60 standalone FiQA imports sampled every 10 ms, the launch defaults gave 2,638 → 1,604 MiB peak RSS and 7.463 → 7.446 s without → with the feature. Anonymous memory at peak fell from 2,478 to 1,441 MiB. Both processes used about 338 MiB one second after completion. With eight indexing threads, 4 GiB indexing budget and the six options in section 23, the same comparison gave 1,509 → 1,011 MiB and 5.090 → 5.114 s.

The 36 full runs used eight threads and a 4 GiB indexing budget for all three binaries. Both LIRA builds enabled the six options in section 23. Search settings followed [the previous comparison](Tests-Search-and-relevance#13-irbench-with-independently-tuned-keyword-search), using the standard 5 and 9 typo thresholds on ESCI. RSS was sampled every 50 ms. Values below are Meilisearch / LIRA / LIRA with split budget.

| Corpus | Peak import RSS (MiB) | Server time (s) | QPS | Test nDCG@10 |
|---|---|---|---|---|
| FiQA | 1,093 / 1,502 / 1,008 | 7.758 / 5.098 / 5.076 | 1,419 / 2,952 / 2,950 | 0.1326 / 0.1326 / 0.1326 |
| SciFact | 759 / 1,199 / 695 | 1.308 / 0.762 / 0.743 | 4,309 / 12,212 / 12,170 | 0.4815 / 0.5029 / 0.5029 |
| NFCorpus | 977 / 1,080 / 673 | 1.151 / 0.693 / 0.647 | 6,386 / 16,202 / 16,212 | 0.2802 / 0.2847 / 0.2847 |
| ESCI | 4,568 / 5,013 / 4,814 | 70.293 / 57.917 / 57.870 | 1,312 / 2,271 / 2,273 | 0.3490 / 0.3530 / 0.3530 |

All 96 ordered top-100 ranking digests matched their respective prior reference. There were no recorded search errors in the latency or throughput runs.

**Limits**

The comparison between the LIRA binaries isolates the feature. Differences from Meilisearch include other configuration and code changes. The 4 GiB setting is an indexing budget, not an RSS ceiling. On ESCI, splitting reduced peak RSS by only 4%. No concurrent updates or vector queries were tested.

### Default feature check

[PR #71](https://github.com/qdequele/LIRA/pull/71) enables the feature by default in `milli`. On 2026-12-24, Cargo feature resolution at `6c0a3b63d` confirmed activation for the community and enterprise servers and for `-p meilisearch --no-default-features`. Building `milli` alone without its default features retains the previous behavior. The local command `cargo test --locked -p milli --lib -- extract_words_and_proximity search::new::tests::proximity` passed all 14 selected tests. The performance measurements above used the explicit feature on `adbfd4a3f`.
