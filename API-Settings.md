# Index settings

> Generated on 2026-12-14 from LIRA commit `7427c8503` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

The settings object is described first; every setting also has its own routes, listed after it.

## The settings object

#### Settings_Unchecked

Index settings: every option you can configure for search and index behavior.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `displayedAttributes` | array of string \| null | `["*"]` |  | Fields returned in search results. Affects only search endpoints, not get-document endpoints. |
| `searchableAttributes` | array of string \| null | `["*"]` |  | Fields searched for query words, in order of importance. Defines [attribute ranking order](https://www.meilisearch.com/docs/learn/relevancy/attribute_ranking_order). |
| `filterableAttributes` | array of [FilterableAttributesRule](#filterableattributesrule) \| null | `[]` |  | Attributes that can be used as [filters](https://www.meilisearch.com/docs/learn/filtering_and_sorting/filter_search_results) and… |
| `sortableAttributes` | array of string \| null | `[]` |  | Attributes that can be used to [sort search results](https://www.meilisearch.com/docs/learn/filtering_and_sorting/sort_search_results). |
| `foreignKeys` | array of [ForeignKey](#foreignkey) \| null |  |  | Foreign keys to use for cross-index filtering search. |
| `rankingRules` | array of string \| null | `["words", "typo", "proximity", "attributeRank", "sort", "wordPosition", "exactness"]` |  | [Ranking rules](https://www.meilisearch.com/docs/learn/relevancy/ranking_rules) in order of importance. Built-in rules and custom sort rules (`attribute:asc` or `attribute:desc`). |
| `stopWords` | array of string \| null | `[]` |  | Words ignored when present in search queries. |
| `nonSeparatorTokens` | array of string \| null | `[]` |  | Characters that are not treated as word separators. Removed from the default separator set. |
| `separatorTokens` | array of string \| null | `[]` |  | Characters that delimit words. Added on top of the default separators. |
| `dictionary` | array of string \| null | `[]` |  | Strings Meilisearch parses as a single term. Useful for names or domain terms. |
| `synonyms` | map of array of string \| null | `{}` |  | Pairs of words or phrases treated as equivalent for search. Key maps to an array of [synonyms](https://www.meilisearch.com/docs/learn/relevancy/synonyms). |
| `distinctAttribute` | string \| null |  |  | Field whose value must be unique in the returned documents. One document per distinct value. |
| `proximityPrecision` | `byWord` \| `byAttribute` \| `byPosition` **`LIRA only`** \| `none` **`LIRA only`** \| null | `"byWord"` |  | Precision for the proximity ranking rule and phrase search: `byWord` (exact distance), `byAttribute` (same attribute), `byPosition` (exact distance computed at search time) or `none` (no proximity ranking, no phrase… |
| `wordAttributeIndex` | `always` \| `whenNeeded` \| null | `"always"` | **`LIRA only`** | When the index stores the words of each attribute: `always`, or `whenNeeded` (only when the ranking rules, the proximity precision or `stemming.disableOnAttributes` use them; `attributesToSearchOn` is then refused).… |
| `typoTolerance` | [TypoSettings](#typosettings) \| null | `{"enabled": true, "minWordSizeForTypos": {"oneTypo": 5, "twoTypos": 9}, "disableOnWords": [], "disableOnAttributes": [], "disableOnNumbers": false}` |  | [Typo tolerance](https://www.meilisearch.com/docs/learn/relevancy/typo_tolerance_settings): enable/disable, minimum word length for typos, and where to disable it. |
| `wordPosition` | [WordPositionSettings](#wordpositionsettings) \| null | `{"enabled": true}` |  | [Word position](https://www.meilisearch.com/docs/learn/relevancy/word_pisition_settings): enabled/disabled. |
| `faceting` | [FacetingSettings](#facetingsettings) \| null | `{"maxValuesPerFacet": 100, "sortFacetValuesBy": {"*": "alpha"}}` |  | Related to [faceting](https://www.meilisearch.com/docs/learn/filtering_and_sorting/search_with_facet_filters): max facet values per facet and how facet values are sorted. |
| `pagination` | [PaginationSettings](#paginationsettings) \| null | `{"maxTotalHits": 1000}` |  | Related to [pagination](https://www.meilisearch.com/docs/guides/front_end/pagination): maximum number of results a search can return. |
| `embedders` | map of [EmbeddingSettings](#embeddingsettings) \| null | `{}` |  | [Embedders](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search) used for semantic and [hybrid… |
| `searchCutoffMs` | integer \| null |  |  | Maximum duration of a search in milliseconds. If reached, the search stops and returns results computed so far. When null, 1500 ms is used. |
| `localizedAttributes` | array of [LocalizedAttributesRuleView](#localizedattributesruleview) \| null | `[]` |  | Locales and attribute patterns for [language-specific tokenization](https://www.meilisearch.com/docs/learn/resources/language). Affects searchable, filterable, and sortable attributes. |
| `facetSearch` | boolean \| null | `true` |  | When true, [facet search](https://www.meilisearch.com/docs/learn/filtering_and_sorting/search_with_facet_filters) is enabled. When false, the facet-search endpoint is disabled. |
| `prefixSearch` | `indexingTime` \| `disabled` \| null | `"indexingTime"` |  | When to compute prefix matches: `indexingTime` or `disabled`. `disabled` speeds up indexing but reduces relevancy. |
| `stemming` | [StemmingSettings](#stemmingsettings) \| null | `{"enabled": false, "disableOnAttributes": []}` | **`LIRA only`** | Stemming: enable/disable it, and the attributes where it is disabled. Query words then also match the indexed words sharing their stem, e.g. `running` also matches `run` and `runs`. |
| `experimentalStemmingRankAsExact` | boolean \| null | `false` | **`LIRA only`** | Experimental: when true, the words sharing their stem with a query word rank like the query word itself instead of like the words one typo away from it. |
| `experimentalStemmingMaxVariants` | integer \| null | `50` | **`LIRA only`** | Experimental: the maximum number of words sharing its stem a query word is expanded with, between 1 and 100. When there are more, the words found in the most documents are kept. |
| `chat` | [ChatSettings](#chatsettings) \| null | `{}` |  | [Chat (conversation)](https://www.meilisearch.com/docs/learn/chat/getting_started_with_chat) settings: index description, document template, and search parameters used when the LLM queries this index. |

#### FilterableAttributesRule

A rule declaring which attributes can be used for filtering and faceting.

One of: [FilterableAttributesPatterns](#filterableattributespatterns) | string

#### ForeignKey

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `foreignIndexUid` (required) | string |  |  |  |
| `fieldName` (required) | string |  |  |  |

#### TypoSettings

Typo tolerance: how spelling mistakes in queries are handled.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `enabled` | boolean \| null | `true` |  | When true, typo tolerance is enabled. When false, only exact matches are returned. |
| `minWordSizeForTypos` | [MinWordSizeTyposSetting](#minwordsizetypossetting) \| null | `{"oneTypo": 5, "twoTypos": 9}` |  | Minimum word length before typos are allowed. Contains `oneTypo` (min length for 1 typo) and `twoTypos` (min length for 2 typos). |
| `disableOnWords` | array of string \| null | `[]` |  | Words for which typo tolerance is disabled. Use for brand names or terms that must match exactly. |
| `disableOnAttributes` | array of string \| null | `[]` |  | Attributes for which typo tolerance is disabled. Those attributes only return exact matches. Useful for fields like product codes or IDs. |
| `disableOnNumbers` | boolean \| null | `false` |  | When true, typo tolerance is disabled on numeric tokens. |

#### WordPositionSettings

Word position: how position of words in fields are handled.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `enabled` | boolean \| null | `true` |  | When true, the position of words in documents fields is taken into account. |
| `index` | `always` \| `whenNeeded` \| null | `"always"` | **`LIRA only`** | When the index stores the positions of the words: `always`, or `whenNeeded` (only when the `attribute`, `wordPosition` or `exactness` ranking rule reads them). Shown only when it is `whenNeeded`. |

#### FacetingSettings

Faceting: maximum number of facet values and how they are sorted.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `maxValuesPerFacet` | integer \| null | `100` |  | Maximum number of facet values returned per facet. Values are sorted in ascending lexicographical order. |
| `sortFacetValuesBy` | map of `alpha` \| `count` \| `sampledCount` \| null | `{"*": "alpha"}` |  | Sort order per facet: by descending count (`count`) or ascending alphanumeric (`alpha`). Key `*` applies to all facets. |

#### PaginationSettings

Pagination: cap on how many results a search can return.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `maxTotalHits` | integer \| null | `1000` |  | Maximum number of search results Meilisearch can return. Limit and offset cannot go beyond this value. |

#### EmbeddingSettings

Embedder configuration for [AI-powered / hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search).

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `source` | `openAi` \| `huggingFace` \| `ollama` \| `userProvided` \| `rest` \| `composite` \| null | `"openAi"` |  | Embedding provider. |
| `model` | string \| null |  |  | Model name. |
| `revision` | string \| null |  |  | Model revision (e.g. Hugging Face commit SHA). |
| `pooling` | `useModel` \| `forceCls` \| `forceMean` \| null | `"useModel"` |  | Pooling method when computing embedding locally. |
| `apiKey` | string \| null |  |  | API key sent to the embedder. |
| `dimensions` | integer \| null |  |  | Number of dimensions of the embedding vectors. |
| `binaryQuantized` | boolean \| null |  |  | When true, vectors are stored as 1-bit (smaller, faster, less precise). |
| `quantization` | `none` \| `binary` \| `scalar` \| null |  | **`LIRA only`** | How the vectors are stored. |
| `rescore` | boolean \| null |  | **`LIRA only`** | When true, the full-precision vectors are kept next to the quantized ones, and vector search rescores its results with them. |
| `oversampling` | number \| null |  | **`LIRA only`** | How many neighbours a rescored search fetches for each result it returns. |
| `documentTemplate` | string \| null |  |  | [Liquid template](https://shopify.github.io/liquid/) to build the text sent to the embedder for each document. |
| `documentTemplateMaxBytes` | integer \| null | `400` |  | Max size in bytes of the rendered document template. |
| `url` | string \| null |  |  | URL of the embedder API. |
| `indexingFragments` | map of any \| null | `{}` |  | Fragments (with [Liquid](https://shopify.github.io/liquid/)) sent to the embedder at indexing time. |
| `searchFragments` | map of any \| null | `{}` |  | Fragments (with [Liquid](https://shopify.github.io/liquid/)) sent to the embedder at search time. |
| `request` | any |  |  | Request body template for `rest` embedder. |
| `response` | any |  |  | Response template for `rest` embedder. |
| `headers` | map of string \| null |  |  | Extra HTTP headers sent to the embedder. |
| `searchEmbedder` | [SubEmbeddingSettings](#subembeddingsettings) \| null |  |  | Embedder used at search time when using a composite embedder. |
| `indexingEmbedder` | [SubEmbeddingSettings](#subembeddingsettings) \| null |  |  | Embedder used at indexing time when using a composite embedder. |
| `distribution` | [DistributionShift](#distributionshift) \| null |  |  | Affine transform (mean, sigma) applied to the semantic score to make it more comparable with the ranking score. |

#### LocalizedAttributesRuleView

Defines a rule for associating specific locales (languages) with attributes. This allows Meilisearch to use language-specific tokenization and processing for matched attributes, improving search quality for multilingual content.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `attributePatterns` (required) | array of string |  |  | Patterns to match attribute names. Use `*` as a wildcard to match any characters. |
| `locales` (required) | array of `af` \| `ak` \| `am` \| `ar` \| `az` \| `be` \| `bn` \| `bg` \| `ca` \| `cs` \| `da` \| `de` \| `cy` \| `el` \| `en` \| `eo` \| `et` \| `fi` \| `fr` \| `gu` \| `he` \| `hi` \| `hr` \| `hu` \| `hy` \| `id` \| `it` \| `jv` \| `ja` \| `kn` \| `ka` \| `km` \| `ko` \| `la` \| `lv` \| `lt` \| `ml` \| `mr` \| `mk` \| `my` \| `ne` \| `nl` \| `nb` \| `or` \| `pa` \| `fa` \| `pl` \| `pt` \| `ro` \| `ru` \| `si` \| `sk` \| `sl` \| `sn` \| `es` \| `sr` \| `sv` \| `ta` \| `te` \| `tl` \| `th` \| `tk` \| `tr` \| `uk` \| `ur` \| `uz` \| `vi` \| `yi` \| `zh` \| `zu` \| `afr` \| `aka` \| `amh` \| `ara` \| `aze` \| `bel` \| `ben` \| `bul` \| `cat` \| `ces` \| `dan` \| `deu` \| `cym` \| `ell` \| `eng` \| `epo` \| `est` \| `fin` \| `fra` \| `guj` \| `heb` \| `hin` \| `hrv` \| `hun` \| `hye` \| `ind` \| `ita` \| `jav` \| `jpn` \| `kan` \| `kat` \| `khm` \| `kor` \| `lat` \| `lav` \| `lit` \| `mal` \| `mar` \| `mkd` \| `mya` \| `nep` \| `nld` \| `nob` \| `ori` \| `pan` \| `pes` \| `pol` \| `por` \| `ron` \| `rus` \| `sin` \| `slk` \| `slv` \| `sna` \| `spa` \| `srp` \| `swe` \| `tam` \| `tel` \| `tgl` \| `tha` \| `tuk` \| `tur` \| `ukr` \| `urd` \| `uzb` \| `vie` \| `yid` \| `zho` \| `zul` \| `cmn` |  |  | The list of locales (languages) to apply to matching attributes. When these attributes are indexed, Meilisearch will use language-specific tokenization rules. |

#### StemmingSettings

**`LIRA only`**

Stemming: query words also match the indexed words sharing their stem.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `enabled` | boolean \| null | `false` |  | When true, query words also match the indexed words sharing their stem, e.g. `running` also matches `run` and `runs`. Words are stemmed in the locales declared in `localizedAttributes`, or in English when it is empty. |
| `disableOnAttributes` | array of string \| null | `[]` |  | Attributes for which stemming is disabled. In those attributes, query words only match the words themselves. Useful for fields like names or codes. |

#### ChatSettings

[Chat (conversation)](https://www.meilisearch.com/docs/learn/chat/getting_started_with_chat) settings: how the index is described to the LLM and how it is queried.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `description` | string \| null | `""` |  | Index description shown to the LLM so it can decide when and how to query this index. |
| `documentTemplate` | string \| null |  |  | Liquid template that defines the text sent to the LLM for each document. |
| `documentTemplateMaxBytes` | integer \| null | `400` |  | Maximum size in bytes of the rendered document template. Longer text is truncated. |
| `searchParameters` | [ChatSearchParams](#chatsearchparams) \| null | `{}` |  | Search parameters used when the LLM queries this index (`hybrid`, `limit`, `sort`, `distinct`, etc.). |

#### FilterableAttributesPatterns

Defines a set of attribute patterns with specific filtering and faceting features. This allows fine-grained control over which operations are allowed on matched attributes.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `attributePatterns` (required) | array of string |  |  | Patterns to match attribute names. Use `*` as a wildcard to match any characters. |
| `features` | [FilterableAttributesFeatures](#filterableattributesfeatures) |  |  | The filtering and faceting features enabled for attributes matching these patterns. If not specified, defaults to equality filtering enabled. |

#### MinWordSizeTyposSetting

Minimum word length required before typos are allowed.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `oneTypo` | integer \| null | `5` |  | Minimum word length to accept one typo. Shorter words must match exactly. |
| `twoTypos` | integer \| null | `9` |  | Minimum word length to accept two typos. Must be greater than or equal to `oneTypo`. |

#### SubEmbeddingSettings

Sub-embedder config for composite embedders. Used by `indexingEmbedder` (vectorize documents at index time) and `searchEmbedder` (vectorize queries at search time). Same fields as a top-level embedder, except no `binaryQuantized`, `distribution`, `documentTemplate`/`documentTemplateMaxBytes` for searchEmbedder.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `source` | `openAi` \| `huggingFace` \| `ollama` \| `userProvided` \| `rest` \| `composite` \| null | `"openAi"` |  | Embedding provider. |
| `model` | string \| null |  |  | Model name. |
| `revision` | string \| null |  |  | Model revision (e.g. Hugging Face commit SHA). |
| `pooling` | `useModel` \| `forceCls` \| `forceMean` \| null | `"useModel"` |  | Pooling method when computing embedding locally. |
| `apiKey` | string \| null |  |  | API key sent to the embedder. |
| `dimensions` | integer \| null |  |  | Number of dimensions of the embedding vectors. |
| `documentTemplate` | string \| null |  |  | [Liquid template](https://shopify.github.io/liquid/) to build the text sent to the embedder for each document. |
| `documentTemplateMaxBytes` | integer \| null | `400` |  | Max size in bytes of the rendered document template. |
| `url` | string \| null |  |  | URL of the embedder API. |
| `indexingFragments` | map of any \| null | `{}` |  | Fragments (with [Liquid](https://shopify.github.io/liquid/)) sent to the embedder at indexing time. |
| `searchFragments` | map of any \| null | `{}` |  | Fragments (with [Liquid](https://shopify.github.io/liquid/)) sent to the embedder at search time. |
| `request` | any |  |  | Request body template for `rest` embedder. |
| `response` | any |  |  | Response template for `rest` embedder. |
| `headers` | map of string \| null |  |  | Extra HTTP headers sent to the embedder. |

#### DistributionShift

Describes the mean and sigma of distribution of embedding similarity in the embedding space.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `current_mean` (required) | number |  |  | Value where the results are "packed". |
| `current_sigma` (required) | number |  |  | standard deviation of a similarity score. |

#### ChatSearchParams

Search parameters applied when the LLM queries this index.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `hybrid` | [HybridQuery](#hybridquery) \| null |  |  | Hybrid search: mix of keyword and semantic search. Requires an embedder (set via `embedder` and optionally `semanticRatio`). |
| `limit` | integer \| null |  |  | Maximum number of documents returned per search performed by the LLM. |
| `sort` | array of string \| null |  |  | Sort order: array of strings like `attribute:asc` or `attribute:desc`. |
| `distinct` | string \| null |  |  | Attribute used to return at most one document per distinct value. |
| `matchingStrategy` | `last` \| `all` \| `frequency` \| null |  |  | How query terms are matched: `last`, `all`, or `frequency`. |
| `attributesToSearchOn` | array of string \| null |  |  | Attributes on which to run the search. If unset, all searchable attributes are used. |
| `rankingScoreThreshold` | number \| null |  |  | Minimum ranking score (0.0–1.0) for a document to be included. Lower scores are excluded. |

#### FilterableAttributesFeatures

Controls which filtering and faceting operations are enabled for matching attributes. This allows restricting certain operations on specific fields for security or performance reasons.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `facetSearch` | boolean | `false` |  | When `true`, allows searching within facet values for matching attributes. This enables the facet search feature which lets users search for specific facet values. |
| `filter` | [FilterFeatures](#filterfeatures) |  |  | Controls which filter operators are allowed for matching attributes. |

#### HybridQuery

Hybrid search: balance between keyword and semantic search.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `semanticRatio` | number | `0.5` |  | Balance between keyword (0.0) and semantic (1.0) search. |
| `embedder` (required) | string |  |  | Name of the embedder used for hybrid search. Must match an embedder configured in the index settings. |

#### FilterFeatures

Controls which filter operators are allowed for an attribute. This provides fine-grained control over filtering capabilities.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `equality` | boolean | `true` |  | When `true`, enables equality operators: `=`, `!=`, and `IN`. These allow filtering for exact matches or membership in a set of values. Also enables `IS EMPTY`, `IS NULL`, and `EXISTS` operators. |
| `comparison` | boolean | `false` |  | When `true`, enables comparison operators: `<`, `>`, `<=`, `>=`, and `TO` (range). These allow filtering based on numeric or string comparisons. |

## Routes

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes/{index_uid}/settings` | List all settings |  |
| PATCH | `/indexes/{index_uid}/settings` | Update all settings |  |
| DELETE | `/indexes/{index_uid}/settings` | Reset all settings |  |
| GET | `/indexes/{index_uid}/settings/chat` | Get chat |  |
| PATCH | `/indexes/{index_uid}/settings/chat` | Update chat |  |
| DELETE | `/indexes/{index_uid}/settings/chat` | Reset chat |  |
| GET | `/indexes/{index_uid}/settings/dictionary` | Get dictionary |  |
| PUT | `/indexes/{index_uid}/settings/dictionary` | Update dictionary |  |
| DELETE | `/indexes/{index_uid}/settings/dictionary` | Reset dictionary |  |
| GET | `/indexes/{index_uid}/settings/displayed-attributes` | Get displayedAttributes |  |
| PUT | `/indexes/{index_uid}/settings/displayed-attributes` | Update displayedAttributes |  |
| DELETE | `/indexes/{index_uid}/settings/displayed-attributes` | Reset displayedAttributes |  |
| GET | `/indexes/{index_uid}/settings/distinct-attribute` | Get distinctAttribute |  |
| PUT | `/indexes/{index_uid}/settings/distinct-attribute` | Update distinctAttribute |  |
| DELETE | `/indexes/{index_uid}/settings/distinct-attribute` | Reset distinctAttribute |  |
| GET | `/indexes/{index_uid}/settings/embedders` | Get embedders |  |
| PATCH | `/indexes/{index_uid}/settings/embedders` | Update embedders |  |
| DELETE | `/indexes/{index_uid}/settings/embedders` | Reset embedders |  |
| GET | `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Get experimentalStemmingMaxVariants | **`LIRA only`** |
| PUT | `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Update experimentalStemmingMaxVariants | **`LIRA only`** |
| DELETE | `/indexes/{index_uid}/settings/experimental-stemming-max-variants` | Reset experimentalStemmingMaxVariants | **`LIRA only`** |
| GET | `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Get experimentalStemmingRankAsExact | **`LIRA only`** |
| PUT | `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Update experimentalStemmingRankAsExact | **`LIRA only`** |
| DELETE | `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact` | Reset experimentalStemmingRankAsExact | **`LIRA only`** |
| GET | `/indexes/{index_uid}/settings/facet-search` | Get facetSearch |  |
| PUT | `/indexes/{index_uid}/settings/facet-search` | Update facetSearch |  |
| DELETE | `/indexes/{index_uid}/settings/facet-search` | Reset facetSearch |  |
| GET | `/indexes/{index_uid}/settings/faceting` | Get faceting |  |
| PATCH | `/indexes/{index_uid}/settings/faceting` | Update faceting |  |
| DELETE | `/indexes/{index_uid}/settings/faceting` | Reset faceting |  |
| GET | `/indexes/{index_uid}/settings/filterable-attributes` | Get filterableAttributes |  |
| PUT | `/indexes/{index_uid}/settings/filterable-attributes` | Update filterableAttributes |  |
| DELETE | `/indexes/{index_uid}/settings/filterable-attributes` | Reset filterableAttributes |  |
| GET | `/indexes/{index_uid}/settings/foreign-keys` | Get foreignKeys |  |
| PUT | `/indexes/{index_uid}/settings/foreign-keys` | Update foreignKeys |  |
| DELETE | `/indexes/{index_uid}/settings/foreign-keys` | Reset foreignKeys |  |
| GET | `/indexes/{index_uid}/settings/localized-attributes` | Get localizedAttributes |  |
| PUT | `/indexes/{index_uid}/settings/localized-attributes` | Update localizedAttributes |  |
| DELETE | `/indexes/{index_uid}/settings/localized-attributes` | Reset localizedAttributes |  |
| GET | `/indexes/{index_uid}/settings/non-separator-tokens` | Get nonSeparatorTokens |  |
| PUT | `/indexes/{index_uid}/settings/non-separator-tokens` | Update nonSeparatorTokens |  |
| DELETE | `/indexes/{index_uid}/settings/non-separator-tokens` | Reset nonSeparatorTokens |  |
| GET | `/indexes/{index_uid}/settings/pagination` | Get pagination |  |
| PATCH | `/indexes/{index_uid}/settings/pagination` | Update pagination |  |
| DELETE | `/indexes/{index_uid}/settings/pagination` | Reset pagination |  |
| GET | `/indexes/{index_uid}/settings/prefix-search` | Get prefixSearch |  |
| PUT | `/indexes/{index_uid}/settings/prefix-search` | Update prefixSearch |  |
| DELETE | `/indexes/{index_uid}/settings/prefix-search` | Reset prefixSearch |  |
| GET | `/indexes/{index_uid}/settings/proximity-precision` | Get proximityPrecision |  |
| PUT | `/indexes/{index_uid}/settings/proximity-precision` | Update proximityPrecision |  |
| DELETE | `/indexes/{index_uid}/settings/proximity-precision` | Reset proximityPrecision |  |
| GET | `/indexes/{index_uid}/settings/ranking-rules` | Get rankingRules |  |
| PUT | `/indexes/{index_uid}/settings/ranking-rules` | Update rankingRules |  |
| DELETE | `/indexes/{index_uid}/settings/ranking-rules` | Reset rankingRules |  |
| GET | `/indexes/{index_uid}/settings/search-cutoff-ms` | Get searchCutoffMs |  |
| PUT | `/indexes/{index_uid}/settings/search-cutoff-ms` | Update searchCutoffMs |  |
| DELETE | `/indexes/{index_uid}/settings/search-cutoff-ms` | Reset searchCutoffMs |  |
| GET | `/indexes/{index_uid}/settings/searchable-attributes` | Get searchableAttributes |  |
| PUT | `/indexes/{index_uid}/settings/searchable-attributes` | Update searchableAttributes |  |
| DELETE | `/indexes/{index_uid}/settings/searchable-attributes` | Reset searchableAttributes |  |
| GET | `/indexes/{index_uid}/settings/separator-tokens` | Get separatorTokens |  |
| PUT | `/indexes/{index_uid}/settings/separator-tokens` | Update separatorTokens |  |
| DELETE | `/indexes/{index_uid}/settings/separator-tokens` | Reset separatorTokens |  |
| GET | `/indexes/{index_uid}/settings/sortable-attributes` | Get sortableAttributes |  |
| PUT | `/indexes/{index_uid}/settings/sortable-attributes` | Update sortableAttributes |  |
| DELETE | `/indexes/{index_uid}/settings/sortable-attributes` | Reset sortableAttributes |  |
| GET | `/indexes/{index_uid}/settings/stemming` | Get stemming | **`LIRA only`** |
| PATCH | `/indexes/{index_uid}/settings/stemming` | Update stemming | **`LIRA only`** |
| DELETE | `/indexes/{index_uid}/settings/stemming` | Reset stemming | **`LIRA only`** |
| GET | `/indexes/{index_uid}/settings/stop-words` | Get stopWords |  |
| PUT | `/indexes/{index_uid}/settings/stop-words` | Update stopWords |  |
| DELETE | `/indexes/{index_uid}/settings/stop-words` | Reset stopWords |  |
| GET | `/indexes/{index_uid}/settings/synonyms` | Get synonyms |  |
| PUT | `/indexes/{index_uid}/settings/synonyms` | Update synonyms |  |
| DELETE | `/indexes/{index_uid}/settings/synonyms` | Reset synonyms |  |
| GET | `/indexes/{index_uid}/settings/typo-tolerance` | Get typoTolerance |  |
| PATCH | `/indexes/{index_uid}/settings/typo-tolerance` | Update typoTolerance |  |
| DELETE | `/indexes/{index_uid}/settings/typo-tolerance` | Reset typoTolerance |  |
| GET | `/indexes/{index_uid}/settings/word-attribute-index` | Get wordAttributeIndex | **`LIRA only`** |
| PUT | `/indexes/{index_uid}/settings/word-attribute-index` | Update wordAttributeIndex | **`LIRA only`** |
| DELETE | `/indexes/{index_uid}/settings/word-attribute-index` | Reset wordAttributeIndex | **`LIRA only`** |
| GET | `/indexes/{index_uid}/settings/word-position` | Get wordPosition |  |
| PATCH | `/indexes/{index_uid}/settings/word-position` | Update wordPosition |  |
| DELETE | `/indexes/{index_uid}/settings/word-position` | Reset wordPosition |  |

## Settings

### GET `/indexes/{index_uid}/settings`

**List all settings.** 

Returns all settings of the index. Each setting is returned with its current value or the default if not set.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings`

**Update all settings.** 

Updates one or more settings for the index. Only the fields sent in the body are changed. Pass null for a setting to reset it to its default. If the index does not exist, it is created.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [Settings_Unchecked](#settings_unchecked)

### DELETE `/indexes/{index_uid}/settings`

**Reset all settings.** 

Resets all settings of the index to their default values.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/chat`

**Get chat.** 

Returns the current value of the `chat` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/chat`

**Update chat.** 

Updates the `chat` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [ChatSettings](#chatsettings)

### DELETE `/indexes/{index_uid}/settings/chat`

**Reset chat.** 

Resets the `chat` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/dictionary`

**Get dictionary.** 

Returns the current value of the `dictionary` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/dictionary`

**Update dictionary.** 

Updates the `dictionary` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/dictionary`

**Reset dictionary.** 

Resets the `dictionary` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/displayed-attributes`

**Get displayedAttributes.** 

Returns the current value of the `displayedAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/displayed-attributes`

**Update displayedAttributes.** 

Updates the `displayedAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/displayed-attributes`

**Reset displayedAttributes.** 

Resets the `displayedAttributes` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/distinct-attribute`

**Get distinctAttribute.** 

Returns the current value of the `distinctAttribute` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/distinct-attribute`

**Update distinctAttribute.** 

Updates the `distinctAttribute` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`text/plain`): string

### DELETE `/indexes/{index_uid}/settings/distinct-attribute`

**Reset distinctAttribute.** 

Resets the `distinctAttribute` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/embedders`

**Get embedders.** 

Returns the current value of the `embedders` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/embedders`

**Update embedders.** 

Updates the `embedders` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): map of [SettingEmbeddingSettings](#settingembeddingsettings)

### DELETE `/indexes/{index_uid}/settings/embedders`

**Reset embedders.** 

Resets the `embedders` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/experimental-stemming-max-variants`

**Get experimentalStemmingMaxVariants.** **`LIRA only`**

Returns the current value of the `experimentalStemmingMaxVariants` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/experimental-stemming-max-variants`

**Update experimentalStemmingMaxVariants.** **`LIRA only`**

Updates the `experimentalStemmingMaxVariants` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`text/plain`): integer

### DELETE `/indexes/{index_uid}/settings/experimental-stemming-max-variants`

**Reset experimentalStemmingMaxVariants.** **`LIRA only`**

Resets the `experimentalStemmingMaxVariants` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact`

**Get experimentalStemmingRankAsExact.** **`LIRA only`**

Returns the current value of the `experimentalStemmingRankAsExact` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact`

**Update experimentalStemmingRankAsExact.** **`LIRA only`**

Updates the `experimentalStemmingRankAsExact` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`text/plain`): boolean

### DELETE `/indexes/{index_uid}/settings/experimental-stemming-rank-as-exact`

**Reset experimentalStemmingRankAsExact.** **`LIRA only`**

Resets the `experimentalStemmingRankAsExact` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/facet-search`

**Get facetSearch.** 

Returns the current value of the `facetSearch` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/facet-search`

**Update facetSearch.** 

Updates the `facetSearch` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`text/plain`): boolean

### DELETE `/indexes/{index_uid}/settings/facet-search`

**Reset facetSearch.** 

Resets the `facetSearch` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/faceting`

**Get faceting.** 

Returns the current value of the `faceting` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/faceting`

**Update faceting.** 

Updates the `faceting` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [FacetingSettings](#facetingsettings)

### DELETE `/indexes/{index_uid}/settings/faceting`

**Reset faceting.** 

Resets the `faceting` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/filterable-attributes`

**Get filterableAttributes.** 

Returns the current value of the `filterableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/filterable-attributes`

**Update filterableAttributes.** 

Updates the `filterableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of [FilterableAttributesRule](#filterableattributesrule)

### DELETE `/indexes/{index_uid}/settings/filterable-attributes`

**Reset filterableAttributes.** 

Resets the `filterableAttributes` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/foreign-keys`

**Get foreignKeys.** 

Returns the current value of the `foreignKeys` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/foreign-keys`

**Update foreignKeys.** 

Updates the `foreignKeys` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of [ForeignKey](#foreignkey)

### DELETE `/indexes/{index_uid}/settings/foreign-keys`

**Reset foreignKeys.** 

Resets the `foreignKeys` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/localized-attributes`

**Get localizedAttributes.** 

Returns the current value of the `localizedAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/localized-attributes`

**Update localizedAttributes.** 

Updates the `localizedAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of [LocalizedAttributesRuleView](#localizedattributesruleview)

### DELETE `/indexes/{index_uid}/settings/localized-attributes`

**Reset localizedAttributes.** 

Resets the `localizedAttributes` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/non-separator-tokens`

**Get nonSeparatorTokens.** 

Returns the current value of the `nonSeparatorTokens` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/non-separator-tokens`

**Update nonSeparatorTokens.** 

Updates the `nonSeparatorTokens` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/non-separator-tokens`

**Reset nonSeparatorTokens.** 

Resets the `nonSeparatorTokens` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/pagination`

**Get pagination.** 

Returns the current value of the `pagination` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/pagination`

**Update pagination.** 

Updates the `pagination` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [PaginationSettings](#paginationsettings)

### DELETE `/indexes/{index_uid}/settings/pagination`

**Reset pagination.** 

Resets the `pagination` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/prefix-search`

**Get prefixSearch.** 

Returns the current value of the `prefixSearch` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/prefix-search`

**Update prefixSearch.** 

Updates the `prefixSearch` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): `indexingTime` | `disabled`

### DELETE `/indexes/{index_uid}/settings/prefix-search`

**Reset prefixSearch.** 

Resets the `prefixSearch` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/proximity-precision`

**Get proximityPrecision.** 

Returns the current value of the `proximityPrecision` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/proximity-precision`

**Update proximityPrecision.** 

Updates the `proximityPrecision` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): `byWord` | `byAttribute` | `byPosition` **`LIRA only`** | `none` **`LIRA only`**

### DELETE `/indexes/{index_uid}/settings/proximity-precision`

**Reset proximityPrecision.** 

Resets the `proximityPrecision` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/ranking-rules`

**Get rankingRules.** 

Returns the current value of the `rankingRules` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/ranking-rules`

**Update rankingRules.** 

Updates the `rankingRules` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of [RankingRuleView](#rankingruleview)

### DELETE `/indexes/{index_uid}/settings/ranking-rules`

**Reset rankingRules.** 

Resets the `rankingRules` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/search-cutoff-ms`

**Get searchCutoffMs.** 

Returns the current value of the `searchCutoffMs` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/search-cutoff-ms`

**Update searchCutoffMs.** 

Updates the `searchCutoffMs` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`text/plain`): integer

### DELETE `/indexes/{index_uid}/settings/search-cutoff-ms`

**Reset searchCutoffMs.** 

Resets the `searchCutoffMs` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/searchable-attributes`

**Get searchableAttributes.** 

Returns the current value of the `searchableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/searchable-attributes`

**Update searchableAttributes.** 

Updates the `searchableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/searchable-attributes`

**Reset searchableAttributes.** 

Resets the `searchableAttributes` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/separator-tokens`

**Get separatorTokens.** 

Returns the current value of the `separatorTokens` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/separator-tokens`

**Update separatorTokens.** 

Updates the `separatorTokens` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/separator-tokens`

**Reset separatorTokens.** 

Resets the `separatorTokens` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/sortable-attributes`

**Get sortableAttributes.** 

Returns the current value of the `sortableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/sortable-attributes`

**Update sortableAttributes.** 

Updates the `sortableAttributes` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/sortable-attributes`

**Reset sortableAttributes.** 

Resets the `sortableAttributes` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/stemming`

**Get stemming.** **`LIRA only`**

Returns the current value of the `stemming` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/stemming`

**Update stemming.** **`LIRA only`**

Updates the `stemming` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [StemmingSettings](#stemmingsettings)

### DELETE `/indexes/{index_uid}/settings/stemming`

**Reset stemming.** **`LIRA only`**

Resets the `stemming` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/stop-words`

**Get stopWords.** 

Returns the current value of the `stopWords` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/stop-words`

**Update stopWords.** 

Updates the `stopWords` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): array of string

### DELETE `/indexes/{index_uid}/settings/stop-words`

**Reset stopWords.** 

Resets the `stopWords` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/synonyms`

**Get synonyms.** 

Returns the current value of the `synonyms` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/synonyms`

**Update synonyms.** 

Updates the `synonyms` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): map of array of string

### DELETE `/indexes/{index_uid}/settings/synonyms`

**Reset synonyms.** 

Resets the `synonyms` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/typo-tolerance`

**Get typoTolerance.** 

Returns the current value of the `typoTolerance` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/typo-tolerance`

**Update typoTolerance.** 

Updates the `typoTolerance` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [TypoSettings](#typosettings)

### DELETE `/indexes/{index_uid}/settings/typo-tolerance`

**Reset typoTolerance.** 

Resets the `typoTolerance` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/word-attribute-index`

**Get wordAttributeIndex.** **`LIRA only`**

Returns the current value of the `wordAttributeIndex` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PUT `/indexes/{index_uid}/settings/word-attribute-index`

**Update wordAttributeIndex.** **`LIRA only`**

Updates the `wordAttributeIndex` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): `always` | `whenNeeded`

### DELETE `/indexes/{index_uid}/settings/word-attribute-index`

**Reset wordAttributeIndex.** **`LIRA only`**

Resets the `wordAttributeIndex` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### GET `/indexes/{index_uid}/settings/word-position`

**Get wordPosition.** 

Returns the current value of the `wordPosition` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}/settings/word-position`

**Update wordPosition.** 

Updates the `wordPosition` setting for the index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [WordPositionSettings](#wordpositionsettings)

### DELETE `/indexes/{index_uid}/settings/word-position`

**Reset wordPosition.** 

Resets the `wordPosition` setting to its default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

## Other objects

#### SettingEmbeddingSettings

Configuration for one [embedder](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search) used for semantic and hybrid search.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `inner` | object \| null |  |  | Embedder configuration for [AI-powered / hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search). |

#### RankingRuleView

A single ranking rule.

One of: `words` | `typo` | `proximity` | `attribute` | `attributeRank` | `wordPosition` | `sort` | `exactness` | object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `asc` (required) | string |  |  | Sorted by the increasing value of the field specified. |

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `desc` (required) | string |  |  | Sorted by the decreasing value of the field specified. |
