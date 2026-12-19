# Tests: vector search

| Test | Date | Result | Status |
|---|---|---|---|
| Rescoring, recall on synthetic vectors | 2026-12-05 | recall@10 0.162 → 0.343 at the default 3× oversampling | Merged, [#12](https://github.com/qdequele/LIRA/pull/12) |
| Rescoring, relevance in IRBench | 2026-12-05 | 93 to 100% of the nDCG@10 lost to binary quantization is recovered | Merged, [#12](https://github.com/qdequele/LIRA/pull/12) |
| Rescoring, latency and disk in IRBench | 2026-12-05/06 | +0 to 8% p50 over binary quantization; the index is as large as a float one | Merged, [#18](https://github.com/qdequele/LIRA/pull/18) |
| Query embedding cache | 2026-12-19 | For three texts in rotation, a cache of 16 entries reduced 15 calls to 3. Simultaneous cold misses made separate calls. | Existing option, local mock |

The storage layouts tried for vectors in ZeroDB are on [Tests: ZeroDB engine](Tests-ZeroDB-engine).

## Rescoring binary-quantized vector search

The code merged on 2026-12-05 in [#12](https://github.com/qdequele/LIRA/pull/12). Its latency and disk results were added to `CHANGES.md` on 2026-12-06 in [#18](https://github.com/qdequele/LIRA/pull/18). The entry of `CHANGES.md`:

> **Rescoring binary-quantized vector search with full-precision vectors** (`CHANGES.md`, section 5)

**What**

- A new embedder setting, `rescore` (boolean, LIRA only). When it is true and the embedder is binary quantized, the full-precision vectors are kept next to the 1-bit ones.
- hannoy (vendored) stores them under a new key kind, `Original`, in the same database as the quantized vectors and the graph: `Writer::store_originals` keeps them on insert, `Writer::prepare_changing_distance` keeps them when an existing embedder is quantized, and deleting or clearing an item removes them. `Reader::rescore` recomputes the distance of a list of candidates on the originals, and `Reader::has_originals` tells whether a store has any.
- A vector search on a quantized embedder whose stores have originals fetches 3 times more neighbours by Hamming distance, rescores them with the cosine distance on the originals, and keeps the best `limit`. The ranking scores are then cosine scores, as for a non-quantized embedder.
- Documents fetched with `retrieveVectors` return the full-precision vectors instead of the 0/1 ones.
- `rescore` must be set before or together with `binaryQuantized`. Changing it on an embedder that is already quantized fails with `invalid_settings_embedders`, because the originals are already gone or already kept.

**Why**

Taken from Qdrant: binary quantization keeps the graph small and fast to walk, but it orders close neighbours coarsely. Qdrant searches the quantized vectors with oversampling, then rescores the candidates with the original vectors, which it keeps on disk. The originals are only read for the few candidates of each search, so they can stay out of memory.

**Result**

Recall on synthetic vectors only, on a release build on macOS (2026-12-05), with hannoy's `measure_rescoring_recall` test (`cargo test --release -p hannoy measure_rescoring_recall -- --ignored --nocapture`): 20,000 vectors of 256 dimensions drawn from 64 Gaussian clusters, 200 queries from the same distribution, recall@10 against exact cosine search, one thread.

| Oversampling | Hamming only | Rescored | Time per query |
|---|---|---|---|
| 1× | 0.162 | 0.162 | 267 µs |
| 2× | 0.162 | 0.262 | 361 µs |
| **3× (the default)** | 0.162 | **0.343** | 492 µs |
| 4× | 0.162 | 0.409 | 797 µs |
| 8× | 0.162 | 0.617 | 2.19 ms |

- At the default 3×, rescoring doubles recall@10 on this data, for about 1.8 times the search time.
- Recall keeps rising with oversampling, so 3× is a starting point, not a measured optimum.
- The time per query includes the search's larger `ef` (10 times the neighbours fetched), so it overstates what the rescoring itself costs.

In the HTTP tests, three documents with the same binary quantization all score 1.0 without rescoring, with the exact match ranked last; with rescoring they rank by cosine, with cosine scores.

Relevance on real embeddings, with [IRBench](https://github.com/meilisearch/irbench) (2026-12-05):

- **Setup**:
  - Every scenario uses its bge-small-en-v1.5 vectors (384 dimensions).
  - The engine is a Docker image built from this branch, run on the `local` hardware profile (macOS, Docker).
  - Each variant is the scenario's `tuned` track plus one embedder setting:
    - `float`: no quantization.
    - `bq`: `binaryQuantized: true`, the behaviour before this change.
    - `bq + rescore`: `binaryQuantized: true` and `rescore: true`.
- **Stages**: index, relevance and score only. These runs did not measure latency or disk size.
- **Metric**: nDCG@10 over all the scenario's queries; `n` is the number of queries.

Semantic queries (`semantic` mode, nDCG@10):

| Scenario | n | float | bq | bq + rescore | Loss recovered |
|---|---|---|---|---|---|
| ecommerce/product-search | 775 | 0.5710 | 0.4950 | 0.5701 | 99% |
| knowledge-base/community-qa | 2591 | 0.3489 | 0.2698 | 0.3486 | 100% |
| knowledge-base/web-questions | 993 | 0.5476 | 0.4303 | 0.5443 | 97% |
| knowledge-base/covid-papers-abstracts | 50 | 0.7411 | 0.5549 | 0.7289 | 93% |
| knowledge-base/covid-papers | 150 | 0.5285 | 0.3909 | 0.5274 | 99% |

Hybrid queries (`hybrid` mode, nDCG@10):

| Scenario | float | bq | bq + rescore |
|---|---|---|---|
| ecommerce/product-search | 0.6309 | 0.6094 | 0.6305 |
| knowledge-base/community-qa | 0.3842 | 0.3304 | 0.3843 |
| knowledge-base/web-questions | 0.5476 | 0.4042 | 0.5443 |
| knowledge-base/covid-papers-abstracts | 0.7411 | 0.5549 | 0.7289 |
| knowledge-base/covid-papers | 0.5285 | 0.3909 | 0.5274 |

- **Loss without rescoring**: binary quantization alone loses between 0.08 and 0.19 nDCG@10 on semantic queries.
- **With rescoring**: semantic nDCG@10 is back within 0.012 of the float vectors in every scenario, which is 93% to 100% of the loss recovered. Keyword queries are the same in all three variants.
- **Smallest recovery**: the scenario with the least recovery, covid-papers-abstracts, has only 50 queries.
- **Hybrid equals semantic in three scenarios**: on web-questions, covid-papers-abstracts and covid-papers, the hybrid score equals the semantic score in every variant. These runs don't show why.

Search latency and disk size, with IRBench on AWS (2026-12-05 to 2026-12-06):

- **Setup**:
  - The same three variants and image, built on an EC2 c7i.4xlarge in eu-west-1.
  - IRBench's `aws-c7i-4xlarge` profile: the engine on cores 0-7 with 16 GB, the load generator on cores 8-11.
  - Scenarios: product-search, web-questions and community-qa.
- **Method**:
  - IRBench's perf stage: a warm-up, then every query once at concurrency 1 for latency, then 20-second steps from concurrency 1 to 64 until p99 passes 100 ms, for max QPS.
  - Page sizes 20 and 100.
  - Two passes, the second in the reverse variant order. The tables give the mean of the two.
- **Noise**: between the two passes, semantic p50 differs by less than 5% in most cells and by at most 9%. Keyword queries, which no variant changes, differ by up to about 7%.

Semantic p50 latency:

| Scenario | Page size | float | bq | bq + rescore | Rescore vs bq | Rescore vs float |
|---|---|---|---|---|---|---|
| product-search | 20 | 4.55 ms | 4.99 ms | 4.99 ms | 0% | +10% |
| product-search | 100 | 12.54 ms | 11.18 ms | 11.53 ms | +3% | −8% |
| web-questions | 20 | 6.18 ms | 6.48 ms | 6.98 ms | +8% | +13% |
| web-questions | 100 | 17.68 ms | 13.64 ms | 14.68 ms | +8% | −17% |
| community-qa | 20 | 6.37 ms | 6.54 ms | 6.44 ms | −2% | +1% |
| community-qa | 100 | 17.69 ms | 14.45 ms | 15.50 ms | +7% | −12% |

Semantic max QPS at page size 100:

| Scenario | float | bq | bq + rescore |
|---|---|---|---|
| product-search | 724 | 836 | 779 |
| web-questions | 503 | 628 | 598 |
| community-qa | 512 | 615 | 564 |

Index size on disk, first pass:

| Scenario | float | bq | bq + rescore |
|---|---|---|---|
| product-search | 688 MB | 525 MB | 700 MB |
| web-questions | 1500 MB | 916 MB | 1422 MB |
| community-qa | 1131 MB | 788 MB | 1188 MB |

- **Latency**:
  - Rescoring adds 0% to 8% to semantic p50 over bq, and costs 5% to 8% of max QPS at page size 100.
  - Some of the cells where it adds 7% to 8% are close to the noise.
- **Compared with float at page size 100**: rescoring is still 8% to 17% faster, with 8% to 19% more QPS. At page size 20 the three variants are within about 13%, and float is the fastest or tied.
- **Hybrid queries**: rescoring stays within about 6% of bq on p50. Hybrid p99 is set by the keyword side and is about the same in all three variants.
- **Disk**:
  - bq saves 24% to 39% of the float index, and rescoring gives that saving back: its index is about the size of the float one.
  - The same index differs by up to 14% between the two passes (web-questions float: 1500 MB and 1716 MB), so these sizes are accurate to about 15%.
  - Peak memory while indexing is about the same as float.
- **Not measured**: memory while serving searches. The originals share the store with the graph, so these runs do not show whether they stay out of memory.

**Limits**

- **Storage**: the originals cost 32 bits per dimension, about 33 times the 1-bit vectors (3 KB per vector at 768 dimensions). On the three IRBench scenarios, an index with rescoring is about the size of a float index: it keeps none of binary quantization's disk saving.
- **Search cost**: each search fetches 3 times more neighbours and reads their originals. On the IRBench scenarios this adds up to 8% to semantic latency over bq. Memory while serving searches is not measured.
- The oversampling factor is fixed at 3; it is not a setting or a search parameter.
- An embedder that is already quantized cannot turn rescoring on: its full-precision vectors were discarded. It needs a new embedder and new vectors.
- If a store has originals for some items but not all, the search falls back to the Hamming order for that query rather than mix the two kinds of scores. This should not happen with the setting's rules, but it is not prevented at the storage level.
- Only the hannoy backend rescores. An index still on arroy ignores the setting.
- Only searches by vector rescore. "Similar documents" (search by item) still uses the quantized vector of the item.
- The distance used for rescoring is cosine, the distance of every non-quantized embedder in LIRA.

## Check the existing query embedding cache

### What

Count calls to a local deterministic REST embedder with `--experimental-embedding-cache-entries` set to 0, 2 and 16. The default is 0. No external service or production data was used.

### Why

An application may keep seeing the same queries. Reusing the query vector can save an embedding request while allowing the result list to reflect current documents.

### Result

Measured on 2026-12-19 with the local release control from `CHANGES.md` section 31 on a 12-core Apple Silicon Mac. One temporary index per cache size, three synthetic documents with three-dimensional vectors and `semanticRatio: 1`. Count only calls made during search. The provider waited 100 ms for the concurrent test. Every group returned the same IDs and scores across the three cache settings.

| Requests | No cache | 2 entries | 16 entries |
|---|---:|---:|---:|
| Three different texts in rotation, five cycles | 15 | 15 | 3 |
| Three repetitions of a new text | 3 | 1 | 1 |
| The same three after editing documents | 3 | 0 | 0 |
| The same three after changing the embedder URL | 3 | 1 | 1 |
| Twice with the same 2,001-byte text | 2 | 2 | 2 |
| Eight simultaneous requests for an unseen text | 8 | 8 | 8 |
| The same eight again with the cache warm | 8 | 0 | 0 |

Editing the documents changed the top hit from 0 to 2 on every setting. Changing the embedder URL to a mock using another vector for that text changed the top hit to 1. This test reused query embeddings without freezing the search results.

### Limits

A narrow correctness and call-count test. It does not measure customer traffic, memory, latency or provider bills. The cache holds up to the configured entry count per distinct embedder, skips text longer than 2,000 bytes and did not combine simultaneous misses. A provider replacing the model behind an unchanged URL was not tested.
