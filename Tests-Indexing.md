# Tests: indexing

| Test | Date | Result | Status |
|---|---|---|---|
| One tokenization for words and proximities | 2026-12-05 | Document import 16.51 → 15.34 s on TREC-COVID (−7%) | Merged, [#13](https://github.com/qdequele/LIRA/pull/13) |
| `byPosition` proximity precision | 2026-12-05 | Import 2.5 times faster, index 25% smaller, search 8 to 15 times slower | Merged, [#14](https://github.com/qdequele/LIRA/pull/14), opt-in |
| Prefix databases after deletions | 2026-12-06 | A bug fixed; the prefix step is 7 to 10 times shorter for 10 new documents; no gain shown on a whole batch | Open, [#16](https://github.com/qdequele/LIRA/pull/16) |
| The legacy indexer is removed | 2026-12-06 | Every suite run passes without it; about 9,100 lines removed. No speed or size measured | Open, [#21](https://github.com/qdequele/LIRA/pull/21) |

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
- The legacy settings indexer (`--experimental-no-edition-2024-for-settings`) does not write the positions: a settings update is refused with `invalid_settings_proximity_precision` when the precision is, or becomes, `byPosition`.
- The positions take 2 bytes per word more than they need, for the binary search. No compression.
- Dump export and import with `byPosition` are not tested.
- Two datasets, one machine, and the machine was not idle. Search latency is a single pass, not a load test.
- Ideas that are not built: keep computed pairs across searches until the next commit; store the pair database only for pairs of frequent words and use the positions for the rest.

## 3. Prefix databases: correct after deletions, updated from the changed words

**Not merged**: proposed in [#16](https://github.com/qdequele/LIRA/pull/16). The entry that pull request adds to `CHANGES.md`:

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

**Not merged**: proposed in [#21](https://github.com/qdequele/LIRA/pull/21). The entry that pull request adds to `CHANGES.md`:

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
