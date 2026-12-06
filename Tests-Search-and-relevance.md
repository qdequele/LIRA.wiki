# Tests: search and relevance

| Test | Date | Result |
|---|---|---|
| Meilisearch v1.60.0 baseline in IRBench | 2026-11-06/07 | The reference the relevance changes are compared with |
| `matchingStrategy: frequency` by default | 2026-12-05 | nDCG@10 up on the five datasets, from +0.016 to +0.092 |
| Query-time stemming | 2026-12-05 | nDCG@10 up by 0.0002 to 0.0109; p50 latency up by as much as 37% |
| Search quick wins | 2026-12-05 | Mean latency of a keyword query 3.23 → 1.93 ms on TREC-COVID |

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
