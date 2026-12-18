# Tests: search and relevance

| Test | Date | Result |
|---|---|---|
| Meilisearch v1.60.0 baseline in IRBench | 2026-11-06/07 | The reference the relevance changes are compared with |
| `matchingStrategy: frequency` by default | 2026-12-05 | nDCG@10 up on the five datasets, from +0.016 to +0.092 |
| Query-time stemming | 2026-12-05 | nDCG@10 up by 0.0002 to 0.0109; p50 latency up by as much as 37% |
| Search quick wins | 2026-12-05 | Mean latency of a keyword query 3.23 → 1.93 ms on TREC-COVID |
| Search requests on several threads | 2026-12-09 | p90 down 45–60% for facets, multi-search and federated search below saturation; highest rate served unchanged |
| Search concurrency and permit handoffs | 2026-12-18 | With 24 clients, single-search p95 was 4.72 → 4.73 ms at 48 slots. For 16-query multi-search it was 15.24 → 7.18 ms at 24 clients and 12 slots, but 30.14 → 46.35 ms at 72 clients and 48 slots. A separate 72-client test at 12 slots measured 21.19 ms on the branch |

Vector search is on [Tests: vector search](Tests-Vector-search). `byPosition`, which trades search time for indexing time, is on [Tests: indexing](Tests-Indexing).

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

Merged on 2026-12-05 in [#10](https://github.com/qdequele/LIRA/pull/10) (`CHANGES.md` still says "not merged yet"). The entry of `CHANGES.md`:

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

Merged on 2026-12-09 in [#49](https://github.com/qdequele/LIRA/pull/49), off by default (`CHANGES.md` still says "not merged yet"). The entry of `CHANGES.md`:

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

Measured on 2026-12-18, local development branch based on `cd392a58c`. Unmerged.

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
