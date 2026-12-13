# Index and document routes

> Generated on 2026-12-13 from LIRA commit `cbc3595cd (#62) with the launch options of #60 and #61` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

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

## Indexes

### GET `/indexes`

**List all indexes.** 

Returns a paginated list of indexes. Use the `offset` and `limit` query parameters to page through results.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `offset` | query | integer |  |  | The number of indexes to skip before starting to retrieve anything. |
| `limit` | query | integer | `20` |  | The number of indexes to retrieve. |

### POST `/indexes`

**Create index.** 

Create a new index with an optional [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key).

Body (`application/json`): [IndexCreateRequest](#indexcreaterequest)

### GET `/indexes/{index_uid}`

**Get index.** 

Retrieve the metadata of a single index: its uid, [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key), and creation/update timestamps.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### PATCH `/indexes/{index_uid}`

**Update index.** 

Update the [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) or uid of an index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [UpdateIndexRequest](#updateindexrequest)

### DELETE `/indexes/{index_uid}`

**Delete index.** 

Permanently delete an index and all its documents, settings, and task history.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### POST `/indexes/{index_uid}/compact`

**Compact index.** 

Trigger a compaction process on the specified index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

### POST `/indexes/{index_uid}/fields`

**List index fields.** 

Returns a paginated list of fields in the index with their metadata: whether they are displayed, searchable, sortable, filterable, distinct, have a custom ranking rule (asc/desc), and for filterable fields the sort order for facet values.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index whose fields to list. |

Body (`application/json`): [ListFields](#listfields)

### GET `/indexes/{index_uid}/stats`

**Get stats of index.** 

Return statistics for a single index: document count, database size, indexing status, and field distribution.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `showInternalDatabaseSizes` | query | boolean |  |  | If `true`, adds `internalDatabaseSizes` to the response. |
| `sizeFormat` | query | `human` \| `raw` |  |  | Specify how to format the sizes: |

### POST `/swap-indexes`

**Swap indexes.** 

Swap the documents, primary key, settings, and task history of two or more indexes.

Body (`application/json`): array of [SwapIndexesPayload](#swapindexespayload)

## Documents

### GET `/indexes/{index_uid}/documents`

**List documents with GET.** 

Retrieve documents in batches using query parameters for offset, limit, and optional filtering.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `offset` | query | integer | `0` |  | Number of documents to skip in the response. Use this parameter together with `limit` to paginate through large document sets. |
| `limit` | query | integer | `20` |  | Maximum number of documents to return in a single response. Use together with `offset` for pagination. |
| `fields` | query | array of string |  |  | Comma-separated list of document attributes to include in the response. Use `*` to retrieve all attributes. |
| `retrieveVectors` | query | boolean | `false` |  | When `true`, includes vector embeddings in the response for documents that have them. This is useful when you need to inspect or export vector data. |
| `ids` | query | array of string |  |  | Comma-separated list of document IDs to retrieve. Only documents with matching IDs will be returned. If not specified, all documents matching other criteria are returned. |
| `filter` | query | string |  |  | Filter expression to select which documents to return. Attributes must be added to the `filterableAttributes` index setting before they can be used in filters. Only accepts string expressions (not array syntax). |
| `sort` | query | string |  |  | Attribute(s) to sort the documents by. Format: `attribute:asc` or `attribute:desc`. Multiple sort criteria can be comma-separated. |
| `useNetwork` | query | boolean |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |

### POST `/indexes/{index_uid}/documents`

**Add or replace documents.** 

Add a list of documents or replace them if they already exist.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `primaryKey` | query | string |  |  | The [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) field for uniquely identifying each document. This parameter is optional and can only be set the first time documents are added to… |
| `csvDelimiter` | query | string | `","` |  | Customize the CSV column delimiter when importing CSV documents. Must be a single ASCII character. Only valid when the content type is `text/csv`; using this parameter with `application/json` or `application/x-ndjson`… |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |
| `skipCreation` | query | boolean |  |  | When set to `true`, only updates existing documents and skips creating new ones. Documents that don't already exist in the index will be ignored. This is useful for partial updates where you only want to modify… |

Body (`application/json`): any

### PUT `/indexes/{index_uid}/documents`

**Add or update documents.** 

Add a list of documents or update them if they already exist.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `primaryKey` | query | string |  |  | The [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) field for uniquely identifying each document. This parameter is optional and can only be set the first time documents are added to… |
| `csvDelimiter` | query | string | `","` |  | Customize the CSV column delimiter when importing CSV documents. Must be a single ASCII character. Only valid when the content type is `text/csv`; using this parameter with `application/json` or `application/x-ndjson`… |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |
| `skipCreation` | query | boolean |  |  | When set to `true`, only updates existing documents and skips creating new ones. Documents that don't already exist in the index will be ignored. This is useful for partial updates where you only want to modify… |

Body (`application/json`): any

### DELETE `/indexes/{index_uid}/documents`

**Delete all documents.** 

Permanently delete all documents in the specified index. Settings and index metadata are preserved.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |

### POST `/indexes/{index_uid}/documents/delete`

**Delete documents by filter.** 

Delete all documents in the index that match the given filter expression.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |

Body (`application/json`): [DocumentDeletionByFilter](#documentdeletionbyfilter)

### POST `/indexes/{index_uid}/documents/delete-batch`

**Delete documents by batch.** 

Delete multiple documents in one request by providing an array of [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) values.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |

Body (`application/json`): array of any

### POST `/indexes/{index_uid}/documents/edit`

**Edit documents by function.** 

Use a [RHAI function](https://rhai.rs/book/engine/hello-world.html) to edit one or more documents directly in Meilisearch. The function receives each document and returns the modified document.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |

Body (`application/json`): [DocumentEditionByFunction](#documenteditionbyfunction)

### POST `/indexes/{index_uid}/documents/fetch`

**List documents with POST.** 

Retrieve a set of documents with optional filtering, sorting, and pagination. Use the request body to specify filters, sort order, and which fields to return.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |

Body (`application/json`): [BrowseQuery](#browsequery)

### GET `/indexes/{index_uid}/documents/{document_id}`

**Get document.** 

Retrieve a single document by its [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `document_id` (required) | path | string |  |  | The document identifier. |
| `fields` | query | array of string |  |  | Comma-separated list of document attributes to include in the response. Use `*` to retrieve all attributes. |
| `retrieveVectors` | query | boolean | `false` |  | When `true`, includes the vector embeddings in the response for this document. This is useful when you need to inspect or export vector data. |
| `useNetwork` | query | boolean |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |

### DELETE `/indexes/{index_uid}/documents/{document_id}`

**Delete document.** 

Delete a single document by its [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key).

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `index_uid` (required) | path | string |  |  | Unique identifier of the index. |
| `document_id` (required) | path | string |  |  | Document identifier. |
| `customMetadata` | query | string |  |  | A string that can be used to identify and filter tasks. This metadata is stored with the task and returned in task responses. Useful for tracking tasks from external systems or associating tasks with specific… |

## Objects

#### IndexCreateRequest

Request body for creating a new index

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `uid` (required) | string |  |  | Unique identifier for the index |
| `primaryKey` | string \| null |  |  | [Primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) of the index |

#### UpdateIndexRequest

Request body for updating an existing index

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `primaryKey` | string \| null |  |  | New [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) of the index |
| `uid` | string \| null |  |  | New uid for the index (for renaming) |

#### ListFields

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `offset` | integer | `0` |  | Number of fields to skip. |
| `limit` | integer | `20` |  | Maximum number of fields to return. |
| `filter` | [ListFieldsFilter](#listfieldsfilter) \| null |  |  | Optional filter to restrict which fields are returned (e.g. by attribute patterns or by capability: displayed, searchable, sortable, filterable, etc.). |

#### SwapIndexesPayload

Request body for swapping two indexes

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `indexes` (required) | array of string |  |  | Array of the two index names to be swapped |
| `rename` | boolean | `false` |  | If true, rename the first index to the second instead of swapping |

#### DocumentDeletionByFilter

Request body for deleting documents by filter

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `filter` (required) | any |  |  | Filter expression to match documents for deletion. Attributes must be in `filterableAttributes` before they can be used. Accepts a string or an array of arrays. Sending an empty filter will return a `bad_request` error. |

#### DocumentEditionByFunction

Request body for editing documents using a RHAI function

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `filter` | any |  |  | Filter expression to select which documents to edit. If omitted, all documents in the index will be processed. Attributes must be in `filterableAttributes` to be used. |
| `context` | any |  |  | Arbitrary data to pass into the function scope. |
| `function` (required) | string |  |  | A [RHAI](https://rhai.rs) function string to apply to each document. The function has access to a `doc` variable representing the current document. Modify `doc` fields to update the document. Return `null` or `()` to… |

#### BrowseQuery

Request body for browsing and retrieving documents from an index. Use this to fetch documents with optional filtering, sorting, and pagination. This is useful for displaying document lists, exporting data, or inspecting index contents.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `offset` | integer | `0` |  | Number of documents to skip in the response. Use together with `limit` for pagination through large document sets. |
| `limit` | integer | `20` |  | Maximum number of documents to return in a single response. Use together with `offset` for pagination. Higher values return more results but may increase response time and memory usage. |
| `fields` | array of string \| null |  |  | Array of document attributes to include in the response. If not specified, all attributes listed in the `displayedAttributes` setting are returned. Use this to reduce response size by only requesting the fields you need. |
| `retrieveVectors` | boolean | `false` |  | When `true`, includes the vector embeddings in the response for documents that have them. This is useful when you need to inspect or export vector data. |
| `ids` | array of string \| null |  |  | Array of specific document IDs to retrieve. Only documents with matching [primary key](https://www.meilisearch.com/docs/learn/getting_started/primary_key) values will be returned. If not specified, all documents… |
| `filter` | any |  |  | Filter expression to select which documents to return. Attributes must be added to the `filterableAttributes` index setting before they can be used in filters. Accepts a string or an array of arrays of strings for… |
| `sort` | array of string \| null |  |  | Array of attributes to sort the documents by. Each entry should be in the format `attribute:direction` where direction is either `asc` (ascending) or `desc` (descending). |
| `useNetwork` | boolean \| null |  |  | Requires the `network` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features). |

#### ListFieldsFilter

Filter fields by attribute name patterns or by capability (displayed, searchable, sortable, etc.). All criteria are ANDed.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `attributePatterns` | [AttributePatterns](#attributepatterns) \| null |  |  | Only include fields whose names match these patterns (e.g. `["title", "desc*"]`). |
| `displayed` | boolean \| null |  |  | Only include fields that are displayed (true) or not displayed (false) in search results. |
| `searchable` | boolean \| null |  |  | Only include fields that are searchable (true) or not searchable (false). |
| `sortable` | boolean \| null |  |  | Only include fields that are sortable (true) or not sortable (false). |
| `distinct` | boolean \| null |  |  | Only include fields that are used as distinct attribute (true) or not (false). |
| `rankingRule` | boolean \| null |  |  | Only include fields that have a custom ranking rule (asc/desc) (true) or not (false). |
| `filterable` | boolean \| null |  |  | Only include fields that are filterable (true) or not filterable (false). |

#### AttributePatterns

A collection of patterns used to match attribute names. Patterns can include wildcards (`*`) for flexible matching.

Type: array of string
