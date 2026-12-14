# State of the API

LIRA exposes the Meilisearch API of v1.60.0, plus what is listed on this page. State of 2026-12-13: LIRA `main` at `685559b38`.

## How these pages are made

- The API pages are generated from LIRA's OpenAPI file by `tools/api_reference.py`, kept in this wiki's git repository.
- The script compares it with the OpenAPI file of the commit LIRA forked from, `94a613c79` (Meilisearch v1.60.0). The two files were generated the same way, by `cargo run -p openapi-generator`.
- **`LIRA only`** marks a route, a field, a value or an error code that Meilisearch does not have.
- **`LIRA changed`** marks something both have, with a different default.
- The descriptions are those of the code. Most are Meilisearch's text.

| | Count | LIRA only |
|---|---:|---:|
| Routes | 159 | 12 |
| Launch options | 70 | 11 |
| Runtime experimental features | 16 | 0 |
| Error codes | 296 | 4 |

No route or field of Meilisearch v1.60.0 is missing from LIRA. One launch option and one error code are: `--experimental-no-edition-2024-for-settings` (`MEILI_EXPERIMENTAL_NO_EDITION_2024_FOR_SETTINGS`) and `unsupported_setting_for_legacy_indexer`, removed with the legacy indexer in [#21](https://github.com/qdequele/LIRA/pull/21). An instance started with that option does not start. The generated pages do not list what was removed.

## What only LIRA has

| Feature | Where in the API | Default | Tests |
|---|---|---|---|
| **Query-time stemming** | Setting `stemming` (`enabled`, `disableOnAttributes`), and `/indexes/{index_uid}/settings/stemming` | Off | [Search](Tests-Search-and-relevance) |
| Stemming: rank variants as exact | Setting `experimentalStemmingRankAsExact`, and its route | `false`; shown by `GET /settings` only once set | [Search](Tests-Search-and-relevance) |
| Stemming: number of variants | Setting `experimentalStemmingMaxVariants` (1 to 100), and its route | 50; shown only once set | [Search](Tests-Search-and-relevance) |
| **`byPosition` proximity precision** | Value of the `proximityPrecision` setting | `byWord`, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Rescoring of binary-quantized vectors** | Field `rescore` of an embedder | Not set | [Vector search](Tests-Vector-search) |
| **Search requests on several threads** | Launch option `--experimental-search-threads <N>` (`MEILI_EXPERIMENTAL_SEARCH_THREADS`, `experimental_search_threads`) | `0`: no pool, searches as in Meilisearch | [Search](Tests-Search-and-relevance) |
| **Parallel cache freeze** | Launch option `--experimental-parallel-cache-freeze` (`MEILI_EXPERIMENTAL_PARALLEL_CACHE_FREEZE`, `experimental_parallel_cache_freeze`) | Off: spilled entries are sorted on one thread, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Word pairs on word numbers** | Launch option `--experimental-word-pair-ids` (`MEILI_EXPERIMENTAL_WORD_PAIR_IDS`, `experimental_word_pair_ids`) | Off: pairs are compared as strings, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Index writes in key order** | Launch option `--experimental-ordered-index-writes` (`MEILI_EXPERIMENTAL_ORDERED_INDEX_WRITES`, `experimental_ordered_index_writes`) | Off: the merge and the writer behave as in Meilisearch | [Indexing](Tests-Indexing) |
| **Index batches on several indexes at once** | Launch option `--experimental-max-concurrent-index-batches <N>` (`MEILI_EXPERIMENTAL_MAX_CONCURRENT_INDEX_BATCHES`, `experimental_max_concurrent_index_batches`) | `1`: one batch at a time, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Indexing threads chosen from the search load** | Launch option `--experimental-adaptive-indexing-threads` (`MEILI_EXPERIMENTAL_ADAPTIVE_INDEXING_THREADS`, `experimental_adaptive_indexing_threads`) | Off: every batch uses the indexing thread pool built at startup, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Word caches keyed on word numbers** | Launch option `--experimental-numeric-cache-keys` (`MEILI_EXPERIMENTAL_NUMERIC_CACHE_KEYS`, `experimental_numeric_cache_keys`). Includes `--experimental-word-pair-ids` | Off: the caches of the word databases are keyed on the bytes of the words, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Leaf finger for the database writer** | Launch option `--experimental-writer-leaf-finger` (`MEILI_EXPERIMENTAL_WRITER_LEAF_FINGER`, `experimental_writer_leaf_finger`). Meant to be used with `--experimental-ordered-index-writes` | Off: each put descends from the root, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Equality-only facets without number levels** | Launch option `--experimental-equality-only-number-levels` (`MEILI_EXPERIMENTAL_EQUALITY_ONLY_NUMBER_LEVELS`, `experimental_equality_only_number_levels`) | Off: number fields filtered only for equality get facet levels, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Equality-only facets without per-document values** | Launch option `--experimental-equality-only-facet-values` (`MEILI_EXPERIMENTAL_EQUALITY_ONLY_FACET_VALUES`, `experimental_equality_only_facet_values`). Decided when an index is empty, then kept by the index | Off: every faceted field keeps its per-document values, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Documents compressed with a zstd dictionary** | Launch option `--experimental-documents-compression` (`MEILI_EXPERIMENTAL_DOCUMENTS_COMPRESSION`, `experimental_documents_compression`). Merged in [#61](https://github.com/qdequele/LIRA/pull/61). The next batch that runs the indexer on an index compresses or decompresses its documents | Off: documents are stored as obkvs, as in Meilisearch | [Storage](Tests-Storage) |
| **Documents written in id order and appended** | Launch option `--experimental-ordered-document-writes` (`MEILI_EXPERIMENTAL_ORDERED_DOCUMENT_WRITES`, `experimental_ordered_document_writes`). Open in [#65](https://github.com/qdequele/LIRA/pull/65). Works with and without `--experimental-documents-compression` | Off: the documents reach the writer in no order and are put as in Meilisearch | [Storage](Tests-Storage) |
| **`none` proximity precision** | Value `none` of the `proximityPrecision` setting. Merged in [#62](https://github.com/qdequele/LIRA/pull/62). No word pair or position database; the `proximity` rule is skipped, phrases of two words or more are refused (`invalid_search_q`), split words are not derived | `byWord`, as in Meilisearch | [Indexing](Tests-Indexing) |
| **Words by attribute only when needed** | Setting `wordAttributeIndex` (`always`, `whenNeeded`), and `/indexes/{index_uid}/settings/word-attribute-index`. Merged in [#62](https://github.com/qdequele/LIRA/pull/62). With `whenNeeded`, `word_fid_docids` and `word_prefix_fid_docids` are built only for the `attribute`, `attributeRank` and `exactness` rules, `byAttribute` and `stemming.disableOnAttributes`; `attributesToSearchOn` is otherwise refused (`invalid_search_attributes_to_search_on`) unless it lists all the searchable attributes. Error code `invalid_settings_word_attribute_index` | `always`, as in Meilisearch; shown by `GET /settings` only when `whenNeeded` | [Indexing](Tests-Indexing) |
| **Word positions only when needed** | Field `index` of the `wordPosition` setting (`always`, `whenNeeded`), through `/indexes/{index_uid}/settings` and `PATCH /indexes/{index_uid}/settings/word-position`. Merged in [#63](https://github.com/qdequele/LIRA/pull/63). With `whenNeeded`, `word_position_docids` and `word_prefix_position_docids` are built only for the `attribute`, `wordPosition` and `exactness` rules; searches are unchanged. Error code `invalid_settings_word_position`, as for `enabled` | `always`, as in Meilisearch; shown by `GET /settings` only when `whenNeeded` | [Indexing](Tests-Indexing) |

## What LIRA changes

| Change | Meilisearch | LIRA | Tests |
|---|---|---|---|
| Default of `matchingStrategy`, for search, multi-search and facet search | `last` | `frequency` | [Search](Tests-Search-and-relevance) |

`last` and `all` are unchanged and can be passed in each request.

## The list from the comparison

Every difference the script found between the two OpenAPI files:

<!-- lira-only:start -->
| Kind | What | Description | Page |
|---|---|---|---|
| Route | GET `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Get experimentalStemmingMaxVariants | [API-Settings](API-Settings) |
| Route | PUT `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Update experimentalStemmingMaxVariants | [API-Settings](API-Settings) |
| Route | DELETE `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Reset experimentalStemmingMaxVariants | [API-Settings](API-Settings) |
| Route | GET `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Get experimentalStemmingRankAsExact | [API-Settings](API-Settings) |
| Route | PUT `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Update experimentalStemmingRankAsExact | [API-Settings](API-Settings) |
| Route | DELETE `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Reset experimentalStemmingRankAsExact | [API-Settings](API-Settings) |
| Route | GET `/indexes/{index_uid}/settings/stemming` | Get stemming | [API-Settings](API-Settings) |
| Route | PATCH `/indexes/{index_uid}/settings/stemming` | Update stemming | [API-Settings](API-Settings) |
| Route | DELETE `/indexes/{index_uid}/settings/stemming` | Reset stemming | [API-Settings](API-Settings) |
| Route | GET `/indexes/{index_uid}/settings/word-attribute-index` | Get wordAttributeIndex | [API-Settings](API-Settings) |
| Route | PUT `/indexes/{index_uid}/settings/word-attribute-index` | Update wordAttributeIndex | [API-Settings](API-Settings) |
| Route | DELETE `/indexes/{index_uid}/settings/word-attribute-index` | Reset wordAttributeIndex | [API-Settings](API-Settings) |
| Value | `invalid_settings_stemming` in `Code` |  |  |
| Value | `invalid_settings_experimental_stemming_rank_as_exact` in `Code` |  |  |
| Value | `invalid_settings_experimental_stemming_max_variants` in `Code` |  |  |
| Value | `invalid_settings_word_attribute_index` in `Code` |  |  |
| Field | `quantization` in `EmbeddingSettings` |  |  |
| Field | `rescore` in `EmbeddingSettings` | When true, the full-precision vectors are kept next to the quantized ones, and vector search rescores its results with them. |  |
| Field | `oversampling` in `EmbeddingSettings` | How many neighbours a rescored search fetches for each result it returns. |  |
| Default | `matchingStrategy` in `FacetSearchQuery` | `"frequency"`, where Meilisearch has `"last"` |  |
| Value | `byPosition` in `ProximityPrecisionView` |  |  |
| Value | `none` in `ProximityPrecisionView` |  |  |
| Object | `Quantization` | How the vectors of an embedder are stored. |  |
| Default | `matchingStrategy` in `SearchQuery` | `"frequency"`, where Meilisearch has `"last"` |  |
| Default | `matchingStrategy` in `SearchQueryWithIndex` | `"frequency"`, where Meilisearch has `"last"` |  |
| Object | `StemmingSettings` | Stemming: query words also match the indexed words sharing their stem. |  |
| Object | `WordAttributeIndexView` |  |  |
| Object | `WordPositionIndexView` |  |  |
| Field | `index` in `WordPositionSettings` |  |  |
| Error code | `invalid_settings_experimental_stemming_max_variants` | The `experimentalStemmingMaxVariants` index setting value is invalid. It should be an integer between 1 and 100 or set to `null`. | [API-Error-codes](API-Error-codes) |
| Error code | `invalid_settings_experimental_stemming_rank_as_exact` | The `experimentalStemmingRankAsExact` index setting value is invalid. It should be a boolean or set to `null`. | [API-Error-codes](API-Error-codes) |
| Error code | `invalid_settings_stemming` | The `stemming` index setting value is invalid. It should be a boolean or set to `null`. | [API-Error-codes](API-Error-codes) |
| Error code | `invalid_settings_word_attribute_index` | The `wordAttributeIndex` index setting value is invalid. It should be `always` or `whenNeeded`. | [API-Error-codes](API-Error-codes) |
<!-- lira-only:end -->

## Differences outside the API description

These do not show in the OpenAPI file.

| Difference | Detail |
|---|---|
| Data file | An environment is stored in `zerodb.dat`, where Meilisearch has `data.mdb` |
| No LMDB data | LIRA does not read a Meilisearch database. An instance moves by a full reimport of documents and settings |
| Upgrades | The launch option `--upgrade-db` and the upgrade code are still there, but no upgrade from a Meilisearch database works |
| Windows | No Windows build: ZeroDB compiles on Linux and macOS only |
| `rescore` rules | It must be set before or together with `binaryQuantized`. Changing it on a quantized embedder fails with `invalid_settings_embedders`. Only the hannoy backend rescores |
| Score details | A lone keyword query on one local index no longer computes score details it does not return. The responses are the same |
| Document import progress | The step "extracting word proximity" is gone with `byWord`: its work is in "extracting words" |
| Version | `GET /version` reports `1.60.0`, as Meilisearch does. Nothing in the API says the server is LIRA |

## Not merged

One pull request is open on 2026-12-06: [#34](https://github.com/qdequele/LIRA/pull/34). It adds two embedder settings, `quantization` (`none`, `binary` or `scalar`) and `oversampling` (1 to 100, 3 by default), and lets `rescore` work with scalar quantization. The generated pages do not list them yet.

[#17](https://github.com/qdequele/LIRA/pull/17), [#18](https://github.com/qdequele/LIRA/pull/18) and [#19](https://github.com/qdequele/LIRA/pull/19) were merged on 2026-12-06 and add or remove no route, setting or launch option. #17 updates utoipa, which now writes nullable types as `Type | null` instead of `null | Type` on the generated pages. It also changes TLS behaviour: the server uses the aws-lc-rs provider, and outbound requests verify certificates with the platform verifier.
