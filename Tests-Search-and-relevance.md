# Tests: search and relevance

| Test | Date | Result |
|---|---|---|
| Meilisearch v1.60.0 baseline in IRBench | 2026-11-06/07 | The reference the relevance changes are compared with |
| `matchingStrategy: frequency` by default | 2026-12-05 | nDCG@10 up on the five datasets, from +0.016 to +0.092 |
| Query-time stemming | 2026-12-05 | nDCG@10 up by 0.0002 to 0.0109; p50 latency up by as much as 37% |
| Search quick wins | 2026-12-05 | Mean latency of a keyword query 3.23 → 1.93 ms on TREC-COVID |
| Search requests on several threads | 2026-12-09 | p90 down 45–60% for facets, multi-search and federated search below saturation; highest rate served unchanged |
| Search concurrency and permit handoffs | 2026-12-18 | With 24 clients, single-search p95 was 4.72 → 4.73 ms at 48 slots. For 16-query multi-search it was 15.24 → 7.18 ms at 24 clients and 12 slots, but 30.14 → 46.35 ms at 72 clients and 48 slots. A separate 72-client test at 12 slots measured 21.19 ms on the branch |
| Search latency during incremental indexing | 2026-12-18 | 800 reads/s and five edits/s over 12 s. Search p95 was 0.879 → 1.229 → 0.811 ms on main, the first patch and the revision. First correct hit was 88.7 → 27.6 → 21.8 ms. Four-second p95 still exceeded main by 0.127 ms. |
| Local multi-search under contention | 2026-12-18 | 16 queries per batch, 72 clients and 48 slots. Main → first patch → revision gave p95 of 31.67 → 44.92 → 17.01 ms and 3,506 → 3,599 → 5,566 requests/s. |
| Reuse full term matches for stemming and frequency ranking | 2026-12-19 | Median latency with stemming fell 11.5% on WANDS and 7.7% on CQADupStack. All 12,124 additional response comparisons agreed. Local change, pending merge. |
| Distinct products, facets and word forms | 2026-12-19 | Correct product prices in 32 of 32 cases, every eligible shop listed in 24. |
| Product code filters with many distinct values | 2026-12-19 | 2,048 timed searches returned the expected IDs. With 500,000 codes, median prefix 157 µs and substring 7,765 µs. |
| Pinning with distinct groups | 2026-12-19 | Both normally skipped tests failed when selected. The local and federated cases included duplicate groups. |
| IRBench keyword tuning | 2026-12-23 | Across four corpora, LIRA served 1.74 to 2.80 times the throughput of Meilisearch with independently tuned settings. |
| [Irregular word forms](#14-irregular-word-forms) | 2026-12-23 | Variant generation cost +0.97% on WANDS and +1.07% on CQADupStack. |
| [Where BM25F enters the ranking](#15-where-bm25f-enters-the-ranking) | 2026-12-23 | Mean nDCG@10 was 0.3193 for LIRA, 0.3200 with a final tie-break, 0.3726 after reranking 100 hits and 0.4195 for full-corpus BM25F. |
| [Candidate selection and grading](#16-candidate-selection-and-grading) | 2026-12-23/24 | Of 878 relevant pairs in the BM25F top 10 missing from the LIRA top 100, 648 remained absent in a restricted search. |
| [Typo contributions in the first model](#17-typo-contributions-in-the-first-model) | 2026-12-24 | On 235 WANDS typos, mean nDCG@10 rose from 0.6191 to 0.6676. Positive first hits fell from 182 to 181. |
| [Three components of relevance](#18-three-components-of-relevance) | 2026-12-24 | Adding the semantic component increased nDCG@10 by 0.0184 and 0.0207 on two sets of 1,493 queries. |
| [Lexical retrieval on eight datasets](#19-lexical-retrieval-on-eight-datasets) | 2026-12-24 | Four-task nDCG@10 was 0.2659 default, 0.3193 configured, 0.4054 BM25, 0.4195 BM25F and 0.4191 Text + Statistics. |
| [Inferred category boosts and filters](#20-inferred-category-boosts-and-filters) | 2026-12-24 | On 240 WANDS queries, nDCG@10 was 0.7376 at baseline, 0.6575 with a hard filter, 0.7473 with a vector boost and 0.7554 with a lexical boost. |

Vector search is on [Tests: vector search](Tests-Vector-search). Historical tests for `byPosition` are on [Tests: indexing](Tests-Indexing).

## 1. The baseline: Meilisearch in IRBench

[IRBench](https://github.com/meilisearch/irbench) ran its reference set on 2026-11-06 and 07, one run at a time on an AWS c7i.4xlarge, with no failure. The numbers below are the `tuned` track on the `test` half of the queries, keyword mode.

| Scenario | Queries | nDCG@10 | Recall@100 |
|---|---|---|---|
| community-qa (CQADupStack subset) | 873 | 0.248 | 0.400 |
| web-questions (LoTTE lifestyle) | 330 | 0.217 | 0.538 |
| covid-papers-abstracts (TREC-COVID abstracts) | 50 | 0.403 | 0.083 |
| product-search (Amazon ESCI) | 239 | 0.297 | 0.108 |

- Keyword latency at page size 20: 6.8 / 17.9 / 22.4 ms (p50 / p95 / p99) and 1,064 QPS on community-qa; 7.1 / 18.5 / 23.8 ms and 994 QPS on web-questions.
- Tuned hybrid nDCG@10: 0.391 on community-qa, 0.637 on web-questions.
- Indexing community-qa, embeddings included: 97 s and 1,389 MB on disk.
- On the three knowledge-base scenarios the BM25 engines of the same run lead Meilisearch by 0.04 to 0.26 nDCG@10 in keyword mode. On product-search Meilisearch leads by a wide margin. Hybrid search hides most of the keyword gap.

This gap is the reason for the two relevance changes below.

## 2. `matchingStrategy` defaults to `frequency`

Merged on 2026-12-05 in [#9](https://github.com/qdequele/LIRA/pull/9). `CHANGES.md` has no entry for it; the results are those of the pull request.

Method: IRBench lab, keyword search, top 100, engine defaults. LIRA with the new default scores like Meilisearch v1.60.0 given `matchingStrategy: frequency`. Each cell is Meilisearch's default → LIRA's default.

| Dataset | nDCG@10 | Recall@100 |
|---|---|---|
| web-questions | 0.117 → 0.209 | 0.20 → 0.53 |
| FiQA | 0.063 → 0.116 | 0.14 → 0.30 |
| covid-papers | 0.342 → 0.368 | 0.056 → 0.080 |
| community-qa | 0.242 → 0.260 | 0.32 → 0.41 |
| WANDS | 0.543 → 0.559 | 0.20 → 0.22 |

- Indexes that also set English stop words gain more: web-questions reaches 0.268 nDCG@10 and FiQA 0.135.
- Tests: the suites of milli, meilisearch, index-scheduler, dump and meilisearch-types pass. The tests whose expected hits depend on `last` now ask for it.

Limits:

- Latency and throughput were not measured.
- A document that holds only the most frequent query word can drop out: "Captain Marvel" on titles no longer returns "Captain Planet".
- With remotes, each one picks the words to drop from its own documents, so sharded results depend on how the documents are spread.

## 3. Query-time stemming

Merged on 2026-12-05 in [#6](https://github.com/qdequele/LIRA/pull/6). Off by default. `CHANGES.md` has no entry for it; the results are those of the pull request.

Method: IRBench lab, 3 repetitions, keyword search, original queries, engine defaults. The cells are the change of nDCG@10 against Meilisearch v1.60.0.

| Dataset | Meilisearch | `stemming: true` | + `experimentalStemmingRankAsExact` |
|---|---:|---:|---:|
| WANDS (e-commerce) | 0.5426 | +0.0074 | +0.0145 |
| community-qa | 0.2423 | +0.0052 | +0.0053 |
| covid-papers | 0.3419 | +0.0003 | +0.0019 |
| covid-papers-abstracts | 0.3333 | +0.0003 | +0.0026 |
| web-questions | 0.1169 | +0.0002 | +0.0061 |
| BEIR scifact | | +0.0109 | +0.0158 |
| BEIR fiqa | | +0.0037 | +0.0039 |
| BEIR nfcorpus | | +0.0057 | +0.0043 |
| ESCI | | +0.0032 | +0.0081 |

- Recall@100 rises by 1 to 5% on every dataset.
- MRR@10 drops by 2 to 6% on the two COVID datasets, which have 100 queries each. No significance test was made.
- **Cost**: p50 latency rises by up to 37% (community-qa), and max QPS falls by 13 to 28% on most datasets. Indexing time and index size do not change in a measurable way.
- Tests: 14 milli tests (`search::new::tests::stemming`), the HTTP tests `settings::stemming`, and the integration suite (1,034 tests at the time) pass.

Limits:

- The cost of `disableOnAttributes`, which looks variants up per attribute, is not measured.
- With `disableOnAttributes`, the `proximity`, `position` and `exactness` rules do not filter variants by attribute, and highlighting marks variants in every attribute.

## 4. Search quick wins

Merged on 2026-12-05 in [#10](https://github.com/qdequele/LIRA/pull/10). The entry of `CHANGES.md`:

> **Search quick wins: scoring, term derivations, match highlighting** (`CHANGES.md`, section 2)

**What**

- **Score details only when they are used.** A search computed the score details of every hit, which makes each hit go through every ranking rule. A lone keyword query on one local index now skips them. They are still computed when the request shows a score or sets a score threshold, when several queries, indexes or remotes are merged, for semantic and hybrid search, for personalization, and when dynamic search rules can pin documents (`search/federated/perform.rs`).
- **A cache of term derivations per index.** The words a query word derives into (prefix, one typo, two typos) were recomputed for every query by walking the words FST. They are now kept in a cache held by the `Index`, tied to the id of the ZeroDB snapshot they were computed on: a search on a newer snapshot empties the cache, a search on an older one bypasses it. It holds at most 8,192 entries and is emptied when full (`milli/src/search/derivation_cache.rs`).
- **Highlighting looks words up in a map.** To highlight or crop a field, each token of the field was compared with every derived word of every query term. The words of the terms that are not prefixes are now looked up in a hash map; only prefix terms are still scanned (`matches/matching_words.rs`).

**Why**

- Ranking is about 95 % of a keyword query, and a CPU profile under load put term derivation first, at about a quarter of the samples.
- The plan was also to serialize hits without going through `serde_json::Value`. A profile of highlighted searches showed no JSON cost: the time is in the tokenizer and in the scan over derived words. Only the scan was changed.

**Result**

Measured on 2026-12-05 on a MacBook (arm64, 12 cores), TREC-COVID (171,331 documents, 100 queries), default settings, release builds of the commit before and after, one after the other on the same machine. Each query ran 7 times in sequence on one connection; the figures are over the per-query medians, in milliseconds as seen by the client.

| Request | Before: mean / p50 / p95 | After: mean / p50 / p95 |
|---|---|---|
| `attributesToRetrieve: ["id"]` | 3.23 / 2.52 / 7.89 | 1.93 / 1.66 / 4.26 |
| the same with `showRankingScore` | 3.24 / 2.57 / 7.87 | 2.60 / 2.01 / 7.23 |
| all fields | 3.29 / 2.51 / 7.95 | 1.97 / 1.72 / 4.20 |
| `limit: 1000`, ids only | 16.71 / 13.77 / 33.03 | 14.85 / 13.10 / 32.37 |
| highlight all fields, crop `text` | 7.31 / 4.66 / 21.92 | 5.81 / 3.79 / 17.58 |

- The row with `showRankingScore` still computes score details, so it shows the cache alone (−20 % on the mean); the first row adds the skipped scoring (−40 % in total).
- The responses of the four requests without a score (400 in total) are byte-identical before and after, including hit order, formatted fields and `estimatedTotalHits`.
- The map lookup alone took highlighted searches from 6.11 to 5.81 ms on the mean (measured against a build with only the first two changes, in a separate run).
- Throughput under concurrent load is not measured yet.

**Limits**

- The run repeats the same 100 queries, which is the best case for the cache. On the first pass over the queries the mean went from 3.42 to 2.51 ms; real traffic with more distinct words gains less from the cache.
- One dataset, one machine, one run. Filtered, sorted, faceted, federated and hybrid searches were not measured; the last two still compute score details.
- The cache is one mutex per index, taken once per derivation lookup. Its cost under many concurrent searches is not measured.
- Highlighting still tokenizes every formatted field of every hit, and that is now most of its cost.
- Federated searches, and any request that shows federation details, keep computing score details.

## 5. Search requests on several threads

Merged on 2026-12-09 in [#49](https://github.com/qdequele/LIRA/pull/49), off by default. The entry of `CHANGES.md`:

> **Search requests on several threads** (`CHANGES.md`, section 12)

**What**

- A new launch option, `--experimental-search-threads <N>` (`MEILI_EXPERIMENTAL_SEARCH_THREADS`, `experimental_search_threads` in the configuration file), starts a pool of `N` threads that search requests share. The default, `0`, starts no pool and searches as before.
- With a pool, these parts of a request run at the same time:
    - the queries of a multi-search;
    - the indexes of a federated search, each index searching its queries and computing its facets;
    - the call to the embedder of a hybrid search and its keyword search, when the embedder is a remote one (OpenAI, Ollama, REST, or a composite embedder that searches with one of them);
    - the facet fields of a facet distribution and of the facet stats.
- The thread that handles the request always does its share of the work. The pool only helps: a part goes to the pool when one of its threads is free, and runs on the request's own thread otherwise. A busy pool therefore never makes a request wait for a thread.
- The pool's threads are one budget for the whole process. The extra queries of a multi-search, which run outside the pool, take their thread from the same budget, so searches use at most `N` threads beyond their own.
- A pool thread never hands work back to the pool: the facets of an index that a pool thread searches for a federated search are computed on that thread.
- A federated search whose queries need an embedding (`hybrid` without `vector`) searches its indexes one after the other, on the request's thread, so that a local model never runs inside the pool. A remote embedder is still called during each keyword search.
- The results do not depend on the option. The parts are merged in the order of the request, so a response, and the error it reports when several parts fail, are the ones a search without threads gives.
- milli has a new type, `SearchThreads`, that `Search` and `FacetDistribution` take. `Progress` can be forked and merged back, so that the indexes of a federated search, searched at the same time, report their steps in `performanceDetails`.

**Why**

A search request runs on one thread from start to end. A multi-search with ten queries takes the sum of ten searches, and a hybrid search waits for the embedder before it starts the keyword search. On an instance that is not saturated, the other cores stay idle while one request takes its time.

**Result**

Correctness only, on a debug build on macOS (2026-12-09), with the HTTP integration tests of search, multi-search, federated search, vector search, similar documents and facet search (`cargo test -p meilisearch --test integration -- search:: vector:: similar:: facet_search::`):

| Option | Tests |
|---|---|
| `0` (no pool) | 444 pass, 6 ignored |
| `4` (`MEILI_EXPERIMENTAL_SEARCH_THREADS=4`) | 444 pass, 6 ignored |

The run with the option set checks every existing snapshot with the pool on. Seven of these tests are new, in `tests/search/multi/threads.rs`: they send the same requests (multi-search, federated search with merged facets and facets by index, errors in several queries, facets on 11 fields) to an instance without a pool and to one with four threads, and compare the responses, errors included. milli's search tests (149, including those of the pool) and index-scheduler's tests (80) pass; clippy passes in both editions.

Latency under load, measured on 2026-12-09 on AWS (c7i.4xlarge, eu-west-1, Ubuntu 24.04), with release builds (`--no-default-features`) of `main` (b67f7aa28) and of this branch with the option at 0, 4 and 8:

- Data: 300,000 products of the Amazon ESCI dataset (US), in one index `products` and split into three indexes `shard0`–`shard2` for federated search. `products` has a REST embedder pointing to a local mock that answers in 50 ms (64 dimensions).
- Engine pinned to 8 vCPUs (`taskset`); the load generator and the mock embedder on the other 8.
- Open loop: requests are sent at the target rate whatever the responses, and latency is measured from the time each request was due (no coordinated omission). 2,000 different requests per type, 10 s of warm-up, then 20 s per step. A step is saturated when more than 1% of requests fail or less than 90% of the target rate is served.
- Request types: keyword search; search with 8 facets and a filter; multi-search of 5 queries with filters and 3 facets each; federated search over the 3 shards with facets by index and merged facets; hybrid search (`semanticRatio` 0.5).

p90 latency in ms (p50 / p99 in parentheses):

| Request | QPS | `main` | option 0 | option 4 | option 8 |
|---|---:|---:|---:|---:|---:|
| Keyword | 200 | 6.2 (4.1 / 10.2) | 6.3 (4.3 / 10.3) | 6.2 (4.2 / 10.2) | 6.1 (4.0 / 10.0) |
| Keyword | 2,400 | 6.2 (3.7 / 10.7) | 6.5 (3.8 / 11.0) | 6.2 (3.7 / 10.6) | 6.1 (3.6 / 10.6) |
| 8 facets | 40 | 18.4 (7.9 / 26.6) | 18.3 (8.2 / 26.3) | 10.2 (7.2 / 13.4) | 9.4 (6.8 / 12.2) |
| 8 facets | 640 | 17.2 (6.9 / 25.4) | 17.1 (6.9 / 24.9) | 10.8 (6.1 / 22.8) | 10.4 (6.2 / 19.0) |
| 8 facets | 1,040 | 22.4 (9.1 / 37.9) | | 21.2 (9.3 / 37.3) | 25.0 (11.4 / 41.6) |
| Multi-search | 20 | 32.2 (25.0 / 40.0) | 32.4 (24.8 / 39.5) | 13.2 (10.2 / 17.2) | 12.2 (9.4 / 16.5) |
| Multi-search | 160 | 31.3 (23.5 / 39.6) | 31.5 (23.7 / 39.4) | 17.0 (11.6 / 22.9) | 12.1 (8.8 / 16.6) |
| Multi-search | 320 | 32.9 (24.0 / 43.7) | 34.1 (24.5 / 44.2) | 32.2 (19.1 / 50.2) | 23.5 (14.3 / 36.2) |
| Multi-search | 360 | 58.0 (35.9 / 84.5) | | 55.7 (34.1 / 78.6) | 56.1 (31.7 / 84.1) |
| Federated | 20 | 28.2 (13.2 / 38.2) | 28.1 (13.4 / 38.3) | 12.4 (7.5 / 16.1) | 12.6 (7.7 / 16.0) |
| Federated | 480 | 26.5 (10.9 / 37.8) | 25.9 (10.7 / 37.1) | 16.1 (7.6 / 28.9) | 13.0 (6.6 / 22.8) |
| Federated | 680 | 59.6 (27.5 / 94.9) | | 48.7 (20.7 / 85.6) | 44.8 (18.1 / 78.1) |
| Hybrid | 40 | 63.7 (6.1 / 68.5) | 63.8 (6.2 / 68.5) | 61.5 (6.3 / 62.2) | 61.3 (6.1 / 62.0) |
| Hybrid | 1,280 | 60.4 (4.5 / 65.9) | 60.8 (4.5 / 66.2) | 60.4 (4.5 / 66.1) | 60.1 (4.4 / 65.3) |

The highest rate each build serves without saturating, from a ladder with finer steps near the limit for facets, multi-search and federated search (`main`, 4 and 8 only):

| Request | `main` | option 0 | option 4 | option 8 |
|---|---:|---:|---:|---:|
| Keyword | 2,400 | 2,400 | 2,400 | 2,400 |
| 8 facets | 1,120 | ≥ 960 | 1,120 | 1,120 |
| Multi-search | 360 | ≥ 320 | 360 | 360 |
| Federated | 720 | ≥ 640 | 720 | 720 |
| Hybrid | 1,600 | 1,600 | 1,600 | 1,600 |

Option 0 ran only on the coarse ladder, whose next step after these values was already saturated.

- With the option at 0 the branch matches `main` within noise.
- Below saturation, the pool cuts the p90 of requests that have parts to spread: by 45–50% for 8 facets, about 60% for a multi-search of 5 queries, about 55% for a federated search over 3 indexes. The gain shrinks as the load rises: at the last step before saturation, when nearly every core is busy, it is gone for facets and multi-search, and down to 20–25% for federated search.
- The pool does not change the highest rate an instance serves: it spreads the same work over more cores, it does not reduce it.
- Hybrid search gains 2–3 ms at p90: only the embedding overlaps the keyword search, and the keyword search takes about 5 ms against 50 ms for the embedder.
- Embedder calls per 1,000 hybrid searches, over the whole hybrid ladder: 300 for `main`, 303 at 0, 355 at 4, 408 at 8. The extra calls are the speculative ones of the Limits section.

**Limits**

- A hybrid search may call the embedder when it did not need to: the call starts before the keyword search knows whether its results are good enough. When they are, the request returns without waiting for the embedding, and the call ends on its own. Each such call costs a request to the embedder's provider, and fills the embedding cache.
- Only the embedding overlaps the keyword search. The semantic search itself runs after the keyword search, and a hybrid search with a local model (Hugging Face) or a vector given in the request runs as without a pool. A local model runs its own threads, which should not count against the pool.
- In `performanceDetails`, the durations of parts that ran at the same time overlap: their sum can exceed the time of the request. The step that embeds the query of a hybrid search counts only the time the request waited for the embedding.
- The indexes of a federated search start their search at the same time, so a `searchCutoffMs` deadline starts at the same instant for all of them, where the searches without a pool each started after the previous one.
- With the experimental feature `legacySearch` on, a multi-search without `federation` takes the legacy path, which still runs its queries one after the other.
- Every request in flight still has its own thread: under load, the instance runs searches on up to the number of blocking threads of the HTTP server plus `N` threads.
- When a query of a multi-search fails, the response waits for the queries already started. A query's place in the budget is held by its search, so a request dropped by its client keeps its threads counted until its searches end.
- A multi-search starts a new query only when the first query still in flight returns, so a slow query holds back the start of the queries after the ones already started.
- With `searchCutoffMs`, a hybrid search can differ with the pool on: the embedder is called before the keyword search, where without a pool it is called after it, possibly past the deadline.
- An embedder call that is no longer needed keeps its place in the budget until it ends, retries included. A slow provider can hold every thread of the pool: requests then run as without a pool, and do not wait.
- The pool lowers latency only while the instance has idle cores. It does not raise the highest rate an instance serves, and near saturation it gives no gain. Speculative embedder calls add up to about a third more calls to the provider.

## 6. Search concurrency and permit handoffs

> **Search concurrency and permit handoffs** (`CHANGES.md`, section 25)

Measured on 2026-12-18 with `9255c5eec` based on `cd392a58c`. [PR #66](https://github.com/qdequele/LIRA/pull/66) also includes the follow-up changes in sections 27–29.

**What**

A search takes a free slot immediately. Only requests that wait for a slot allocate a channel. A short lock protects the slot count and the queue. A freed slot goes to the oldest remaining waiter. Sending permits and waiting for them happen outside the lock. Dropping a permit releases one slot or transfers it to a waiter. Explicit release and cancellation now use this same path. A cancelled waiter leaves the queue, and a failed handoff returns its slot for another attempt.

The running and waiting counts feed the metrics and the adaptive indexer's load tracker. At capacity a new arrival still displaces a random waiter. A queue of size zero rejects excess requests immediately. The configured limits and the check for expired requests when a slot is granted are unchanged.

**Why**

With two slots and no waiting room, releasing one permit explicitly on `main` admitted two replacements while the other permit was still live. The explicit method and destructor both sent a completion. Separately, a handoff decremented the running count and direct admission skipped the gauge update. The regression tests check live permits as well as counters. With 32 callers and a barrier in groups of four, the fixed queue peaked at four live permits for a limit of four. All ten queue tests passed in 100 consecutive runs, including cancellation before and after a handoff, overload, expiry and dropping the last permit outside the runtime.

**Result**

Results come from paired local runs of locked release builds with Rust 1.100.1. Both changes were present in the branch binary. Client and server shared a 12-core Apple Silicon Mac with 32 GiB of RAM and macOS 27.3. Each pair used fresh processes and databases. The first pair started with `main`, and each following pair reversed the order. Both servers had four indexing threads. Times in the tables are milliseconds, measured at the HTTP client, including JSON decoding. Each cell gives the median of the individual runs' results. A single-search client sent 384 timed requests in the 1- and 24-client tests and 192 in the 72-client test. A multi-search client sent 96 timed requests. One-minute host load samples at process start and when reporting each row ranged from 2.03 to 6.29 for the following table.

`workloads/benchmark_incremental.py` indexed 80,000 titles of 32 words drawn from 512 terms. Each client waited for a response before sending its next request. The 48 warmed queries included phrases, prefixes and multi-word searches. Single searches requested ten hits with scores and every third query requested facets. A multi-search used one slot for 16 queries and returned one hit with a score per query. Ranked hits, scores, estimated totals and requested facet counts matched across binaries.

| Request and clients | Slots | Pairs | p50, main → branch | p95 | p99 | Requests/s |
|---|---:|---:|---:|---:|---:|---:|
| Search, 1 | 48 | 6 | 0.383 → 0.374 | 0.664 → 0.651 | 0.750 → 0.745 | 2,506 → 2,565 |
| Search, 24 | 48 | 6 | 1.939 → 1.897 | 4.715 → 4.726 | 6.358 → 6.440 | 10,616 → 10,738 |
| Search, 72 | 48 | 4 | 5.423 → 5.314 | 15.681 → 15.557 | 21.682 → 21.393 | 10,705 → 10,895 |
| Search, 24 | 12 | 6 | 1.938 → 1.892 | 4.767 → 4.736 | 6.453 → 6.449 | 10,572 → 10,758 |
| 16-query multi-search, 24 | 12 | 6 | 4.74 → 6.19 | 15.24 → 7.18 | 28.62 → 8.08 | 3,637 → 3,811 |
| 16-query multi-search, 72 | 48 | 4 | 18.19 → 14.20 | 30.14 → 46.35 | 39.22 → 62.89 | 3,653 → 3,735 |

At the default 48 slots, single-search p95 was within 2% of the baseline median at 1, 24 and 72 clients. For multi-search with 24 clients and 12 slots, p95 fell in all six pairs and p50 rose in all six. With 72 clients and 48 slots, the direction reversed. The median fell in all four pairs, but p95 rose by 49–64%. The original limiter sometimes exceeded its configured concurrency, so equal limits can produce different actual concurrency.

To isolate the handoff policy, we paired two builds with the same corrected slot count and indexer. Serving waiters in arrival order reduced multi-search p95 relative to random handoffs in all ten pairs. At 24 clients and 12 slots, p95 fell from 11.78 to 7.63 ms while p50 rose from 5.48 to 6.28 ms. At 72 clients and 48 slots, p95 fell from 50.78 to 47.59 ms. Median throughput changed by less than 1% in both comparisons. We kept oldest-first handoff to reduce long waits.

**Changing the concurrency limit.** Two additional experiments used the branch and 72 clients, with either one or 16 queries per request. Each of six rounds used all six values of `--experimental-nb-searches-per-core` in a balanced order. Each setting occupied every position once. After warm-up, each process measured 192 single requests or 96 multi-search requests per client. Times are in milliseconds.

| Per core | Slots | Single p95 | Single p99 | Single req/s | Multi p95 | Multi p99 | Multi req/s |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 12 | 16.01 | 22.21 | 10,609 | 21.19 | 23.76 | 3,666 |
| 2 | 24 | 15.93 | 22.26 | 10,574 | 29.88 | 38.65 | 3,667 |
| 3 | 36 | 15.92 | 22.02 | 10,509 | 39.64 | 54.83 | 3,643 |
| 4 | 48 | 15.96 | 22.26 | 10,529 | 47.01 | 65.96 | 3,605 |
| 5 | 60 | 15.98 | 21.99 | 10,583 | 55.21 | 77.65 | 3,594 |
| 6 | 72 | 15.93 | 22.27 | 10,546 | 57.43 | 89.28 | 3,563 |

One search per core reduced multi-search p95 by 55% relative to the default four, with similar throughput. At one per core the six p95s ranged from 20.86 to 23.77 ms. At four they ranged from 44.86 to 48.28 ms. Single-search p95 stayed between 15.92 and 16.01 ms across the six settings. One-minute host load samples ranged from 4.27 to 6.33 for single search and 4.41 to 15.84 for multi-search. The default remains four. Workloads with remote calls or different hardware may favor another limit.

In a separate 24-client multi-search run with 12 slots, we sampled the metrics endpoint with 4 ms pauses. The branch reported a peak of 12 running and 12 waiting. It reported a nonempty queue in 141 of 143 samples, compared with 1 of 137 on `main`. These are sampled gauges. The unit test counts live permits independently.

In five synchronized bursts of 48 clients sending 64-query requests, the branch returned HTTP 503 with `too_many_search_requests` for 180 of 240 requests with no waiting room and 160 of 240 with room for four. The branch's sampled running count peaked at 12 in both cases. The original build returned the same number of overload errors but its running gauge stayed at zero throughout the no-wait test. Every success matched the warmed results, the next request succeeded and both gauges returned to zero.

```sh
python3 workloads/benchmark_incremental.py ./main ./candidate --mode search --pairs 6 --cycles 8 --per-core 4
python3 workloads/benchmark_incremental.py ./main ./candidate --mode search --pairs 6 --cycles 8 --per-core 1
python3 workloads/benchmark_incremental.py ./main ./candidate --mode search --pairs 4 --cycles 4 --per-core 4 --clients 72
python3 workloads/benchmark_incremental.py ./main ./candidate --mode search --pairs 6 --cycles 2 --per-core 1 --multi 16
python3 workloads/benchmark_incremental.py ./main ./candidate --mode search --pairs 4 --cycles 2 --per-core 4 --multi 16 --clients 72
```

**Limits**

The 12-slot case deliberately lowers the default of four searches per core to one. The multi-search tests exercise queueing under load. They do not predict ordinary single-search latency. A normal handoff takes constant time. Removing a cancelled request or evicting one from a full queue can take time proportional to the queue length. This experiment covers local HTTP requests. It does not measure fairness between tenants, remote calls or vector search. The indexing entry covers reads during writes.

## 7. Search latency during incremental indexing

> **Search latency during incremental indexing** (`CHANGES.md`, section 27)

Measured on 2026-12-18 with `b2c97f169` based on `cd392a58c`. See [PR #66](https://github.com/qdequele/LIRA/pull/66).

**What**

- A search can reuse the result of a simple range comparison on the same field and committed transaction. The engine can keep it for the next commit if both facet trees are unchanged and it rechecks the field's comparison permission. The index stores one unmasked bitmap of at most 256 KiB. It applies the caller's candidate mask on every request. Compound filters, errors, shard predicates and write transactions bypass the cache.
- A numeric facet with at most 255 distinct values and at most one value per document can use one byte per document ID. When that exceeds the remaining memory budget, the column uses the minimum number of bits for the values and a missing marker. Counting those values also gives the minimum and maximum before truncation. For a different broad range on a field already validated on the same snapshot, a keyword search can intersect the range with the matching documents before ranking. Vector searches and dynamic rules still receive the filtered set up front.
- Facet columns can cross one commit if both ZeroDB facet tree roots are unchanged. A skipped commit requires a fresh check of the data because ZeroDB can recycle page numbers. After a successful commit the scheduler can refresh one recently used column. Other searches can always fall back to the facet tree without waiting for the refresh.
- For a prefix with at least eight expansions below the lookup cap, a single ordered scan can load neighboring word, field or position postings. Each query still applies its own restrictions. The engine can also reuse typo matches across adjacent commits when the two live word dictionaries are identical. It discards the prefix matches on commit.
- The ranker avoids copying candidate sets and intersecting postings a second time with the same mask. Phrase matches still need that mask. The server skips formatting, federation metadata and detailed timing work when the request and logging settings do not need them.

**Why**

In section 26, with 800 reads and five existing-word edits per second, search p95 rose from 0.94 to 1.59 ms even as the edits became searchable sooner. Four new alternating pairs reproduced the increase at 0.88 → 1.27 ms. An initial two-pair profile with performance details enabled showed p95 queue wait falling from 20 to 2 µs. During edits, p95 spent filtering rose from 244 to 263 µs, ranking from 204 to 236 µs and counting facets from 531 to 583 µs. The extra time appeared in search execution even as queue wait fell.

A second profile ran two rounds in opposite order on all three builds at 800 reads/s. For main → first patch → revision, p95 in µs was 15 → 2 → 2 waiting in the queue, 190 → 173 → 5 filtering, 200 → 150 → 44 ranking and 449 → 370 → 26 computing facets. Each measured phase lasted 2.4 seconds. The first patch's overall regression did not reproduce in this instrumented run. Instrumentation has a cost and stage percentiles cannot be added.

**Result**

The comparisons in sections 27–29 use **main → previous patch → revision**, in milliseconds unless marked otherwise. The previous patch is the version measured in sections 25 and 26. All three are release builds with identical locked dependencies on one 12-core Apple Silicon Mac with 32 GiB of RAM, four indexing threads and 48 request slots by default. Each process starts with a fresh index. The tables show the median of each run's own p50, p95 and p99. The six-round comparisons cover all six build orders. The shorter ones use the initial orders, starting with the order above and its reverse.

Four loopback clients schedule a total of 800 searches/s. A fifth replaces a document five times per second, alternating between two titles already in the vocabulary. The index has 400,000 distinct background titles and two controls. The 64 queries mix one-, two- and six-character inputs with a `group >= 0` filter, ten hits and ranking scores. Every third query requests facets on the 50 numeric groups. Each reader checks its returned hits, scores, counts and requested facet distribution. The original four-second comparison covers 57,600 reads and 360 replacements across 18 runs.

HTTP time starts at the actual call. Scheduled time also includes client delays. First hit runs from submitting the edit until a search returns the changed document with its new revision. Unsuccessful polls pause for 2 ms.

| Reads at 800/s unless specified | Rounds | HTTP p95 | HTTP p99 | Scheduled p95 | First hit p50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original, 4 s | 6 | 0.865 → 1.417 → 0.992 | 1.049 → 1.642 → 1.195 | 1.765 → 2.244 → 1.859 | 87.9 → 28.7 → 23.6 |
| Original, 12 s | 6 | 0.879 → 1.229 → 0.811 | 1.045 → 1.470 → 1.078 | 1.782 → 2.104 → 1.701 | 88.7 → 27.6 → 21.8 |
| Original, 60 s | 2 | 0.972 → 2.892 → 0.413 | 1.142 → 4.514 → 0.644 | 1.856 → 6.810 → 1.357 | 89.0 → 25.9 → 20.0 |
| Rust client, 8 s | 6 | 0.834 → 1.224 → 0.595 | 0.997 → 1.482 → 0.831 | 1.748 → 2.087 → 1.543 | 89.1 → 28.4 → 22.1 |
| Change the numeric facet too | 6 | 1.048 → 1.281 → 0.909 | 1.313 → 1.521 → 1.139 | 1.922 → 2.144 → 1.805 | 90.9 → 27.3 → 23.0 |
| 3,200/s | 6 | 0.938 → 0.815 → 0.236 | 1.195 → 1.052 → 0.320 | 1.118 → 0.984 → 0.459 | 94.9 → 25.0 → 18.9 |
| 3,200/s, Rust | 3 | 0.754 → 0.717 → 0.206 | 0.953 → 0.862 → 0.288 | 0.926 → 0.884 → 0.445 | 90.5 → 24.7 → 18.7 |
| No filter or facets | 3 | 0.470 → 0.786 → 0.769 | 0.584 → 1.099 → 0.954 | 1.413 → 1.657 → 1.679 | 90.5 → 28.2 → 21.4 |
| No filter or facets, Rust | 3 | 0.415 → 0.858 → 0.562 | 0.546 → 1.463 → 0.701 | 1.374 → 1.750 → 1.515 | 90.9 → 31.3 → 21.9 |
| Rotate 23 lower bounds | 3 | 0.782 → 1.282 → 0.843 | 0.955 → 1.689 → 1.181 | 1.689 → 2.104 → 1.725 | 90.1 → 28.4 → 21.5 |
| Rotate bounds, 1,024 queries | 3 | 0.802 → 1.161 → 0.793 | 0.965 → 1.414 → 1.147 | 1.715 → 2.051 → 1.733 | 89.6 → 28.3 → 21.8 |
| Rotate bounds, 1,024 queries, Rust | 3 | 0.914 → 1.363 → 0.937 | 1.117 → 1.649 → 1.106 | 1.798 → 2.198 → 1.800 | 89.1 → 28.8 → 23.7 |
| Two signed tenant rules | 3 | 1.520 → 1.116 → 0.879 | 2.470 → 1.389 → 1.196 | 2.286 → 1.918 → 1.759 | 103.3 → 27.3 → 20.7 |
| Same two rules as direct filters | 3 | 0.896 → 1.199 → 0.918 | 1.046 → 1.422 → 1.223 | 1.767 → 2.029 → 1.826 | 98.9 → 26.7 → 21.4 |
| Signed rules, 3,200/s | 3 | 0.707 → 2.311 → 0.317 | 0.888 → 4.016 → 0.447 | 0.880 → 576.917 → 0.532 | 95.6 → 26.4 → 18.7 |
| Movies | 6 | 1.103 → 1.175 → 1.029 | 1.319 → 1.546 → 1.298 | 1.975 → 2.039 → 1.905 | 35.8 → 23.1 → 21.1 |
| 50,000 documents | 3 | 1.366 → 1.404 → 0.622 | 1.653 → 1.938 → 0.941 | 2.265 → 2.296 → 1.534 | 35.1 → 23.3 → 21.1 |
| 1.1 million documents | 3 | 1.778 → 1.905 → 0.857 | 2.084 → 2.123 → 1.295 | 2.632 → 2.743 → 1.755 | 160.3 → 31.3 → 22.6 |

**800 reads/s.** In the original four-second test, median HTTP time was 0.429 → 0.658 → 0.624 ms. Search p95 improved over the previous patch in 6/6 paired rounds. The median share of requests over 1 ms was 1.30% → 18.67% → 4.66%. The revision still trailed main at p95 in all six short runs, with a 0.127 ms difference between the medians. At 12 seconds it beat main in five of six rounds. With an independent Rust client, the revision beat both earlier builds in all six eight-second runs. At 12 seconds, p99 remained 0.033 ms above main.

**Sustained load.** The 60-second comparison covered 288,000 searches and 1,800 writes across six independent processes in opposite build orders. The median HTTP time was 0.461 → 0.626 → 0.207 ms. In successive ten-second intervals the revision's p95 ranged from 0.283 to 0.524 ms. Median server task duration was 86.08 → 23.07 → 16.55 ms. Main's two p95 measurements were 0.986 and 0.957 ms. The previous patch measured 0.862 and 4.921 ms. The revision measured 0.541 and 0.286 ms. Each version sustained 800 reads/s to the nearest request. The unusually slow second run of the previous patch makes the size of its apparent regression uncertain. The six-round tests give a better estimate of the improvement.

**While an edit was in progress.** In the 60-second test, p95 was 0.991 → 3.164 → 0.448 ms in the first 20 ms after write submission, 1.032 → 3.741 → 0.448 ms between acknowledgement and the first correct hit, and 0.849 → 2.978 → 0.385 ms in the 10 ms after that hit. The first interval has the same length across versions. The second gets shorter as indexing speeds up. Searches issued in the first 20 ms improved against both builds in both rounds. On the six-round, 12-second test, p95 from acknowledgement to the first correct result was 0.849 → 1.205 → 0.716 ms. The revision won all six comparisons against both builds.

**Load and query mix.** At 3,200 reads/s, scheduled p99 was 2.386 → 1.247 → 0.552 ms with the Python driver and 1.133 → 1.041 → 0.539 ms with the Rust client. At 1.1 million documents, the revision cut p95 by 55% from the previous patch, and Movies improved in all six rounds. Plain keyword queries still trailed main with both clients when each server ran alone. Varying 1,024 queries brought p95 within 3% of main, although Python p99 remained higher. The signed and direct tenant runs and the Python 3,200/s runs saw other activity on the host. A first series of tenant tests was set aside when the one-minute load reached 22.42 on 12 cores. Load still ranged from 5.85 to 15.71 at the start and end of the repeated tenant and Python 3,200/s runs. The previous patch fell behind the request schedule on the signed 3,200/s workload. These rows document behavior under variable load and cannot isolate the effect of this revision.

**Host effects.** During existing-word edits, p95 for health checks was 0.168 → 0.359 → 0.354 ms. Without writes it was 0.358 → 0.352 → 0.365 ms. Reading an unchanged index while editing a different one gave 0.881 → 1.171 → 0.937 ms. These controls show that some timing differences occur outside search execution.

A separate comparison used **main → revision**. A synchronized test ran both servers at the same time, each receiving 800 searches and five writes per second for six seconds on its own index. Over four pairs per workload, p95 was 0.901 → 0.336 ms for the original mix, 0.531 → 0.351 ms without filters or facets, 0.908 → 0.416 ms with varying bounds and 0.840 → 0.419 ms with two signed tenant rules. Total server CPU time in the original mix was 4.36 → 0.72 seconds, including reads, writes and a brief synchronization barrier after warm-up. These pairs double the offered load on the host. They cannot establish the exact OS mechanism or predict production latency.

**Correctness.** All 3,679 search and facet comparisons and 1,940 range checks agreed with main, including signed zeros, empty queries, changes of field type and both sides of the facet thresholds. Four concurrent readers and post-commit probes made 10,186 checks across 24 edits. Each result matched a complete known snapshot. A further 756 prefix comparisons and 1,816 outputs over 94 states checked field restrictions, ordered writes and reopening each build’s indexes. The signed tenant runs checked every returned hit, facet value and numeric bound. Two alternating rules produced the same reference results as direct filters, including at the higher request rate. Default and legacy retrieval each matched its own baseline on 64 queries.

The changed packages passed 1,646 community and 1,660 enterprise tests with 15 ignored in each edition. The runs cover milli, the scheduler library, the server library and HTTP integration. Formatting and Clippy passed for the changed code in both feature configurations.

To rerun the two-build version of the mixed comparison from the repository root, use the paths to the release binaries.

```sh
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 6 --read-rate 800
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 6 --read-rate 800 --mixed-seconds 12
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 2 --read-rate 800 --mixed-seconds 60
python3 workloads/benchmark_incremental.py ./main ./candidate --mode mixed --pairs 3 --mixed-queries 1024 --mixed-shape varied
```

**Limits**

The measurements are local and include HTTP transport and client processing. A search poll observes a committed version after it becomes visible. It cannot identify the exact instant of the commit. The numeric arrays are limited to 1 MiB and eight field entries per open index, plus overhead and any older arrays still in use by readers. They are built on demand for exact distributions ordered by value with 128 to 65,536 candidate documents. Sparse IDs, string values, multiple numeric values per document and larger columns use the existing facet databases. The range and column limits apply independently. An old read transaction can span a commit for the dictionary comparison. Nothing in the caches holds a transaction or document body.

## 8. Local multi-search under contention

> **Local multi-search under contention** (`CHANGES.md`, section 28)

Measured on 2026-12-18 with `b2c97f169` based on `cd392a58c`. See [PR #66](https://github.com/qdequele/LIRA/pull/66).

**What**

A local multi-search that would execute its queries serially uses one blocking worker for the batch. It checks for cancellation between queries. One semaphore per server limits this work to one batch per available CPU. The batch keeps its worker permit until the active work finishes, including after a disconnect. The request queue, its configured capacity and its default four request slots per core are unchanged. Waiting for the worker consumes the remaining queue timeout.

**Why**

Section 25 corrected double permit returns. At 72 clients and 48 slots, however, multi-search p95 went from 30.14 to 46.35 ms. Three fresh pairs reproduced the increase at 34.49 → 48.06 ms. A serial batch used to hand work to a blocking worker once for each query. Dozens of active batches competed for CPU at the same time.

**Result**

Three rounds on the same host as section 27. Each fresh index contains 80,000 titles of 32 words. Each client waits for the previous response before sending another. A request contains sixteen searches. Throughput counts complete HTTP requests per second. Each cell gives **main → previous patch → revision**. Latency is in milliseconds.

| Queries per request | Clients | Slots | p50 | p95 | p99 | Requests/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 1 | 48 | 1.85 → 1.79 → 1.13 | 2.36 → 2.34 → 1.59 | 2.77 → 2.84 → 1.68 | 525 → 540 → 841 |
| 16 | 72 | 48 | 19.02 → 14.89 → 12.36 | 31.67 → 44.92 → 17.01 | 41.25 → 64.44 → 24.31 | 3,506 → 3,599 → 5,566 |

With 72 clients, p95 fell by 62% from the previous patch and 46% from main. The revision also completed 55% more requests per second than the previous patch. The improvement in p95, p99 and throughput held in each of the three rounds, both with one client and with 72.

A separate overload test sent 2,880 requests across the previous patch and the revision. Five synchronized waves used 48 clients for 12 slots and 96 for 48 slots, each with a waiting capacity of zero or four. Successful responses matched the reference. Rejections returned the expected 503 code. Neither running nor waiting counts exceeded their limits in the samples. All eight configurations drained both gauges to zero and served the recovery request.

**Limits**

The worker limit covers serial local batches with multiple queries. Remote searches, sharding, joins, personalization, vectors and the experimental helper pool retain their own execution paths. Closed-loop results depend on response size, query cost and the number of clients. The synthetic batch returns one hit per query.

## 9. Reuse full term matches for stemming and frequency ranking

Local change based on `41077f6b5` with the positional proximity removal. Pending merge. No change to public settings, defaults or the data format.

### What

When frequency ranking looks up the full set of documents matching a term with multiple word variants, keep that set for the rest of the search. Only an unrestricted lookup of the whole term can populate the cache. Intersect the stored set with the current candidates on every restricted lookup. Recompute any subset such as the exact word alone. The total budget per search is 256 KiB of serialized bitmap payload. Skip entries that would exceed it.

If both a typo and a stem lead to the same word and the same searchable fields, read the postings once. Keep the two derivations for ranking and highlighting. Reuse the right side of a proximity comparison across left variants and avoid cloning the candidate set for ordinary word pairs.

### Why

Frequency matching gathers all the variants to determine how common a term is. Ranking can collect them again. For example, the word `book` can match `books` through both stemming and typo tolerance. Reading it twice does not add documents. Reusing the set inside one search avoids indexing a second copy of the postings or invalidating anything across updates.

### Result

Measured on 2026-12-19 on a shared 12-core Apple Silicon Mac with 32 GiB of RAM. Both binaries were built with `cargo build --release --locked -p meilisearch --no-default-features`. The control includes the same positional proximity removal. Each server used four indexing threads. WANDS had 42,994 products and 480 queries. CQADupStack had 89,008 documents and 1,746 queries. Searchable fields were name, product class, category, features and description on WANDS, and title and text on CQADupStack.

One local HTTP client used persistent connections. The timer covered sending the request through reading the response body, excluding JSON parsing. The default `frequency` strategy returned up to 20 IDs. Warm each query once, then run three shuffled passes alternating which binary receives the request first. Swap the two database copies and repeat with a different seed. The table gives pooled latency in microseconds, control → change. All 26,712 timed pairs agreed on the results.

| Dataset | Stemming | Median (µs) | p95 (µs) | Change in median |
|---|---|---:|---:|---:|
| WANDS | Off | 401.4 → 368.8 | 878.3 → 844.2 | −8.1% |
| WANDS | On | 433.7 → 383.8 | 985.2 → 917.9 | −11.5% |
| CQADupStack | Off | 1,055.3 → 1,011.7 | 2,301.8 → 2,205.1 | −4.1% |
| CQADupStack | On | 1,261.5 → 1,164.3 | 3,013.9 → 2,811.5 | −7.7% |

Enabling stemming still raised median latency by 4.1% on WANDS and 15.1% on CQADupStack after the change, down from 8.0% and 19.5%. With stemming enabled and four closed-loop clients, the median throughput of four alternating rounds rose from 7,041.5 to 7,916.9 requests/s on WANDS (+12.4%, 14,400 requests per round) and from 2,427.8 to 2,652.0 on CQADupStack (+9.2%, 6,984 requests per round). These rates measure four clients only.

Two shorter runs with `last` and `all` used 330 queries per dataset, two passes and both stemming settings. All 5,280 response pairs matched. With stemming enabled, median improvements ranged from 0.2% to 2.4%.

In a separate comparison, all 12,124 response pairs agreed after excluding request IDs and timing. This covers 8,904 searches with up to 100 hits and detailed ranking scores, 1,600 searches with highlighting and match positions, and 1,620 cases with combinations of languages, synonyms, prefixes, phrases, typo settings, field restrictions, filters, facets, distinct, pagination and changed documents. The first two groups cover stemming off, on, ranking stems as exact and excluding the last searchable field from stemming.

On the control, enabling stemming raised mean nDCG@10 from 0.55662 to 0.56326 on WANDS and 0.25948 to 0.26519 on CQADupStack. Recall@100 went from 0.22128 to 0.22783 and 0.40756 to 0.42809. These are keyword queries scored locally against the IRBench judgments with linear gains and binary recall. One WANDS query lacked a positive judgment and was excluded. The code change preserved the scores for each setting.

The milli library tests passed in both editions (374 passed and 3 ignored in each). The selected search, stemming, typo tolerance and proximity HTTP tests had 358 passes and 5 ignored. Formatting and milli Clippy checks passed in both builds.

### Limits

The largest gains depend on `frequency`. The workloads used warm local data and short responses. They do not measure cold reads, saturation, fleet memory or distributed ranking. The serialized bitmap limit excludes allocator and map overhead. Equal responses establish compatibility on the tested cases. They do not establish that all field exclusions behave as intended. The relevance comparison covers two datasets and has no significance test.

## 10. Check distinct products, facets and word forms

### What

On 2026-12-19, use small synthetic catalogs and a local development build based on `41077f6b5` with the positional proximity removal. Test the behavior of `distinct`, pagination, filtering, stemming and experimental features.

### Why

A product can be sold by more than one shop. Counting the cheapest eligible offers and counting the shops that can sell a product answer different questions.

### Result

- On a debug build, seven offers included three eligible offers for two shoes. Filter for stock, city, color and size, sort by ascending price, request distinct products and facet by price band and shop. Test all eight stock combinations and four pagination requests. All 32 searches returned the expected products in the correct order with the expected price-band counts. The shop facet listed every eligible shop in 24 of 32 cases. A second request without `distinct` recovered the shops but counted two offers when one shop offered the same product twice.
- With five matching documents and `maxTotalHits` set to 3, a search with two hits per page reported 3 hits and 2 pages. A separate document fetch returned all 5 documents.
- With the release build, filtering on red and size 42 also matched a product whose red variant was size 40 and whose blue variant was size 42. The two conditions can match different objects in the same array.
- With stemming enabled and typo tolerance disabled, a completed query for `running` also matched `run`. A completed query for `children` missed `child`. A trailing space distinguished completed words from prefixes. Searching for `XYZ6` missed `AK1243XYZ6789` while the experimental `CONTAINS` filter matched it.
- On the local change from section 9, the HTTP integration tests for dynamic search rules and the experimental metrics feature had 46 passes and 1 ignored test. Section 12 reports the separate run of the skipped pinning case.

### Limits

The catalog cases check behavior on selected data. They do not measure performance on large catalogs or cover every locale, filter combination or deployment mode.

## 11. Product code filters with many distinct values

### What

Compare equality, `STARTS WITH` and the experimental `CONTAINS` filter on a high-cardinality field. No search terms or sorting.

### Why

An operator may know only the middle of a product code. Measure the cost of the available filter as the number of different codes grows.

### Result

Measured on 2026-12-19 with the local release control from `CHANGES.md` section 31 on a shared 12-core Apple Silicon Mac. Synthetic documents had a common name and a unique filterable code consisting of ST, eight decimal digits and YZ. Only the name was searchable. Enable `containsFilter`. Each catalog used a fresh index. The largest catalog ran on a second process. A persistent local HTTP client issued 16 warm-up requests per condition and then 128 timed searches per condition in shuffled order. The client timed each search through JSON decoding.

Equality used the whole code. Prefix used ST and the eight digits. The matching substring used the eight digits alone. The negative control added Q before the digits. Each response requested at most two IDs. All 2,048 timed searches returned exactly the expected ID or no hit for the negative control. Cells show median / p95 in microseconds.

| Codes | Equality | Prefix | Contains, one hit | Contains, no hit |
|---:|---:|---:|---:|---:|
| 1,000 | 98 / 218 | 101 / 225 | 123 / 272 | 120 / 224 |
| 10,000 | 137 / 149 | 145 / 160 | 296 / 345 | 297 / 332 |
| 50,000 | 135 / 142 | 145 / 152 | 911 / 947 | 908 / 936 |
| 500,000 | 141 / 158 | 157 / 174 | 7,765 / 8,063 | 7,948 / 8,273 |

### Limits

One warm run per size with uniform codes and a single client. The test does not cover short substrings matching many values, complex filters, multilingual text or concurrent traffic. A substring filter is a different operation from ranked infix search.

## 12. Check pinned results against distinct groups

### What

Run the two integration tests normally skipped for the interaction of pinning and `distinct`. Reproduce the local behavior over HTTP with synthetic products and different page sizes.

### Why

A promoted result and an ordinary result may represent two offers for one product. Grouping must have defined behavior for hits, counts and pagination in that case.

### Result

On 2026-12-19, ran the local test binary with `--ignored search_distinct_deduplicates_pinned_documents --test-threads=1` and snapshot updates disabled. Both the local and federated tests failed. Both returned the pinned document and an ordinary document with the same distinct value. The local response had three hits and estimated one result. The federated response estimated three. Both fixtures expected two hits for two different series.

On the same 12-core Apple Silicon Mac, repeated the local case with three synthetic offers for two shoes on both release binaries in section 9. Two versions of the fixture included or excluded the query word from the featured offer. Test with and without a pin at position zero, with `last` and `frequency`, and with five combinations of pagination and facets. All 40 requests per build gave the same IDs, product groups, counts and facets across builds.

Without the pin, the full result listed Ridge and Summit once each. With the pin and `frequency`, a ten-hit page returned Ridge, Ridge and Summit and reported a total of 1. The product facet contained only Ridge. With one hit per page, the first two pages both returned Ridge and the total was 2. This also happened when the featured offer matched the query directly.

### Limits

The snapshots express one proposed behavior for a feature with unsettled semantics. The test records the disagreement and the repeated group. It leaves the implementation unchanged. The two ignored tests are separate from the passing default suites. Other rule actions were outside this check.

## 13. IRBench with independently tuned keyword search

**What**

Compare Meilisearch 1.60.0 (`94a613c79`) with LIRA main (`342f71730`) using IRBench lab (`906d652`). Both binaries were built from source in separate target directories with `cargo build --release --locked -p meilisearch --no-default-features`.

**Why**

The defaults differ. Meilisearch drops the last query words first and LIRA drops the most frequent first. Choosing settings separately lets us compare what each engine can achieve on held-out queries.

**Result**

On 2026-12-23, one AWS c7i.4xlarge in Ireland with 16 vCPUs, 32 GiB RAM and gp3 ran one engine at a time with a local load generator. Three fresh imports per engine and corpus at defaults and three more with selected settings. Search returns the top 100 IDs. Latency is measured at concurrency one after warm-up. Throughput is the best 10-second step at concurrency 1, 2, 4, 8, 16 or 32 with p99 at most 500 ms. No request errors across the 48 measurements.

IRBench assign_halves split each corpus by query ID. On the tune half, maximize nDCG@10 over last, frequency and all, with and without Lucene English stop words, with and without a combined ranking and typo change (attributeRank before typo, typo thresholds 3 and 6). LIRA also tried each option with English stemming. All winners used frequency. SciFact, FiQA and ESCI selected stop words. ESCI selected the ranking and typo change. LIRA selected stemming except on FiQA.

Each pair is Meilisearch → LIRA. Relevance uses the test half. Performance uses all queries. The table shows medians with the selected settings.

| Corpus | nDCG@10 | QPS | p99 (ms) | Import (s) | Peak import RSS (MiB) | Peak search RSS (MiB) |
|---|---|---|---|---|---|---|
| SciFact | 0.4815 → 0.5029 | 4,636 → 12,964 | 7.31 → 3.61 | 1.53 → 1.53 | 773 → 1,789 | 353 → 310 |
| NFCorpus | 0.2802 → 0.2847 | 6,942 → 17,195 | 5.98 → 2.94 | 1.53 → 1.53 | 983 → 1,623 | 328 → 337 |
| FiQA | 0.1326 → 0.1326 | 1,543 → 3,194 | 31.09 → 21.44 | 7.68 → 7.70 | 1,486 → 2,621 | 867 → 653 |
| Amazon ESCI | 0.3387 → 0.3397 | 554 → 965 | 65.86 → 35.10 | 76.36 → 68.28 | 5,266 → 6,055 | 4,684 → 4,091 |

On FiQA the rankings were identical across engines and repetitions. On ESCI, a follow-up run returning only the typo thresholds to 5 and 9 scored 0.3490 → 0.3530 at 1,229 → 2,045 QPS. This exploratory comparison used the same test queries after the main run.

**Limits**

One machine, no CPU pinning. Keyword search only. The 50 ms RSS samples include resident file mappings. The ESCI import ranges overlap (75.43–84.88 s and 67.60–77.92 s). The extra ESCI variant ran once per engine. No statistical significance claim for relevance.

## 14. Irregular word forms

2026-12-23 · Microbenchmark · [Full study in French](V2-Formes-irregulieres) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/01-formes-irregulieres/synthese.csv) · [Reproduction](V2-Reproduction#essai-01)

**What**

Compare an exact-form lookup for 64 hand-picked irregular English pairs with Snowball alone and with links stored under a shared stem.

**Why**

An irregular plural may have a different stem. Storing all variants under one root can connect unrelated words.

**Result**

Variant generation cost +0.97% on WANDS and +1.07% on CQADupStack. On a shared Apple M6, ran a single-threaded Rust program three times, with 18 measured rounds per segment and run. The median paired overhead of direct links across all query terms was 5.12 ns per occurrence on WANDS and 6.75 ns on CQADupStack. On affected terms alone it was 78.05 ns and 92.91 ns. Shared roots introduced spurious matches such as `these` with `thesis`.

**Limits**

Only 13 of 1,553 and 112 of 12,236 occurrences gained variants. This isolates in-memory variant generation. End-to-end latency and relevance remain unmeasured.

## 15. Where BM25F enters the ranking

2026-12-23 · LIRA and offline scoring · [Full study in French](V2-BM25) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/02-tf-idf-bm25/results/mesures.csv) · [Reproduction](V2-Reproduction#essai-02)

**What**

Run the LIRA server on the four IRBench tasks. Compare IDF, TF-IDF, BM25 and BM25F at several stages of candidate selection and ranking.

**Why**

A final rule can only separate remaining ties. It cannot retrieve a document outside the original candidate set.

**Result**

Mean nDCG@10 was 0.3193 for LIRA, 0.3200 with a final tie-break, 0.3726 after reranking 100 hits and 0.4195 for full-corpus BM25F. On a local LIRA 1.60.0 build based on `41077f6b5` with working-tree changes, evaluated 1,493 original test queries over 380,642 documents. The combined score for two independent top-100 lists was 0.3936. A final BM25F tie-break left nDCG@10 unchanged on 1,426 queries.

**Limits**

The aggregate weights queries equally. CQADupStack accounts for 873 queries. Statistical scores were calculated offline. No production speed or storage results follow from these scores.

## 16. Candidate selection and grading

2026-12-23 and 2026-12-24 · Diagnostic · [Full study in French](V2-Diagnostic) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/03-diagnostic/results/eligibilite.csv) · [Reproduction](V2-Reproduction#essai-03)

**What**

Requery LIRA with an ID filter over the union of the two top-100 lists. Compare graded relevance with exact-only judgments on catalogs.

**Why**

Separate candidate selection from ranking and the effect of awarding credit to substitutes.

**Result**

Of 878 relevant pairs in the BM25F top 10 missing from the LIRA top 100, 648 remained absent in a restricted search. On the four IRBench tasks, empty-query controls returned all authorized IDs. With the original query, 454 WANDS, 99 CQADupStack, 35 LoTTE and 60 TREC-COVID pairs remained absent. In the other direction, the BM25F top 100 missed 273 positive pairs from the LIRA top 10. On WANDS, 53 of the 240 queries had no exact match in the judgments and explained 58% of the average BM25F gain over LIRA.

**Limits**

The filter check does not identify a single cause for all missing pairs. The report also includes controls on Amazon ESCI and three BEIR collections. Incomplete judgments can change the conclusions.

## 17. Typo contributions in the first model

2026-12-24 · Superseded model · [Full study in French](V2-Premier-modele) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/04-premier-modele/verification.csv) · [Reproduction](V2-Reproduction#essai-04)

**What**

Allow a one-edit variant of a missing English word of at least five letters to contribute to the statistical score at weight 0.80.

**Why**

A document retrieved through a spelling correction could receive zero statistical credit for that term.

**Result**

On 235 WANDS typos, mean nDCG@10 rose from 0.6191 to 0.6676. Positive first hits fell from 182 to 181. Verified all 712 prior scores on 240 originals, 235 synthetic typos and 237 synthetic prefixes. The typo subset had 65 gains, 147 ties and 23 losses. The paired 95% bootstrap interval for the mean change was +0.0245 to +0.0736. The intervals for the other subsets included zero.

**Limits**

The test reused WANDS after inspecting failures. This early simulation included a historical LIRA rank bonus. The later three-component model omits that bonus.

## 18. Three components of relevance

2026-12-24 · Offline simulation · [Full study in French](V2-Trois-signaux) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/05-trois-signaux/mesures.csv) · [Reproduction](V2-Reproduction#essai-05)

**What**

Keep text and BM25F weights at 3 and 5, then change the semantic weight from 0 to 2. Use cosine similarity with BGE-small-en-v1.5 and score documents without a historical LIRA rank bonus.

**Why**

Measure what the semantic signal adds to the same lexical score.

**Result**

Adding the semantic component increased nDCG@10 by 0.0184 and 0.0207 on two sets of 1,493 queries. On the first four-corpus split, nDCG@10 went from 0.4191 to 0.4375. A stratified paired bootstrap with 10,000 resamples gave a 95% interval of +0.0149 to +0.0220. On the other split, it went from 0.4273 to 0.4480, with an interval of +0.0174 to +0.0242.

**Limits**

Known English datasets and one embedding model. The exact weights are examples. Candidate depth, score calibration and latency need native evaluation.

## 19. Lexical retrieval on eight datasets

2026-12-24 · Meilisearch CE 1.60.2 and simulations · [Full study in French](V2-Sans-vecteurs) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/06-sans-vecteurs/comparaison.csv) · [Reproduction](V2-Reproduction#essai-06)

**What**

Compare the official Meilisearch CE 1.60.2 server using two settings profiles with BM25, BM25F and a combination of coverage, ordered adjacent pairs and BM25F.

**Why**

Isolate the value of field weighting and the text score without embeddings.

**Result**

Four-task nDCG@10 was 0.2659 default, 0.3193 configured, 0.4054 BM25, 0.4195 BM25F and 0.4191 Text + Statistics. The eight test sets contain 4,764 queries. On the 1,493-query IRBench subset, the 95% interval for Text + Statistics minus BM25F was −0.0054 to +0.0047. On 237 additional synthetic WANDS prefixes the configured server scored 0.5709 against 0.4475 for the combination.

**Limits**

Only the first two methods ran on the server. The text simulation has no live prefix or typo expansion. The four-task mean does not include Amazon ESCI, SciFact, NFCorpus or FiQA.

## 20. Inferred category boosts and filters

2026-12-24 · Exploratory simulation · [Full study in French](V2-Categories) · [Measurements](https://raw.githubusercontent.com/wiki/qdequele/LIRA/artifacts/relevance/2026-12-24/07-categories/scores.csv) · [Reproduction](V2-Reproduction#essai-07)

**What**

Predict a product class using normalized class centroids or the most frequent class in the top ten lexical results. Compare a mandatory vector-predicted class with 10% score boosts.

**Why**

An inferred class may be wrong. Measure how often requiring it removes every known exact match.

**Result**

On 240 WANDS queries, nDCG@10 was 0.7376 at baseline, 0.6575 with a hard filter, 0.7473 with a vector boost and 0.7554 with a lexical boost. On 42,994 WANDS products and 601 classes, 48 of the 187 test queries with an exact match had none in the vector-predicted class. The hard filter increased empty results from one to eight. On the other 239 queries the two boosts reversed order, scoring 0.7321 for vectors and 0.7285 for lexical voting.

**Limits**

One catalog, one category field and one boost magnitude. The experiment keeps explicit filters mandatory. No conclusion on the faster predictor or the best approach for other catalogs.
