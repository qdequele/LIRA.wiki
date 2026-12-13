# Search routes

> Generated on 2026-12-13 from LIRA commit `cbc3595cd (#62) with the launch options of #60 and #61` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes/{index_uid}/search` | Search with GET |  |
| POST | `/indexes/{index_uid}/search` | Search with POST |  |
| POST | `/multi-search` | Perform a multi-search |  |
| POST | `/indexes/{index_uid}/facet-search` | Search for facet values |  |
| GET | `/indexes/{index_uid}/similar` | Get similar documents with GET |  |
| POST | `/indexes/{index_uid}/similar` | Get similar documents with POST |  |
| POST | `/dynamic-search-rules` | List search rules |  |
| DELETE | `/dynamic-search-rules` | Delete all search rules. |  |
| GET | `/dynamic-search-rules/{uid}` | Get a search rule |  |
| PATCH | `/dynamic-search-rules/{uid}` | Create or update a search rule |  |
| DELETE | `/dynamic-search-rules/{uid}` | Delete a search rule |  |
| GET | `/dynamic-search-rules/{uid}/target` | View the target state of a dynamic search rule |  |
| POST | `/render-template` | Render template |  |
| GET | `/chats` | List chat workspaces |  |
| GET | `/chats/{workspace_uid}` | Get a chat workspace |  |
| DELETE | `/chats/{workspace_uid}` | Delete a chat workspace |  |
| POST | `/chats/{workspace_uid}/chat/completions` | Request a chat completion |  |
| GET | `/chats/{workspace_uid}/settings` | Get settings of a chat workspace |  |
| PATCH | `/chats/{workspace_uid}/settings` | Update settings of a chat workspace |  |
| DELETE | `/chats/{workspace_uid}/settings` | Reset the settings of a chat workspace |  |

## Search

### GET `/indexes/{index_uid}/search`

**Search with GET.** 

Search for documents matching a query in the given index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `q` | query | string |  |  | Sets the search terms. |
| `offset` | query | integer | `0` |  | Number of documents to skip at the start of the results. |
| `limit` | query | integer | `20` |  | Maximum number of documents to return in the response. |
| `page` | query | integer |  |  | Request a specific results page (1-indexed). |
| `hitsPerPage` | query | integer |  |  | Maximum number of documents per page for [pagination](https://www.meilisearch.com/docs/guides/front_end/pagination). |
| `attributesToRetrieve` | query | array of string |  |  | List of attributes to include in each returned document. |
| `attributesToCrop` | query | array of string |  |  | Attributes whose values should be cropped to a short excerpt. |
| `cropLength` | query | integer | `10` |  | Maximum number of words to include in cropped values. |
| `cropMarker` | query | string | `"…"` |  | String used to mark crop boundaries in cropped text. |
| `attributesToHighlight` | query | array of string |  |  | Attributes in which matching query terms should be highlighted. |
| `highlightPreTag` | query | string | `"<em>"` |  | String to insert before each highlighted term. |
| `highlightPostTag` | query | string | `"</em>"` |  | String to insert after each highlighted term. |
| `showMatchesPosition` | query | boolean |  |  | When true, each hit includes a `_matchesPosition` object with the byte offset (`start` and `length`) of each matched term. |
| `filter` | query | string |  |  | A [filter](https://www.meilisearch.com/docs/learn/filtering_and_sorting/filter_search_results) expression to narrow results. |
| `sort` | query | string |  |  | Sort results by one or more attributes and their order. |
| `distinct` | query | string |  |  | Return only one document per distinct value of the given attribute (e.g. deduplicate by product_id). |
| `facets` | query | array of string |  |  | Return the count of matches per facet value for the listed attributes. |
| `matchingStrategy` | query | `last` \| `all` \| `frequency` | `"frequency"` | **`LIRA changed`** Meilisearch: `"last"` | How to match query terms when there are not enough results to satisfy `limit`. |
| `attributesToSearchOn` | query | array of string |  |  | Restrict the search to the listed attributes only. |
| `rankingScoreThreshold` | query | number |  |  | Stop the search at the first document whose [ranking score](https://www.meilisearch.com/docs/learn/relevancy/ranking_score) is below this value (between 0.0 and 1.0). All the documents after this document are excluded… |
| `locales` | query | array of `af` \| `ak` \| `am` \| `ar` \| `az` \| `be` \| `bn` \| `bg` \| `ca` \| `cs` \| `da` \| `de` \| `cy` \| `el` \| `en` \| `eo` \| `et` \| `fi` \| `fr` \| `gu` \| `he` \| `hi` \| `hr` \| `hu` \| `hy` \| `id` \| `it` \| `jv` \| `ja` \| `kn` \| `ka` \| `km` \| `ko` \| `la` \| `lv` \| `lt` \| `ml` \| `mr` \| `mk` \| `my` \| `ne` \| `nl` \| `nb` \| `or` \| `pa` \| `fa` \| `pl` \| `pt` \| `ro` \| `ru` \| `si` \| `sk` \| `sl` \| `sn` \| `es` \| `sr` \| `sv` \| `ta` \| `te` \| `tl` \| `th` \| `tk` \| `tr` \| `uk` \| `ur` \| `uz` \| `vi` \| `yi` \| `zh` \| `zu` \| `afr` \| `aka` \| `amh` \| `ara` \| `aze` \| `bel` \| `ben` \| `bul` \| `cat` \| `ces` \| `dan` \| `deu` \| `cym` \| `ell` \| `eng` \| `epo` \| `est` \| `fin` \| `fra` \| `guj` \| `heb` \| `hin` \| `hrv` \| `hun` \| `hye` \| `ind` \| `ita` \| `jav` \| `jpn` \| `kan` \| `kat` \| `khm` \| `kor` \| `lat` \| `lav` \| `lit` \| `mal` \| `mar` \| `mkd` \| `mya` \| `nep` \| `nld` \| `nob` \| `ori` \| `pan` \| `pes` \| `pol` \| `por` \| `ron` \| `rus` \| `sin` \| `slk` \| `slv` \| `sna` \| `spa` \| `srp` \| `swe` \| `tam` \| `tel` \| `tgl` \| `tha` \| `tuk` \| `tur` \| `ukr` \| `urd` \| `uzb` \| `vie` \| `yid` \| `zho` \| `zul` \| `cmn` |  |  | Explicitly specify the language(s) of the query. |
| `hybridEmbedder` | query | string |  |  | Name of the embedder used for [hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search). Must match an embedder configured in the index settings. |
| `hybridSemanticRatio` | query | number |  |  | Balance between keyword (0.0) and semantic (1.0) search. |
| `vector` | query | array of number |  |  | Custom query vector for [vector or hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search). |
| `retrieveVectors` | query | boolean |  |  | When true, the response includes document and query embeddings in each hit's `_vectors` field. |
| `personalizeUserContext` | query | string |  |  | For [personalized search](https://www.meilisearch.com/docs/learn/personalization/making_personalized_search_queries): a string describing the user (e.g. preferences or behavior). |
| `useNetwork` | query | boolean |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |
| `showRankingScore` | query | boolean |  |  | When true, each document includes a `_rankingScore` between 0.0 and 1.0; a higher value means the document is more relevant. |
| `showRankingScoreDetails` | query | boolean |  |  | When true, each document includes `_rankingScoreDetails`, which breaks down the score contribution of each [ranking rule](https://www.meilisearch.com/docs/learn/relevancy/ranking_rules). |
| `showPerformanceDetails` | query | boolean |  |  | When true, the response includes a `performanceDetails` object with a timing breakdown of the query processing. |

### POST `/indexes/{index_uid}/search`

**Search with POST.** 

Search for documents matching a query in the given index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [SearchQuery](#searchquery)

## Multi-search

### POST `/multi-search`

**Perform a multi-search.** 

Run multiple search queries in a single API request, and optionally combine their results into a unified response.

Body (`application/json`): [FederatedSearch](#federatedsearch)

## Facet Search

### POST `/indexes/{index_uid}/facet-search`

**Search for facet values.** 

Search for facet values matching a query within a given facet attribute. Use this to build autocomplete or dropdown UIs for facet filters.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [FacetSearchQuery](#facetsearchquery)

## Similar documents

### GET `/indexes/{index_uid}/similar`

**Get similar documents with GET.** 

Retrieve documents similar to a reference document identified by its id.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `id` (required) | query | string |  |  | The unique identifier ([primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) value) of the target document. Meilisearch will find and return documents that are semantically similar to this… |
| `embedder` (required) | query | string |  |  | The name of the embedder to use for finding similar documents. This must match one of the embedders configured in your index settings. The embedder determines how document similarity is calculated based on vector… |
| `offset` | query | integer | `0` |  | Number of similar documents to skip in the response. Use together with `limit` for pagination through large result sets. |
| `limit` | query | integer | `20` |  | Maximum number of similar documents to return in a single response. Use together with `offset` for pagination. Higher values return more results but may increase response time. |
| `attributes_to_retrieve` | query | array of string |  |  | Comma-separated list of document attributes to include in the response. Use `*` to retrieve all attributes. |
| `retrieve_vectors` | query | boolean | `false` |  | When `true`, includes the vector embeddings for each returned document. Useful for debugging or when you need to inspect the vector data. |
| `filter` | query | string |  |  | Filter expression to narrow down which documents can be returned as similar. Uses the same syntax as search filters. Only documents matching this filter will be considered when finding similar documents. |
| `show_ranking_score` | query | boolean | `false` |  | When `true`, includes a global `_rankingScore` field in each document showing how similar it is to the target document. The score is a value between 0 and 1, where higher values indicate greater similarity. |
| `show_ranking_score_details` | query | boolean | `false` |  | When `true`, includes a detailed `_rankingScoreDetails` object in each document breaking down how the similarity score was calculated. Useful for debugging and understanding why certain documents are considered more… |
| `show_performance_details` | query | boolean | `false` |  | When `true`, includes a `_performanceDetails` object showing the performance details of the search. |
| `ranking_score_threshold` | query | number |  |  | Minimum ranking score threshold (between 0.0 and 1.0) that documents must meet to be included in results. Documents with a similarity score below this threshold will be excluded. Useful for ensuring only highly similar… |

### POST `/indexes/{index_uid}/similar`

**Get similar documents with POST.** 

Retrieve documents similar to a reference document identified by its id.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [SimilarQuery](#similarquery)

## Search rules

### POST `/dynamic-search-rules`

**List search rules.** 

Return all search rules configured on the instance.

Body (`application/json`): [ListRules](#listrules)

### DELETE `/dynamic-search-rules`

**Delete all search rules..** 

This will delete **all** the currently defined search rules.

### GET `/dynamic-search-rules/{uid}`

**Get a search rule.** 

Retrieve a single search rule by its unique identifier.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uid` (required) | path | string |  |  | Unique identifier of the search rule. |

### PATCH `/dynamic-search-rules/{uid}`

**Create or update a search rule.** 

Partially update a search rule by replacing the provided fields. If the rule doesn't exist, it will be created.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uid` (required) | path | string |  |  | Unique identifier of the search rule. |

Body (`application/json`): [DynamicSearchRuleUpdateRequest](#dynamicsearchruleupdaterequest)

### DELETE `/dynamic-search-rules/{uid}`

**Delete a search rule.** 

Delete a search rule by its unique identifier.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uid` (required) | path | string |  |  | Unique identifier of the search rule. |

### GET `/dynamic-search-rules/{uid}/target`

**View the target state of a dynamic search rule.** 

Retrieve a single search rule by its unique identifier, as it will be after all pending tasks have been processed.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uid` (required) | path | string |  |  | Unique identifier of the search rule. |

## Render templates

### POST `/render-template`

**Render template.** 

Render a template, either fetched from the settings of an index (embedder document template, chat document template, indexing or search fragment) or provided inline, by injecting the given input (a document from an index, an inline document, or a search query).

Body (`application/json`): [RenderQuery](#renderquery)

## Chats

### GET `/chats`

**List chat workspaces.** 

List all chat workspaces registered on the instance, with pagination.

### GET `/chats/{workspace_uid}`

**Get a chat workspace.** 

Get the details of a chat workspace by its unique identifier.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

### DELETE `/chats/{workspace_uid}`

**Delete a chat workspace.** 

Delete a chat workspace and its settings by its unique identifier.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

### POST `/chats/{workspace_uid}/chat/completions`

**Request a chat completion.** 

Answer a conversational question with the OpenAI-compatible chat completions API, using the documents of the authorized indexes as context. Only streamed responses (`stream: true`) are supported.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

Body (`application/json`): [CreateChatCompletionRequest](#createchatcompletionrequest)

### GET `/chats/{workspace_uid}/settings`

**Get settings of a chat workspace.** 

Get the settings of a chat workspace, such as the LLM source, the base prompts, and the search parameters. The API key is never returned.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

### PATCH `/chats/{workspace_uid}/settings`

**Update settings of a chat workspace.** 

Partially update the settings of a chat workspace, such as the LLM source, the base prompts, and the search parameters. Fields set to `null` are reset to their default value, and missing fields are left unchanged.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

Body (`application/json`): [ChatWorkspaceSettings](#chatworkspacesettings)

### DELETE `/chats/{workspace_uid}/settings`

**Reset the settings of a chat workspace.** 

Reset all the settings of a chat workspace to their default value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `workspace_uid` (required) | path | string |  |  | The unique identifier of the chat workspace. |

## Objects

#### SearchQuery

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `q` | string \| null |  |  | Sets the search terms. |
| `offset` | integer | `0` |  | Number of documents to skip at the start of the results. |
| `limit` | integer | `20` |  | Maximum number of documents to return in the response. |
| `page` | integer \| null |  |  | Request a specific results page (1-indexed). |
| `hitsPerPage` | integer \| null |  |  | Maximum number of documents per page for [pagination](https://www.meilisearch.com/docs/guides/front_end/pagination). |
| `attributesToRetrieve` | array of string \| null |  |  | List of attributes to include in each returned document. |
| `attributesToCrop` | array of string \| null |  |  | Attributes whose values should be cropped to a short excerpt. |
| `cropLength` | integer | `10` |  | Maximum number of words to include in cropped values. |
| `cropMarker` | string | `"…"` |  | String used to mark crop boundaries in cropped text. |
| `attributesToHighlight` | array of string \| null |  |  | Attributes in which matching query terms should be highlighted. |
| `highlightPreTag` | string | `"<em>"` |  | String to insert before each highlighted term. |
| `highlightPostTag` | string | `"</em>"` |  | String to insert after each highlighted term. |
| `showMatchesPosition` | boolean | `false` |  | When true, each hit includes a `_matchesPosition` object with the byte offset (`start` and `length`) of each matched term. |
| `filter` | any |  |  | A [filter](https://www.meilisearch.com/docs/learn/filtering_and_sorting/filter_search_results) expression to narrow results. |
| `sort` | array of string \| null |  |  | Sort results by one or more attributes and their order. |
| `distinct` | string \| null |  |  | Return only one document per distinct value of the given attribute (e.g. deduplicate by product_id). |
| `facets` | [AttributePatterns](#attributepatterns) \| null |  |  | Return the count of matches per facet value for the listed attributes. |
| `matchingStrategy` | `last` \| `all` \| `frequency` | `"frequency"` | **`LIRA changed`** Meilisearch: `"last"` | How to match query terms when there are not enough results to satisfy `limit`. |
| `attributesToSearchOn` | array of string \| null |  |  | Restrict the search to the listed attributes only. |
| `rankingScoreThreshold` | number \| null |  |  | Stop the search at the first document whose [ranking score](https://www.meilisearch.com/docs/learn/relevancy/ranking_score) is below this value (between 0.0 and 1.0). All the documents after this document are excluded… |
| `locales` | array of `af` \| `ak` \| `am` \| `ar` \| `az` \| `be` \| `bn` \| `bg` \| `ca` \| `cs` \| `da` \| `de` \| `cy` \| `el` \| `en` \| `eo` \| `et` \| `fi` \| `fr` \| `gu` \| `he` \| `hi` \| `hr` \| `hu` \| `hy` \| `id` \| `it` \| `jv` \| `ja` \| `kn` \| `ka` \| `km` \| `ko` \| `la` \| `lv` \| `lt` \| `ml` \| `mr` \| `mk` \| `my` \| `ne` \| `nl` \| `nb` \| `or` \| `pa` \| `fa` \| `pl` \| `pt` \| `ro` \| `ru` \| `si` \| `sk` \| `sl` \| `sn` \| `es` \| `sr` \| `sv` \| `ta` \| `te` \| `tl` \| `th` \| `tk` \| `tr` \| `uk` \| `ur` \| `uz` \| `vi` \| `yi` \| `zh` \| `zu` \| `afr` \| `aka` \| `amh` \| `ara` \| `aze` \| `bel` \| `ben` \| `bul` \| `cat` \| `ces` \| `dan` \| `deu` \| `cym` \| `ell` \| `eng` \| `epo` \| `est` \| `fin` \| `fra` \| `guj` \| `heb` \| `hin` \| `hrv` \| `hun` \| `hye` \| `ind` \| `ita` \| `jav` \| `jpn` \| `kan` \| `kat` \| `khm` \| `kor` \| `lat` \| `lav` \| `lit` \| `mal` \| `mar` \| `mkd` \| `mya` \| `nep` \| `nld` \| `nob` \| `ori` \| `pan` \| `pes` \| `pol` \| `por` \| `ron` \| `rus` \| `sin` \| `slk` \| `slv` \| `sna` \| `spa` \| `srp` \| `swe` \| `tam` \| `tel` \| `tgl` \| `tha` \| `tuk` \| `tur` \| `ukr` \| `urd` \| `uzb` \| `vie` \| `yid` \| `zho` \| `zul` \| `cmn` \| null |  |  | Explicitly specify the language(s) of the query. |
| `hybrid` | [HybridQuery](#hybridquery) \| null |  |  | [Hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search), which combines keyword and semantic search. |
| `vector` | array of number \| null |  |  | Custom query vector for [vector or hybrid search](https://www.meilisearch.com/docs/learn/ai_powered_search/getting_started_with_ai_search). |
| `retrieveVectors` | boolean | `false` |  | When true, the response includes document and query embeddings in each hit's `_vectors` field. |
| `media` | any |  |  | For [multimodal search](https://www.meilisearch.com/docs/learn/ai_powered_search/image_search_with_multimodal_embeddings): provide data (e.g. image, text) that populates a single search fragment configured in index… |
| `personalize` | [Personalize](#personalize) \| null |  |  | [Personalized search](https://www.meilisearch.com/docs/learn/personalization/making_personalized_search_queries): provide an object with a `userContext` field (a string describing the user, e.g. preferences or behavior). |
| `useNetwork` | boolean \| null |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |
| `showRankingScore` | boolean | `false` |  | When true, each document includes a `_rankingScore` between 0.0 and 1.0; a higher value means the document is more relevant. |
| `showRankingScoreDetails` | boolean | `false` |  | When true, each document includes `_rankingScoreDetails`, which breaks down the score contribution of each [ranking rule](https://www.meilisearch.com/docs/learn/relevancy/ranking_rules). |
| `showPerformanceDetails` | boolean | `false` |  | When true, the response includes a `performanceDetails` object with a timing breakdown of the query processing. |
| `inlineRule` | [InlineDynamicSearchRule](#inlinedynamicsearchrule) \| null |  |  | An inline search rule to apply to this query. |

#### FederatedSearch

Request body for federated multi-search across multiple indexes.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `queries` (required) | array of [SearchQueryWithIndex](#searchquerywithindex) |  |  | An array of search queries to execute. Each query can target a different index and have its own parameters. When `federation` is `null`, results are returned separately for each query. When `federation` is set, results… |
| `federation` | [Federation](#federation) \| null |  |  | Configuration for combining results from multiple queries into a single response. When set, results are merged and ranked together. When `null`, each query's results are returned separately in an array. |

#### FacetSearchQuery

Request body for searching facet values

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `facetQuery` | string \| null |  |  | Query string to search for matching facet values. If not specified, Meilisearch returns all facet values for the `facetName`, limited to 100 results. |
| `facetName` (required) | string |  |  | Name of the facet attribute to search. Must be present in the index's `filterableAttributes` list. |
| `q` | string \| null |  |  | Query string to filter the underlying documents before computing facet values. This affects which facet values appear and their counts, but does not filter the facet values themselves. |
| `vector` | array of number \| null |  |  | Custom query vector for semantic search |
| `media` | any |  |  | Multimodal content for AI-powered search |
| `hybrid` | [HybridQuery](#hybridquery) \| null |  |  | Hybrid search configuration that combines keyword search with semantic (vector) search. |
| `filter` | any |  |  | Filter expression to restrict which documents are considered when computing facet values. Attributes must be in `filterableAttributes` before they can be used in filters. |
| `matchingStrategy` | `last` \| `all` \| `frequency` | `"frequency"` | **`LIRA changed`** Meilisearch: `"last"` | Strategy used to match query terms |
| `attributesToSearchOn` | array of string \| null |  |  | Restrict search to specified attributes |
| `rankingScoreThreshold` | number \| null |  |  | Minimum ranking score threshold (0.0 to 1.0) that documents must achieve to be considered when computing facet counts. Documents with scores below this threshold are excluded from facet value counts. |
| `locales` | array of `af` \| `ak` \| `am` \| `ar` \| `az` \| `be` \| `bn` \| `bg` \| `ca` \| `cs` \| `da` \| `de` \| `cy` \| `el` \| `en` \| `eo` \| `et` \| `fi` \| `fr` \| `gu` \| `he` \| `hi` \| `hr` \| `hu` \| `hy` \| `id` \| `it` \| `jv` \| `ja` \| `kn` \| `ka` \| `km` \| `ko` \| `la` \| `lv` \| `lt` \| `ml` \| `mr` \| `mk` \| `my` \| `ne` \| `nl` \| `nb` \| `or` \| `pa` \| `fa` \| `pl` \| `pt` \| `ro` \| `ru` \| `si` \| `sk` \| `sl` \| `sn` \| `es` \| `sr` \| `sv` \| `ta` \| `te` \| `tl` \| `th` \| `tk` \| `tr` \| `uk` \| `ur` \| `uz` \| `vi` \| `yi` \| `zh` \| `zu` \| `afr` \| `aka` \| `amh` \| `ara` \| `aze` \| `bel` \| `ben` \| `bul` \| `cat` \| `ces` \| `dan` \| `deu` \| `cym` \| `ell` \| `eng` \| `epo` \| `est` \| `fin` \| `fra` \| `guj` \| `heb` \| `hin` \| `hrv` \| `hun` \| `hye` \| `ind` \| `ita` \| `jav` \| `jpn` \| `kan` \| `kat` \| `khm` \| `kor` \| `lat` \| `lav` \| `lit` \| `mal` \| `mar` \| `mkd` \| `mya` \| `nep` \| `nld` \| `nob` \| `ori` \| `pan` \| `pes` \| `pol` \| `por` \| `ron` \| `rus` \| `sin` \| `slk` \| `slv` \| `sna` \| `spa` \| `srp` \| `swe` \| `tam` \| `tel` \| `tgl` \| `tha` \| `tuk` \| `tur` \| `ukr` \| `urd` \| `uzb` \| `vie` \| `yid` \| `zho` \| `zul` \| `cmn` \| null |  |  | Languages to use for query processing |
| `exhaustiveFacetCount` | boolean \| null |  |  | Return exhaustive facet count instead of an estimate |
| `useNetwork` | boolean \| null |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |

#### SimilarQuery

Request body for similar document search

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `id` (required) | string |  |  | Document ID to find similar documents for |
| `offset` | integer | `0` |  | Number of documents to skip |
| `limit` | integer | `20` |  | Maximum number of documents returned |
| `filter` | any |  |  | Filter queries by an attribute's value |
| `embedder` (required) | string |  |  | Name of the embedder to use for semantic similarity |
| `attributesToRetrieve` | array of string \| null |  |  | Attributes to display in the returned documents |
| `retrieveVectors` | boolean | `false` |  | Return document vector data |
| `showRankingScore` | boolean | `false` |  | Display the global ranking score of a document |
| `showRankingScoreDetails` | boolean | `false` |  | Adds a detailed global ranking score field |
| `showPerformanceDetails` | boolean | `false` |  | Adds a detailed performance details field |
| `rankingScoreThreshold` | number |  |  | Excludes results with low ranking scores |

#### ListRules

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `offset` | integer | `0` |  | Number of rules to skip. |
| `limit` | integer | `20` |  | Maximum number of rules to return. |
| `filter` | [ListRulesFilter](#listrulesfilter) \| null |  |  | Optional filter to restrict which rules are returned (e.g. by attribute patterns or by properties like if the rule is active or not) |
| `showTarget` | boolean | `false` |  | Show the target state of the dynamic search rules. |

#### DynamicSearchRuleUpdateRequest

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `description` | string \| null |  |  | Human-readable description of the dynamic search rule. |
| `precedence` | integer \| null |  |  | Precedence of the dynamic search rule. Lower numeric values take precedence over higher ones. If omitted, the rule is treated as having the lowest precedence. This precedence is used to resolve conflicts between… |
| `active` | boolean \| null |  |  | Whether the dynamic search rule is active. |
| `conditions` | [Conditions](#conditions) \| null |  |  | Conditions that must match before the dynamic search rule applies. |
| `actions` | [RuleActions](#ruleactions) \| null |  |  | Actions to apply when the dynamic search rule matches. |

#### RenderQuery

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `template` (required) | [RenderQueryTemplate](#renderquerytemplate) |  |  | Template/fragment to fetch for rendering. |
| `input` | [RenderQueryInput](#renderqueryinput) \| null |  |  | Input for the template to fetch. |

#### CreateChatCompletionRequest

A chat completion request compatible with the OpenAI API.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `messages` (required) | array of [ChatCompletionRequestMessage](#chatcompletionrequestmessage) |  |  | A list of messages comprising the conversation so far. Depending on the [model](https://platform.openai.com/docs/models) you use, different message types (modalities) are supported, like… |
| `model` (required) | string |  |  | ID of the model to use. See the [model endpoint compatibility](https://platform.openai.com/docs/models#model-endpoint-compatibility) table for details on which models work with the Chat API. |
| `store` | boolean \| null |  |  | Whether or not to store the output of this chat completion request |
| `reasoning_effort` | `low` \| `medium` \| `high` \| null |  |  | **o1 models only** |
| `metadata` | any |  |  | Developer-defined tags and values used for filtering completions in the [dashboard](https://platform.openai.com/chat-completions). |
| `frequency_penalty` | number \| null |  |  | Number between -2.0 and 2.0. Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim. |
| `logit_bias` | map of any \| null |  |  | Modify the likelihood of specified tokens appearing in the completion. |
| `logprobs` | boolean \| null |  |  | Whether to return log probabilities of the output tokens or not. If true, returns the log probabilities of each output token returned in the `content` of `message`. |
| `top_logprobs` | integer \| null |  |  | An integer between 0 and 20 specifying the number of most likely tokens to return at each token position, each with an associated log probability. `logprobs` must be set to `true` if this parameter is used. |
| `max_tokens` | integer \| null |  |  | The maximum number of [tokens](https://platform.openai.com/tokenizer) that can be generated in the chat completion. |
| `max_completion_tokens` | integer \| null |  |  | An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](https://platform.openai.com/docs/guides/reasoning). |
| `n` | integer \| null |  |  | How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs. |
| `modalities` | array of `text` \| `audio` \| null |  |  | Output types that you would like the model to generate for this request. Most models are capable of generating text, which is the default: `["text"]`. |
| `prediction` | [PredictionContent](#predictioncontent) \| null |  |  | Configuration for a [Predicted Output](https://platform.openai.com/docs/guides/predicted-outputs),which can greatly improve response times when large parts of the model response are known ahead of time. This is most… |
| `audio` | [ChatCompletionAudio](#chatcompletionaudio) \| null |  |  | Parameters for audio output. Required when audio output is requested with `modalities: ["audio"]`. [Learn more](https://platform.openai.com/docs/guides/audio). |
| `presence_penalty` | number \| null |  |  | Number between -2.0 and 2.0. Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics. |
| `response_format` | [ResponseFormat](#responseformat) \| null |  |  | An object specifying the format that the model must output. Compatible with [GPT-4o](https://platform.openai.com/docs/models/gpt-4o), [GPT-4o mini](https://platform.openai.com/docs/models/gpt-4o-mini), [GPT-4… |
| `seed` | integer \| null |  |  | This feature is in Beta. If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result. Determinism is not… |
| `service_tier` | `auto` \| `default` \| null |  |  | Specifies the latency tier to use for processing the request. This parameter is relevant for customers subscribed to the scale tier service: - If set to 'auto', the system will utilize scale tier credits until they are… |
| `stop` | [Stop](#stop) \| null |  |  | Up to 4 sequences where the API will stop generating further tokens. |
| `stream` | boolean \| null |  |  | If set, partial message deltas will be sent, like in ChatGPT. Tokens will be sent as data-only [server-sent… |
| `stream_options` | [ChatCompletionStreamOptions](#chatcompletionstreamoptions) \| null |  |  | Options for streaming response. Only set this when you set `stream: true`. |
| `temperature` | number \| null |  |  | What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. |
| `top_p` | number \| null |  |  | An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability… |
| `tools` | array of [ChatCompletionTool](#chatcompletiontool) \| null |  |  | A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported. |
| `tool_choice` | [ChatCompletionToolChoiceOption](#chatcompletiontoolchoiceoption) \| null |  |  | Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more… |
| `parallel_tool_calls` | boolean \| null |  |  | Whether to enable [parallel function calling](https://platform.openai.com/docs/guides/function-calling/parallel-function-calling) during tool use. |
| `user` | string \| null |  |  | A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](https://platform.openai.com/docs/guides/safety-best-practices#end-user-ids). |
| `function_call` | [ChatCompletionFunctionCall](#chatcompletionfunctioncall) \| null |  |  | Deprecated in favor of `tool_choice`. |
| `functions` | array of [ChatCompletionFunctions](#chatcompletionfunctions) \| null |  |  | Deprecated in favor of `tools`. |

#### ChatWorkspaceSettings

Settings for a chat workspace

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `source` | `openAi` \| `mistral` \| `azureOpenAi` \| `vLlm` \| null |  |  | LLM provider to use for chat completions |
| `orgId` | string \| null |  |  | Organization ID for the LLM provider |
| `projectId` | string \| null |  |  | Project ID for the LLM provider |
| `apiVersion` | string \| null |  |  | API version for the LLM provider |
| `deploymentId` | string \| null |  |  | Deployment ID for Azure OpenAI |
| `baseUrl` | string \| null |  |  | Base URL for the LLM API |
| `apiKey` | string \| null |  |  | API key for authentication with the LLM provider |
| `prompts` | object \| null |  |  | Custom prompts for chat completions |

#### AttributePatterns

A collection of patterns used to match attribute names. Patterns can include wildcards (`*`) for flexible matching.

Type: array of string

#### HybridQuery

Hybrid search: balance between keyword and semantic search.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `semanticRatio` | number | `0.5` |  | Balance between keyword (0.0) and semantic (1.0) search. |
| `embedder` (required) | string |  |  | Name of the embedder used for hybrid search. Must match an embedder configured in the index settings. |

#### Personalize

Configuration for [personalized search](https://www.meilisearch.com/docs/learn/personalization/making_personalized_search_queries) results.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `userContext` (required) | string |  |  | String describing the user (e.g. preferences, behavior). |

#### InlineDynamicSearchRule

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `uid` (required) | string |  |  |  |
| `precedence` | integer \| null |  |  |  |
| `active` | boolean | `true` |  |  |
| `conditions` | [Conditions](#conditions) | `{}` |  |  |
| `actions` | [RuleActions](#ruleactions) | `{}` |  | List of actions to apply when this rule is active for the query. |

#### SearchQueryWithIndex

A `SearchQuery` + an index UID and optional FederationOptions.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `indexUid` (required) | string |  |  | Index unique identifier |
| `q` | string \| null |  |  | Query string |
| `offset` | integer \| null |  |  | Number of documents to skip |
| `limit` | integer \| null |  |  | Maximum number of documents returned |
| `page` | integer \| null |  |  | Request a specific page of results |
| `hitsPerPage` | integer \| null |  |  | Maximum number of documents returned for a page |
| `attributesToRetrieve` | array of string \| null |  |  | Attributes to display in the returned documents |
| `attributesToCrop` | array of string \| null |  |  | Attributes whose values have to be cropped |
| `cropLength` | integer | `10` |  | Maximum length of cropped value in words |
| `cropMarker` | string | `"…"` |  | String marking crop boundaries |
| `attributesToHighlight` | array of string \| null |  |  | Highlight matching terms contained in an attribute |
| `highlightPreTag` | string | `"<em>"` |  | String inserted at the start of a highlighted term |
| `highlightPostTag` | string | `"</em>"` |  | String inserted at the end of a highlighted term |
| `showMatchesPosition` | boolean | `false` |  | Return matching terms location |
| `filter` | any |  |  | Filter queries by an attribute's value |
| `sort` | array of string \| null |  |  | Sort search results by an attribute's value |
| `distinct` | string \| null |  |  | Restrict search to documents with unique values of specified attribute |
| `facets` | [AttributePatterns](#attributepatterns) \| null |  |  | Display the count of matches per facet |
| `matchingStrategy` | `last` \| `all` \| `frequency` | `"frequency"` | **`LIRA changed`** Meilisearch: `"last"` | Strategy used to match query terms within documents |
| `attributesToSearchOn` | array of string \| null |  |  | Restrict search to the specified attributes |
| `rankingScoreThreshold` | number \| null |  |  | Stop the search at the first document whose [ranking score](https://www.meilisearch.com/docs/learn/relevancy/ranking_score) is below this value (between 0.0 and 1.0). All the documents after this document are excluded… |
| `locales` | array of `af` \| `ak` \| `am` \| `ar` \| `az` \| `be` \| `bn` \| `bg` \| `ca` \| `cs` \| `da` \| `de` \| `cy` \| `el` \| `en` \| `eo` \| `et` \| `fi` \| `fr` \| `gu` \| `he` \| `hi` \| `hr` \| `hu` \| `hy` \| `id` \| `it` \| `jv` \| `ja` \| `kn` \| `ka` \| `km` \| `ko` \| `la` \| `lv` \| `lt` \| `ml` \| `mr` \| `mk` \| `my` \| `ne` \| `nl` \| `nb` \| `or` \| `pa` \| `fa` \| `pl` \| `pt` \| `ro` \| `ru` \| `si` \| `sk` \| `sl` \| `sn` \| `es` \| `sr` \| `sv` \| `ta` \| `te` \| `tl` \| `th` \| `tk` \| `tr` \| `uk` \| `ur` \| `uz` \| `vi` \| `yi` \| `zh` \| `zu` \| `afr` \| `aka` \| `amh` \| `ara` \| `aze` \| `bel` \| `ben` \| `bul` \| `cat` \| `ces` \| `dan` \| `deu` \| `cym` \| `ell` \| `eng` \| `epo` \| `est` \| `fin` \| `fra` \| `guj` \| `heb` \| `hin` \| `hrv` \| `hun` \| `hye` \| `ind` \| `ita` \| `jav` \| `jpn` \| `kan` \| `kat` \| `khm` \| `kor` \| `lat` \| `lav` \| `lit` \| `mal` \| `mar` \| `mkd` \| `mya` \| `nep` \| `nld` \| `nob` \| `ori` \| `pan` \| `pes` \| `pol` \| `por` \| `ron` \| `rus` \| `sin` \| `slk` \| `slv` \| `sna` \| `spa` \| `srp` \| `swe` \| `tam` \| `tel` \| `tgl` \| `tha` \| `tuk` \| `tur` \| `ukr` \| `urd` \| `uzb` \| `vie` \| `yid` \| `zho` \| `zul` \| `cmn` \| null |  |  | Languages to use for query tokenization |
| `hybrid` | [HybridQuery](#hybridquery) \| null |  |  | Hybrid search configuration combining keyword and semantic search. |
| `vector` | array of number \| null |  |  | Search using a custom query vector |
| `retrieveVectors` | boolean | `false` |  | Return document and query vector data |
| `media` | any |  |  | Perform AI-powered search queries with multimodal content |
| `personalize` | [Personalize](#personalize) \| null |  |  | Personalize search results |
| `useNetwork` | boolean \| null |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |
| `showRankingScore` | boolean | `false` |  | Display the global ranking score of a document |
| `showRankingScoreDetails` | boolean | `false` |  | Adds a detailed global ranking score field |
| `showPerformanceDetails` | boolean \| null |  |  | Adds a detailed performance details field |
| `federationOptions` | [FederationOptions](#federationoptions) \| null |  |  | Federation options for multi-index search |
| `inlineRule` | [InlineDynamicSearchRule](#inlinedynamicsearchrule) \| null |  |  | An inline search rule to apply to this query. |

#### Federation

Configuration for federated multi-search

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `limit` | integer | `20` |  | Maximum number of results to return across all queries |
| `offset` | integer | `0` |  | Number of results to skip |
| `page` | integer \| null |  |  |  |
| `hitsPerPage` | integer \| null |  |  |  |
| `facetsByIndex` | map of [AttributePatterns](#attributepatterns) | `{}` |  | Facets to retrieve per index |
| `mergeFacets` | [MergeFacets](#mergefacets) \| null |  |  | Options for merging facets from multiple indexes |
| `distinct` | string \| null |  |  | Restrict search to documents with unique values of the specified attribute across all queries. |
| `showPerformanceDetails` | boolean | `false` |  | Whether to include performance details in the response |
| `personalize` | [Personalize](#personalize) \| null |  |  | Personalize search results |

#### ListRulesFilter

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `query` | string \| null |  |  | Only include rules whose names match these patterns (e.g. `["black-friday", "promo*"]`). |
| `active` | boolean \| null |  |  | Only include rules that are active (true) or not active (false). |

#### Conditions

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `time` | [TimeCondition](#timecondition) \| null |  |  | Time range where the rule is active |
| `query` | [QueryCondition](#querycondition) \| null |  |  | Conditions on the search query that determines whether the rule is active |
| `filter` | [FilterCondition](#filtercondition) \| null |  |  | Conditions on the values matching the filter of the search query that determines whether the rule is active |

#### RuleActions

List of actions to apply when this rule is active for the query.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `pin` | array of [PinAction](#pinaction) | `[]` |  | Pins a selected document. |
| `scale` | array of [ScaleAction](#scaleaction) | `[]` |  | Applies a multiplicative factor to the score of selected documents. |

#### RenderQueryTemplate

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `kind` (required) | `documentTemplate` \| `chatDocumentTemplate` \| `indexingFragment` \| `searchFragment` \| `inlineDocumentTemplate` \| `inlineFragment` |  |  | Kind of template or fragment to fetch. |
| `indexUid` | string \| null |  |  | Index to fetch the template or fragment from. |
| `embedder` | string \| null |  |  | Embedder to fetch the template or fragment from. |
| `fragment` | string \| null |  |  | Name of the fragment to fetch. |
| `inline` | any |  |  | Inline value of the template or fragment. |
| `documentTemplateMaxBytes` | integer \| null |  |  | If present, truncate document template rendering to the specified number of bytes. |

#### RenderQueryInput

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `kind` (required) | `indexDocument` \| `inlineDocument` \| `inlineSearch` |  |  |  |
| `indexUid` | string \| null |  |  |  |
| `id` | string \| null |  |  |  |
| `inline` | any |  |  |  |

#### ChatCompletionRequestMessage

A message in the chat completion conversation. Tagged by `role` (system, user, assistant, tool, developer, or function).

One of: [ChatCompletionRequestDeveloperMessage](#chatcompletionrequestdevelopermessage) | object | [ChatCompletionRequestSystemMessage](#chatcompletionrequestsystemmessage) | object | [ChatCompletionRequestUserMessage](#chatcompletionrequestusermessage) | object | [ChatCompletionRequestAssistantMessage](#chatcompletionrequestassistantmessage) | object | [ChatCompletionRequestToolMessage](#chatcompletionrequesttoolmessage) | object | [ChatCompletionRequestFunctionMessage](#chatcompletionrequestfunctionmessage) | object

#### PredictionContent

Static predicted output content, such as the content of a text file that is being regenerated.

One of: object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` (required) | [PredictionContentContent](#predictioncontentcontent) |  |  | The type of the predicted content you want to provide. This type is currently always `content`. |
| `type` (required) | `content` |  |  |  |

#### ChatCompletionAudio

Parameters for audio output. Required when audio output is requested with `modalities: ["audio"]`.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `voice` (required) | `alloy` \| `ash` \| `ballad` \| `coral` \| `echo` \| `sage` \| `shimmer` \| `verse` |  |  | The voice the model uses to respond. Supported voices are `ash`, `ballad`, `coral`, `sage`, and `verse` (also supported but not recommended are `alloy`, `echo`, and `shimmer`; these voices are less expressive). |
| `format` (required) | `wav` \| `mp3` \| `flac` \| `opus` \| `pcm16` |  |  | Specifies the output audio format. Must be one of `wav`, `mp3`, `flac`, `opus`, or `pcm16`. |

#### ResponseFormat

An object specifying the format that the model must output (text, JSON object, or JSON schema).

One of: object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `type` (required) | `text` |  |  |  |

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `type` (required) | `json_object` |  |  |  |

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `json_schema` (required) | [ResponseFormatJsonSchema](#responseformatjsonschema) |  |  | A JSON Schema-based response format specification for Structured Outputs. |
| `type` (required) | `json_schema` |  |  |  |

#### Stop

Up to 4 sequences where the API will stop generating further tokens.

One of: string | array of string

#### ChatCompletionStreamOptions

Options for streaming response. Only set this when you set `stream: true`.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `include_usage` (required) | boolean |  |  | If set, an additional chunk will be streamed before the `data: [DONE]` message. The `usage` field on this chunk shows the token usage statistics for the entire request, and the `choices` field will always be an empty… |

#### ChatCompletionTool

A tool the model may call. Currently, only functions are supported as a tool.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `type` (required) | `function` |  |  | The type of a tool. Currently, only `function` is supported. |
| `function` (required) | [FunctionObject](#functionobject) |  |  | A function definition for tool use, described as a JSON Schema object. |

#### ChatCompletionToolChoiceOption

Controls which (if any) tool is called by the model. `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools. Specifying a particular tool via `{"type": "function", "function": {"name": "my_function"}}` forces the model to call…

One of: `none` | `auto` | `required` | object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `named` (required) | [ChatCompletionNamedToolChoice](#chatcompletionnamedtoolchoice) |  |  | Specifies a tool the model should use. Use to force the model to call a specific function. |

#### ChatCompletionFunctionCall

Deprecated in favor of `tool_choice`. Controls which (if any) function is called by the model.

One of: `none` | `auto` | object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `Function` (required) | object |  |  | Forces the model to call the specified function. |

#### ChatCompletionFunctions

Deprecated: A function the model may generate JSON inputs for. Use `ChatCompletionTool` instead.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `name` (required) | string |  |  | The name of the function to be called. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64. |
| `description` | string \| null |  |  | A description of what the function does, used by the model to choose when and how to call the function. |
| `parameters` (required) | any |  |  | The parameters the functions accepts, described as a JSON Schema object. See the [guide](https://platform.openai.com/docs/guides/text-generation/function-calling) for examples, and the [JSON Schema… |

#### FederationOptions

Options for federated multi-search queries

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `weight` | number | `1.0` |  | A multiplicative factor applied to the ranking score for hits from this query. |
| `remote` | string \| null |  |  | Remote server to send this query to |
| `queryPosition` | integer \| null |  |  | Position of this query in the list of queries |

#### MergeFacets

Options for merging facets from multiple indexes in federated search. When multiple indexes are queried, this controls how their facet values are combined into a single facet distribution.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `maxValuesPerFacet` | integer \| null |  |  | The maximum number of facet values to return for each facet after merging. Values from all indexes are combined and sorted before truncation. If not specified, uses the default limit from the index settings. |

#### TimeCondition

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `start` | string \| null |  |  | Start of the time range where this rule can be considered active. |
| `end` | string \| null |  |  | End of the time range where this rule can be considered active. |

#### QueryCondition

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `isEmpty` | boolean \| null |  |  | If present and non-null, specifies either: |
| `words` | string \| null |  |  | If present and non-null, specifies that the rule can only be active if all the specified words are present in the search query. |

#### FilterCondition

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `values` | map of any | `{}` |  |  |

#### PinAction

An action that pins a selected document.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `indexUid` | string \| null |  |  | Index name. |
| `id` (required) | string |  |  | Document ID of the document to select. |
| `position` (required) | integer |  |  | Position at which the document should be pinned. |

#### ScaleAction

An action that applies a multiplicative factor to the score of selected documents.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `indexUid` | string \| null |  |  | List of index patterns. |
| `ids` | array of string \| null |  |  | Array of specific document IDs to select. |
| `filter` | any |  |  | Filter expression to select documents. Attributes must be added to the `filterableAttributes` index setting before they can be used in filters. Accepts a string or an array of arrays of strings for AND/OR combinations. |
| `weight` (required) | number |  |  | Scale factor for selected documents. |

#### ChatCompletionRequestDeveloperMessage

A developer message in the conversation.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` (required) | [ChatCompletionRequestDeveloperMessageContent](#chatcompletionrequestdevelopermessagecontent) |  |  | The contents of the developer message. |
| `name` | string \| null |  |  | An optional name for the participant. Provides the model information to differentiate between participants of the same role. |

#### ChatCompletionRequestSystemMessage

A system message setting the behavior of the assistant.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` (required) | [ChatCompletionRequestSystemMessageContent](#chatcompletionrequestsystemmessagecontent) |  |  | The contents of the system message. |
| `name` | string \| null |  |  | An optional name for the participant. Provides the model information to differentiate between participants of the same role. |

#### ChatCompletionRequestUserMessage

A user message in the conversation.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` (required) | [ChatCompletionRequestUserMessageContent](#chatcompletionrequestusermessagecontent) |  |  | The contents of the user message. |
| `name` | string \| null |  |  | An optional name for the participant. Provides the model information to differentiate between participants of the same role. |

#### ChatCompletionRequestAssistantMessage

An assistant message in the conversation, possibly including tool calls.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` | [ChatCompletionRequestAssistantMessageContent](#chatcompletionrequestassistantmessagecontent) \| null |  |  | The contents of the assistant message. Required unless `tool_calls` or `function_call` is specified. |
| `refusal` | string \| null |  |  | The refusal message by the assistant. |
| `name` | string \| null |  |  | An optional name for the participant. Provides the model information to differentiate between participants of the same role. |
| `audio` | [ChatCompletionRequestAssistantMessageAudio](#chatcompletionrequestassistantmessageaudio) \| null |  |  | Data about a previous audio response from the model. [Learn more](https://platform.openai.com/docs/guides/audio). |
| `tool_calls` | array of [ChatCompletionMessageToolCall](#chatcompletionmessagetoolcall) \| null |  |  |  |
| `function_call` | [FunctionCall](#functioncall) \| null |  |  | Deprecated and replaced by `tool_calls`. The name and arguments of a function that should be called, as generated by the model. |

#### ChatCompletionRequestToolMessage

Tool message

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` (required) | [ChatCompletionRequestToolMessageContent](#chatcompletionrequesttoolmessagecontent) |  |  | The contents of the tool message. |
| `tool_call_id` (required) | string |  |  |  |

#### ChatCompletionRequestFunctionMessage

Deprecated: A function response message. Use tool messages instead.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `content` | string \| null |  |  | The return value from the function call, to return to the model. |
| `name` (required) | string |  |  | The name of the function to call. |

#### PredictionContentContent

The content that should be matched when generating a model response. If generated tokens would match this content, the entire model response can be returned much more quickly.

One of: string | array of [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext)

#### ResponseFormatJsonSchema

A JSON Schema-based response format specification for Structured Outputs.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `description` | string \| null |  |  | A description of what the response format is for, used by the model to determine how to respond in the format. |
| `name` (required) | string |  |  | The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64. |
| `schema` | any |  |  | The schema for the response format, described as a JSON Schema object. |
| `strict` | boolean \| null |  |  | Whether to enable strict schema adherence when generating the output. If set to true, the model will always follow the exact schema defined in the `schema` field. Only a subset of JSON Schema is supported when `strict`… |

#### FunctionObject

A function definition for tool use, described as a JSON Schema object.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `name` (required) | string |  |  | The name of the function to be called. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64. |
| `description` | string \| null |  |  | A description of what the function does, used by the model to choose when and how to call the function. |
| `parameters` | any |  |  | The parameters the functions accepts, described as a JSON Schema object. See the [guide](https://platform.openai.com/docs/guides/text-generation/function-calling) for examples, and the [JSON Schema… |
| `strict` | boolean \| null |  |  | Whether to enable strict schema adherence when generating the function call. If set to true, the model will follow the exact schema defined in the `parameters` field. Only a subset of JSON Schema is supported when… |

#### ChatCompletionNamedToolChoice

Specifies a tool the model should use. Use to force the model to call a specific function.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `type` (required) | `function` |  |  | The type of the tool. Currently, only `function` is supported. |
| `function` (required) | [FunctionName](#functionname) |  |  | A wrapper for a function name reference. |

#### ChatCompletionRequestDeveloperMessageContent

The contents of a developer message: either a text string or an array of text content parts.

One of: string | array of [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext)

#### ChatCompletionRequestSystemMessageContent

The contents of a system message: either a text string or an array of text content parts.

One of: string | array of [ChatCompletionRequestSystemMessageContentPart](#chatcompletionrequestsystemmessagecontentpart)

#### ChatCompletionRequestUserMessageContent

The contents of a user message: either a text string or an array of content parts (text, image, or audio).

One of: string | array of [ChatCompletionRequestUserMessageContentPart](#chatcompletionrequestusermessagecontentpart)

#### ChatCompletionRequestAssistantMessageContent

The contents of an assistant message: either a text string or an array of content parts (text or refusal).

One of: string | array of [ChatCompletionRequestAssistantMessageContentPart](#chatcompletionrequestassistantmessagecontentpart)

#### ChatCompletionRequestAssistantMessageAudio

Data about a previous audio response from the model, used in multi-turn conversations.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `id` (required) | string |  |  | Unique identifier for a previous audio response from the model. |

#### ChatCompletionMessageToolCall

A tool call generated by the model.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `id` (required) | string |  |  | The ID of the tool call. |
| `type` | `function` \| null |  |  | The type of the tool. Currently, only `function` is supported. |
| `function` (required) | [FunctionCall](#functioncall) |  |  | The function that the model called. |

#### FunctionCall

The name and arguments of a function that should be called, as generated by the model.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `name` (required) | string |  |  | The name of the function to call. |
| `arguments` (required) | string |  |  | The arguments to call the function with, as generated by the model in JSON format. Note that the model does not always generate valid JSON, and may hallucinate parameters not defined by your function schema. Validate… |

#### ChatCompletionRequestToolMessageContent

The contents of a tool message: either a text string or an array of text content parts.

One of: string | array of [ChatCompletionRequestToolMessageContentPart](#chatcompletionrequesttoolmessagecontentpart)

#### ChatCompletionRequestMessageContentPartText

A text content part of a message.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `text` (required) | string |  |  |  |

#### FunctionName

A wrapper for a function name reference.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `name` (required) | string |  |  | The name of the function to call. |

#### ChatCompletionRequestSystemMessageContentPart

A content part in a system message (text only).

One of: [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext) | object

#### ChatCompletionRequestUserMessageContentPart

A content part in a user message (text, image, or audio).

One of: [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext) | object | [ChatCompletionRequestMessageContentPartImage](#chatcompletionrequestmessagecontentpartimage) | object | [ChatCompletionRequestMessageContentPartAudio](#chatcompletionrequestmessagecontentpartaudio) | object

#### ChatCompletionRequestAssistantMessageContentPart

A content part in an assistant message (text or refusal).

One of: [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext) | object | [ChatCompletionRequestMessageContentPartRefusal](#chatcompletionrequestmessagecontentpartrefusal) | object

#### ChatCompletionRequestToolMessageContentPart

A content part in a tool message (text only).

One of: [ChatCompletionRequestMessageContentPartText](#chatcompletionrequestmessagecontentparttext) | object

#### ChatCompletionRequestMessageContentPartImage

An image content part of a message.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `image_url` (required) | [ImageUrl](#imageurl) |  |  | An image URL with optional detail level. |

#### ChatCompletionRequestMessageContentPartAudio

Learn about [audio inputs](https://platform.openai.com/docs/guides/audio).

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `input_audio` (required) | [InputAudio](#inputaudio) |  |  | Input audio data for an audio content part. |

#### ChatCompletionRequestMessageContentPartRefusal

A refusal content part of a message.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `refusal` (required) | string |  |  | The refusal message generated by the model. |

#### ImageUrl

An image URL with optional detail level.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `url` (required) | string |  |  | Either a URL of the image or the base64 encoded image data. |
| `detail` | `auto` \| `low` \| `high` \| null |  |  | Specifies the detail level of the image. Learn more in the [Vision guide](https://platform.openai.com/docs/guides/vision/low-or-high-fidelity-image-understanding). |

#### InputAudio

Input audio data for an audio content part.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `data` (required) | string |  |  | Base64 encoded audio data. |
| `format` (required) | `wav` \| `mp3` |  |  | The format of the encoded audio data. Currently supports "wav" and "mp3". |
