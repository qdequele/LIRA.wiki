# All routes

> Generated on 2026-12-13 from LIRA commit `cbc3595cd (#62) with the launch options of #60 and #61` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

159 routes, of which 12 are LIRA only. No route of Meilisearch is missing.

## Search

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes/{index_uid}/search` | Search with GET |  |
| POST | `/indexes/{index_uid}/search` | Search with POST |  |

## Multi-search

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/multi-search` | Perform a multi-search |  |

## Facet Search

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/indexes/{index_uid}/facet-search` | Search for facet values |  |

## Similar documents

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes/{index_uid}/similar` | Get similar documents with GET |  |
| POST | `/indexes/{index_uid}/similar` | Get similar documents with POST |  |

## Search rules

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/dynamic-search-rules` | List search rules |  |
| DELETE | `/dynamic-search-rules` | Delete all search rules. |  |
| GET | `/dynamic-search-rules/{uid}` | Get a search rule |  |
| PATCH | `/dynamic-search-rules/{uid}` | Create or update a search rule |  |
| DELETE | `/dynamic-search-rules/{uid}` | Delete a search rule |  |
| GET | `/dynamic-search-rules/{uid}/target` | View the target state of a dynamic search rule |  |

## Render templates

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/render-template` | Render template |  |

## Chats

Details: [Search routes](API-Search)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/chats` | List chat workspaces |  |
| GET | `/chats/{workspace_uid}` | Get a chat workspace |  |
| DELETE | `/chats/{workspace_uid}` | Delete a chat workspace |  |
| POST | `/chats/{workspace_uid}/chat/completions` | Request a chat completion |  |
| GET | `/chats/{workspace_uid}/settings` | Get settings of a chat workspace |  |
| PATCH | `/chats/{workspace_uid}/settings` | Update settings of a chat workspace |  |
| DELETE | `/chats/{workspace_uid}/settings` | Reset the settings of a chat workspace |  |

## Indexes

Details: [Index and document routes](API-Indexes-and-documents)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes` | List all indexes |  |
| POST | `/indexes` | Create index |  |
| GET | `/indexes/{index_uid}` | Get index |  |
| PATCH | `/indexes/{index_uid}` | Update index |  |
| DELETE | `/indexes/{index_uid}` | Delete index |  |
| POST | `/indexes/{index_uid}/compact` | Compact index |  |
| POST | `/indexes/{index_uid}/fields` | List index fields |  |
| GET | `/indexes/{index_uid}/stats` | Get stats of index |  |
| POST | `/swap-indexes` | Swap indexes |  |

## Documents

Details: [Index and document routes](API-Indexes-and-documents)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/indexes/{index_uid}/documents` | List documents with GET |  |
| POST | `/indexes/{index_uid}/documents` | Add or replace documents |  |
| PUT | `/indexes/{index_uid}/documents` | Add or update documents |  |
| DELETE | `/indexes/{index_uid}/documents` | Delete all documents |  |
| POST | `/indexes/{index_uid}/documents/delete` | Delete documents by filter |  |
| POST | `/indexes/{index_uid}/documents/delete-batch` | Delete documents by batch |  |
| POST | `/indexes/{index_uid}/documents/edit` | Edit documents by function |  |
| POST | `/indexes/{index_uid}/documents/fetch` | List documents with POST |  |
| GET | `/indexes/{index_uid}/documents/{document_id}` | Get document |  |
| DELETE | `/indexes/{index_uid}/documents/{document_id}` | Delete document |  |

## Settings

Details: [Index settings](API-Settings)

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

## Async task management

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/batches` | List batches |  |
| GET | `/batches/stream` | Stream batches changes |  |
| GET | `/batches/{batch_id}` | Get batch |  |
| GET | `/tasks` | List tasks |  |
| DELETE | `/tasks` | Delete tasks |  |
| POST | `/tasks/cancel` | Cancel tasks |  |
| POST | `/tasks/compact` | Compact task queue |  |
| GET | `/tasks/stream` | Stream tasks changes |  |
| GET | `/tasks/{task_id}` | Get task |  |
| GET | `/tasks/{task_id}/documents` | Get task's document payload |  |

## Backups

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/dumps` | Create dump |  |
| POST | `/snapshots` | Create snapshot |  |

## Experimental features

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/experimental-features` | List experimental features |  |
| PATCH | `/experimental-features` | Configure experimental features |  |
| GET | `/network` | Get network topology |  |
| PATCH | `/network` | Configure network topology |  |
| POST | `/network/control` | Network control |  |

## Export

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/export` | Export to a remote Meilisearch |  |

## Health

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/health` | Get health |  |

## Keys

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/keys` | List API keys |  |
| POST | `/keys` | Create API key |  |
| GET | `/keys/{key}` | Get API key |  |
| PATCH | `/keys/{key}` | Update API key |  |
| DELETE | `/keys/{key}` | Delete API key |  |

## Logs

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/logs/stderr` | Update target of the console logs |  |
| POST | `/logs/stream` | Retrieve logs |  |
| DELETE | `/logs/stream` | Stop retrieving logs |  |

## MCP

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| POST | `/mcp` | Model context protocol (MCP) |  |

## Stats

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/metrics` | Get Prometheus metrics |  |
| GET | `/stats` | Get stats of all indexes |  |

## Version

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/version` | Get version |  |

## Webhooks

Details: [Task and administration routes](API-Tasks-and-administration)

| Method | Path | Summary | LIRA |
|---|---|---|---|
| GET | `/webhooks` | List webhooks |  |
| POST | `/webhooks` | Create webhook |  |
| GET | `/webhooks/{uuid}` | Get webhook |  |
| PATCH | `/webhooks/{uuid}` | Update webhook |  |
| DELETE | `/webhooks/{uuid}` | Delete webhook |  |
