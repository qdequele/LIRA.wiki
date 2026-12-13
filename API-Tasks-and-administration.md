# Task and administration routes

> Generated on 2026-12-13 from LIRA commit `cbc3595cd (#62) with the launch options of #60 and #61` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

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
| POST | `/dumps` | Create dump |  |
| POST | `/snapshots` | Create snapshot |  |
| GET | `/experimental-features` | List experimental features |  |
| PATCH | `/experimental-features` | Configure experimental features |  |
| GET | `/network` | Get network topology |  |
| PATCH | `/network` | Configure network topology |  |
| POST | `/network/control` | Network control |  |
| POST | `/export` | Export to a remote Meilisearch |  |
| GET | `/health` | Get health |  |
| GET | `/keys` | List API keys |  |
| POST | `/keys` | Create API key |  |
| GET | `/keys/{key}` | Get API key |  |
| PATCH | `/keys/{key}` | Update API key |  |
| DELETE | `/keys/{key}` | Delete API key |  |
| POST | `/logs/stderr` | Update target of the console logs |  |
| POST | `/logs/stream` | Retrieve logs |  |
| DELETE | `/logs/stream` | Stop retrieving logs |  |
| POST | `/mcp` | Model context protocol (MCP) |  |
| GET | `/metrics` | Get Prometheus metrics |  |
| GET | `/stats` | Get stats of all indexes |  |
| GET | `/version` | Get version |  |
| GET | `/webhooks` | List webhooks |  |
| POST | `/webhooks` | Create webhook |  |
| GET | `/webhooks/{uuid}` | Get webhook |  |
| PATCH | `/webhooks/{uuid}` | Update webhook |  |
| DELETE | `/webhooks/{uuid}` | Delete webhook |  |

## Async task management

### GET `/batches`

**List batches.** 

Meilisearch groups compatible tasks ([asynchronous operations](https://www.meilisearch.com/docs/learn/async/asynchronous_operations)) into batches for efficient processing.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | `20` |  | Maximum number of batches to return. |
| `from` | query | integer |  |  | `uid` of the first batch returned. |
| `reverse` | query | boolean |  |  | If `true`, returns results in the reverse order, from oldest to most recent. |
| `batchUids` | query | array of integer |  |  | Permits to filter tasks by their batch uid. |
| `uids` | query | array of integer |  |  | Permits to filter tasks by their uid. |
| `canceledBy` | query | array of integer |  |  | Permits to filter tasks using the uid of the task that canceled them. It's possible to specify several task uids by separating them with the `,` character. |
| `types` | query | array of string |  |  | Permits to filter tasks by their related type. |
| `statuses` | query | array of `enqueued` \| `processing` \| `succeeded` \| `failed` \| `canceled` |  |  | Permits to filter tasks by their status. |
| `indexUids` | query | array of string |  |  | Permits to filter tasks by their related index. |
| `afterEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued after the given date. Supports RFC 3339 date format. |
| `beforeEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued before the given date. Supports RFC 3339 date format. |
| `afterStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started after the given date. Supports RFC 3339 date format. |
| `beforeStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started before the given date. Supports RFC 3339 date format. |
| `afterFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished after the given date. Supports RFC 3339 date format. |
| `beforeFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished before the given date. Supports RFC 3339 date format. |

### GET `/batches/stream`

**Stream batches changes.** 

The `/batches/stream` route returns information about [asynchronous operations](https://docs.meilisearch.com/learn/advanced/asynchronous_operations.html) (indexing, document updates, settings changes, and so on).

### GET `/batches/{batch_id}`

**Get batch.** 

Meilisearch groups compatible tasks ([asynchronous operations](https://www.meilisearch.com/docs/learn/async/asynchronous_operations)) into batches for efficient processing.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `batch_id` (required) | path | string |  |  | The unique batch identifier. |

### GET `/tasks`

**List tasks.** 

The `/tasks` route returns information about [asynchronous operations](https://docs.meilisearch.com/learn/advanced/asynchronous_operations.html) (indexing, document updates, settings changes, and so on).

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | `20` |  | Maximum number of batches to return. |
| `from` | query | integer |  |  | `uid` of the first batch returned. |
| `reverse` | query | boolean |  |  | If `true`, returns results in the reverse order, from oldest to most recent. |
| `batchUids` | query | array of integer |  |  | Permits to filter tasks by their batch uid. |
| `uids` | query | array of integer |  |  | Permits to filter tasks by their uid. |
| `canceledBy` | query | array of integer |  |  | Permits to filter tasks using the uid of the task that canceled them. It's possible to specify several task uids by separating them with the `,` character. |
| `types` | query | array of string |  |  | Permits to filter tasks by their related type. |
| `statuses` | query | array of `enqueued` \| `processing` \| `succeeded` \| `failed` \| `canceled` |  |  | Permits to filter tasks by their status. |
| `indexUids` | query | array of string |  |  | Permits to filter tasks by their related index. |
| `afterEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued after the given date. Supports RFC 3339 date format. |
| `beforeEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued before the given date. Supports RFC 3339 date format. |
| `afterStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started after the given date. Supports RFC 3339 date format. |
| `beforeStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started before the given date. Supports RFC 3339 date format. |
| `afterFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished after the given date. Supports RFC 3339 date format. |
| `beforeFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished before the given date. Supports RFC 3339 date format. |

### DELETE `/tasks`

**Delete tasks.** 

Permanently delete [tasks](https://docs.meilisearch.com/learn/advanced/asynchronous_operations.html) matching the given filters. You must provide at least one filter (e.g. `uids`, `indexUids`, `statuses`) to specify which tasks to delete.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uids` | query | array of integer |  |  | Permits to select tasks by their uid. When the `uids` query parameter is set to `*`, all task uids included. It's possible to specify several uids by separating them with the `,` character. |
| `batchUids` | query | array of integer |  |  | Lets you filter tasks by their `batchUid`. |
| `canceledBy` | query | array of integer |  |  | Permits to filter tasks using the uid of the task that canceled them. It's possible to specify several task uids by separating them with the `,` character. |
| `types` | query | array of `documentAdditionOrUpdate` \| `documentEdition` \| `documentDeletion` \| `settingsUpdate` \| `indexCreation` \| `indexDeletion` \| `indexUpdate` \| `indexSwap` \| `taskCancelation` \| `taskDeletion` \| `dumpCreation` \| `snapshotCreation` \| `export` \| `upgradeDatabase` \| `indexCompaction` \| `networkTopologyChange` \| `dsrUpdate` \| `dsrClear` |  |  | Permits to filter tasks by their related type. |
| `statuses` | query | array of `enqueued` \| `processing` \| `succeeded` \| `failed` \| `canceled` |  |  | Permits to filter tasks by their status. |
| `indexUids` | query | array of string |  |  | Permits to filter tasks by their related index. |
| `afterEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued after the given date. Supports RFC 3339 date format. |
| `beforeEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued before the given date. Supports RFC 3339 date format. |
| `afterStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started after the given date. Supports RFC 3339 date format. |
| `beforeStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started before the given date. Supports RFC 3339 date format. |
| `afterFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished after the given date. Supports RFC 3339 date format. |
| `beforeFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished before the given date. Supports RFC 3339 date format. |

### POST `/tasks/cancel`

**Cancel tasks.** 

Cancel enqueued and/or processing [tasks](https://www.meilisearch.com/docs/learn/async/asynchronous_operations). You must provide at least one filter (e.g. `uids`, `indexUids`, `statuses`) to specify which tasks to cancel.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uids` | query | array of integer |  |  | Permits to select tasks by their uid. When the `uids` query parameter is set to `*`, all task uids included. It's possible to specify several uids by separating them with the `,` character. |
| `batchUids` | query | array of integer |  |  | Lets you filter tasks by their `batchUid`. |
| `canceledBy` | query | array of integer |  |  | Permits to filter tasks using the uid of the task that canceled them. It's possible to specify several task uids by separating them with the `,` character. |
| `types` | query | array of `documentAdditionOrUpdate` \| `documentEdition` \| `documentDeletion` \| `settingsUpdate` \| `indexCreation` \| `indexDeletion` \| `indexUpdate` \| `indexSwap` \| `taskCancelation` \| `taskDeletion` \| `dumpCreation` \| `snapshotCreation` \| `export` \| `upgradeDatabase` \| `indexCompaction` \| `networkTopologyChange` \| `dsrUpdate` \| `dsrClear` |  |  | Permits to filter tasks by their related type. |
| `statuses` | query | array of `enqueued` \| `processing` \| `succeeded` \| `failed` \| `canceled` |  |  | Permits to filter tasks by their status. |
| `indexUids` | query | array of string |  |  | Permits to filter tasks by their related index. |
| `afterEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued after the given date. Supports RFC 3339 date format. |
| `beforeEnqueuedAt` | query | string |  |  | Permits to filter tasks based on their enqueuedAt time. Matches tasks enqueued before the given date. Supports RFC 3339 date format. |
| `afterStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started after the given date. Supports RFC 3339 date format. |
| `beforeStartedAt` | query | string |  |  | Permits to filter tasks based on their startedAt time. Matches tasks started before the given date. Supports RFC 3339 date format. |
| `afterFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished after the given date. Supports RFC 3339 date format. |
| `beforeFinishedAt` | query | string |  |  | Permits to filter tasks based on their finishedAt time. Matches tasks finished before the given date. Supports RFC 3339 date format. |

### POST `/tasks/compact`

**Compact task queue.** 

Trigger a compaction process on the task queue database and return its size before and after compaction. A successful compaction requires restarting the instance before it can safely resume normal writes.

### GET `/tasks/stream`

**Stream tasks changes.** 

The `/tasks/stream` route returns information about [asynchronous operations](https://docs.meilisearch.com/learn/advanced/asynchronous_operations.html) (indexing, document updates, settings changes, and so on).

### GET `/tasks/{task_id}`

**Get task.** 

Retrieve a single [task](https://www.meilisearch.com/docs/learn/async/asynchronous_operations) by its uid.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `task_id` (required) | path | integer |  |  | The task identifier. |

### GET `/tasks/{task_id}/documents`

**Get task's document payload.** 

Retrieve the document payload that was sent with this [task](https://www.meilisearch.com/docs/learn/async/asynchronous_operations). Only available for document-related tasks that are enqueued or processing.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `task_id` (required) | path | integer |  |  | The task identifier. |

## Backups

### POST `/dumps`

**Create dump.** 

Trigger a dump creation process. When complete, a dump file is written to the [dump directory](https://www.meilisearch.com/docs/learn/self_hosted/configure_meilisearch_at_launch#dump-directory). The directory is created if it does not exist.

### POST `/snapshots`

**Create snapshot.** 

Trigger a snapshot creation process. When complete, a snapshot file is written to the snapshot directory. The directory is created if it does not exist.

## Experimental features

### GET `/experimental-features`

**List experimental features.** 

Return all experimental features that can be toggled via this API, and whether each one is currently enabled or disabled.

### PATCH `/experimental-features`

**Configure experimental features.** 

Enable or disable experimental features at runtime.

Body (`application/json`): [RuntimeTogglableFeatures](#runtimetogglablefeatures)

### GET `/network`

**Get network topology.** 

Return the list of Meilisearch instances currently known to this node (self and remotes).

### PATCH `/network`

**Configure network topology.** 

Add or remove remote nodes from the network. Changes apply to the current instance’s view of the cluster.

Body (`application/json`): [Network](#network)

### POST `/network/control`

**Network control.** 

Send messages to control the progress of a network topology change task.

Body (`application/json`): [NetworkChange](#networkchange)

## Export

### POST `/export`

**Export to a remote Meilisearch.** 

Trigger an export that sends documents and settings from this instance to a remote Meilisearch server. Configure the remote URL and optional API key in the request body.

Body (`application/json`): [Export](#export)

## Health

### GET `/health`

**Get health.** 

The health check endpoint enables you to periodically test the health of your Meilisearch instance.

## Keys

### GET `/keys`

**List API keys.** 

Return all API keys configured on the instance. Results are paginated and can be filtered by offset and limit.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `offset` | query | integer | `0` |  | Number of keys to skip. Use with `limit` for pagination. |
| `limit` | query | integer | `20` |  | Maximum number of keys to return. Use with `offset` for pagination. |

### POST `/keys`

**Create API key.** 

Create a new API key with the specified name, description, actions, and index scopes.

Body (`application/json`): [CreateApiKey](#createapikey)

### GET `/keys/{key}`

**Get API key.** 

Retrieve a single API key by its `uid` or by its `key` value.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `key` (required) | path | string |  |  | The `uid` or `key` field of an existing API key. |

### PATCH `/keys/{key}`

**Update API key.** 

Update the name and description of an API key.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `key` (required) | path | string |  |  | The `uid` or `key` field of an existing API key. |

Body (`application/json`): [PatchApiKey](#patchapikey)

### DELETE `/keys/{key}`

**Delete API key.** 

Permanently delete the specified API key. The key will no longer be valid for authentication.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `key` (required) | path | string |  |  | The `uid` or `key` field of an existing API key. |

## Logs

### POST `/logs/stderr`

**Update target of the console logs.** 

Configure at runtime the level of the console logs written to stderr (e.g. debug, info, warn, error).

Body (`application/json`): [UpdateStderrLogs](#updatestderrlogs)

### POST `/logs/stream`

**Retrieve logs.** 

Stream logs over HTTP. The format of the logs depends on the configuration specified in the payload. The logs are sent as multi-part, and the stream never stops, so ensure your client can handle a long-lived connection. To stop receiving logs, call the `DELETE /logs/stream` route.

Body (`application/json`): [GetLogs](#getlogs)

### DELETE `/logs/stream`

**Stop retrieving logs.** 

Call this route to make the engine stop sending logs to the client that opened the `POST /logs/stream` connection.

## MCP

### POST `/mcp`

**Model context protocol (MCP).** 

The `/mcp` route exposes an [MCP server](https://www.meilisearch.com/docs/getting_started/integrations/mcp) for LLM applications to search Meilisearch.

Body (`application/json`): [McpQuery](#mcpquery)

## Stats

### GET `/metrics`

**Get Prometheus metrics.** 

Return metrics for the engine in Prometheus format. This route requires the `metrics` experimental feature. See [how to enable experimental features](https://www.meilisearch.com/docs/capabilities/platform/management/experimental_features).

### GET `/stats`

**Get stats of all indexes.** 

Return statistics for the Meilisearch instance and for each index. Includes database size, last update time, document counts, and indexing status per index.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `showInternalDatabaseSizes` | query | boolean |  |  | If `true`, adds `internalDatabaseSizes` to the response. |
| `sizeFormat` | query | `human` \| `raw` |  |  | Specify how to format the sizes: |

## Version

### GET `/version`

**Get version.** 

Return the current Meilisearch version, including the commit SHA and build date.

## Webhooks

### GET `/webhooks`

**List webhooks.** 

Return all webhooks registered on the instance. Each webhook is returned with its URL, optional headers, and UUID (the key value is never returned).

### POST `/webhooks`

**Create webhook.** 

Register a new webhook to receive task completion notifications. You can optionally set custom headers (e.g. for authentication) and configure the callback URL.

Body (`application/json`): [WebhookSettings](#webhooksettings)

### GET `/webhooks/{uuid}`

**Get webhook.** 

Retrieve a single webhook by its UUID.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uuid` (required) | path | string |  |  | Universally unique identifier of the webhook. |

### PATCH `/webhooks/{uuid}`

**Update webhook.** 

Update the URL or headers of an existing webhook identified by its UUID.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uuid` (required) | path | string |  |  | Universally unique identifier of the webhook. |

Body (`application/json`): [WebhookSettings](#webhooksettings)

### DELETE `/webhooks/{uuid}`

**Delete webhook.** 

Permanently remove a webhook by its UUID. The webhook will no longer receive task notifications.

Parameters:

| Name | In | Type | Default | LIRA | Description |
|---|---|---|---|---|---|
| `uuid` (required) | path | string |  |  | Universally unique identifier of the webhook. |

## Objects

#### RuntimeTogglableFeatures

Experimental features that can be toggled at runtime

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `metrics` | boolean \| null |  |  | Enable the /metrics endpoint for Prometheus metrics |
| `logsRoute` | boolean \| null |  |  | Enable the /logs route for log configuration |
| `tasksStreamingRoute` | boolean \| null |  |  | Enable the `GET /tasks/stream` and `GET /batches/stream` SSE-based routes |
| `editDocumentsByFunction` | boolean \| null |  |  | Enable document editing via JavaScript functions |
| `containsFilter` | boolean \| null |  |  | Enable the CONTAINS filter operator |
| `dynamicSearchRules` | boolean \| null |  |  | Enable dynamic search rules and the `/dynamic-search-rules` routes |
| `network` | boolean \| null |  |  | Enable network features for distributed search |
| `getTaskDocumentsRoute` | boolean \| null |  |  | Enable the route to get documents from tasks |
| `taskQueueCompactionRoute` | boolean \| null |  |  | Enable the route to compact the task queue database |
| `compositeEmbedders` | boolean \| null |  |  | Enable composite embedders for multi-source embeddings |
| `chatCompletions` | boolean \| null |  |  | Enable chat completion capabilities |
| `multimodal` | boolean \| null |  |  | Enable multimodal search with images and other media |
| `foreignKeys` | boolean \| null |  |  | Enable foreign key support for document hydration |
| `legacySearch` | boolean \| null |  |  | Enable legacy search pipeline |
| `mcpRoute` | boolean \| null |  |  | Enable the `POST /mcp` route |
| `ignoreEmbedderFailure` | boolean \| null |  |  | Ignore embedder failure |

#### Network

Network topology configuration for distributed Meilisearch

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remotes` | map of [Remote](#remote) \| null |  |  | Map of remote instance names to their configurations |
| `shards` | map of [Shard](#shard) \| null |  |  | Map of shard names to their configurations. |
| `previousShards` | map of [Shard](#shard) \| null |  |  | Previous shard configurations |
| `self` | string \| null |  |  | Name of this instance in the network |
| `leader` | string \| null |  |  | Name of the leader instance in the network |
| `previousRemotes` | map of [Remote](#remote) \| null |  |  | Previous remote configurations |

#### NetworkChange

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `origin` (required) | [Origin](#origin) |  |  | The origin of this message |
| `message` (required) | [Message](#message) |  |  | Message to send to control the network topology change task. |

#### Export

Request body for exporting data to a remote Meilisearch instance

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `url` (required) | string |  |  | URL of the destination Meilisearch instance |
| `apiKey` | string \| null |  |  | API key for authenticating with the destination instance |
| `payloadSize` | string \| null |  |  | Maximum payload size per request |
| `indexes` | map of [ExportIndexSettings](#exportindexsettings) \| null |  |  | Index patterns to export with their settings |

#### CreateApiKey

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `description` | string \| null |  |  | A description for the key. `null` if empty. |
| `name` | string \| null |  |  | A human-readable name for the key. `null` if empty. |
| `uid` | string \| null |  |  | A uuid v4 to identify the API Key. If not specified, it's generated by Meilisearch. |
| `actions` (required) | array of `*` \| `search` \| `documents.*` \| `documents.add` \| `documents.get` \| `documents.delete` \| `indexes.*` \| `indexes.create` \| `indexes.get` \| `indexes.update` \| `indexes.delete` \| `indexes.swap` \| `tasks.*` \| `tasks.cancel` \| `tasks.delete` \| `tasks.get` \| `settings.*` \| `settings.get` \| `settings.update` \| `stats.*` \| `stats.get` \| `metrics.*` \| `metrics.get` \| `dumps.*` \| `dumps.create` \| `snapshots.*` \| `snapshots.create` \| `version` \| `keys.create` \| `keys.get` \| `keys.update` \| `keys.delete` \| `experimental.get` \| `experimental.update` \| `export` \| `network.get` \| `network.update` \| `chatCompletions` \| `chats.*` \| `chats.get` \| `chats.delete` \| `chatsSettings.*` \| `chatsSettings.get` \| `chatsSettings.update` \| `*.get` \| `webhooks.get` \| `webhooks.update` \| `webhooks.delete` \| `webhooks.create` \| `webhooks.*` \| `indexes.compact` \| `fields.post` \| `tasks.compact` \| `dynamicSearchRules.get` \| `dynamicSearchRules.create` \| `dynamicSearchRules.update` \| `dynamicSearchRules.delete` \| `dynamicSearchRules.*` |  |  | A list of actions permitted for the key. `["*"]` for all actions, which is not recommended for production. The `*` character can be used as a wildcard when located at the last position. e.g. `documents.*` to authorize… |
| `indexes` (required) | array of string |  |  | A list of accessible indexes permitted for the key. `["*"]` for all indexes. The `*` character can be used as a wildcard when located at the last position. e.g. `products_*` to allow access to all indexes whose names… |
| `expiresAt` (required) | string \| null |  |  | Represent the expiration date and time as RFC 3339 format. `null` equals to no expiration time. Set to `null` to create a key that never expires. Once a key is past its expiry date, using it returns an error. |

#### PatchApiKey

Request body for updating an existing API key. Only the name and description can be modified - other properties like actions, indexes, and expiration are immutable after creation.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `description` | string \| null |  |  | A new description for the API key. Pass `null` to remove the existing description. Useful for documenting the purpose or usage of the key. |
| `name` | string \| null |  |  | A new human-readable name for the API key. Pass `null` to remove the existing name. Use this to identify keys by purpose, such as "Production Search Key" or "CI/CD Indexing Key". |

#### UpdateStderrLogs

Request body for updating stderr log configuration

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `target` | string | `"info"` |  | Log targets to filter. Format: code_part=log_level (e.g., milli=trace,actix_web=off) |

#### GetLogs

Request body for streaming logs

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `target` | string | `"info"` |  | Log targets to filter. Format: code_part=log_level (e.g., milli=trace,actix_web=off) |
| `mode` | `human` \| `json` \| `profile` | `"Human"` |  | Output format for log entries. `human` provides readable text output, `json` provides structured JSON for parsing, and `profile` outputs Firefox profiler format for performance visualization. |
| `profileMemory` | boolean | `false` |  | Enable memory profiling (only useful with profile mode, significantly slows down the engine) |

#### McpQuery

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `jsonrpc` (required) | string |  |  | Defines the version of a JSON-RPC request. |
| `id` (required) | [RequestId](#requestid) |  |  | Defines the id of a JSON-RPC request. |
| `method` (required) | string |  |  | The method to call using the JSON-RPC format. |
| `params` (required) | [ParamsWithMeta](#paramswithmeta) |  |  | The parameters to call the method with following the JSON-RPC format. |

#### WebhookSettings

Configuration for a webhook endpoint

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `url` | string \| null |  |  | URL endpoint to call when tasks complete. |
| `headers` | map of string \| null |  |  | HTTP headers to include in webhook requests. |

#### Remote

Configuration for a remote Meilisearch instance

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `url` | string \| null |  |  | URL of the remote instance |
| `searchApiKey` | string \| null |  |  | API key for search operations on this remote |
| `writeApiKey` | string \| null |  |  | API key for write operations on this remote |

#### Shard

Configuration for a named shard of the network

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remotes` | array of string \| null |  |  | List of remotes that own this shard. |
| `addRemotes` | array of string \| null |  |  | Remotes to add to the list of owners of this shard. |
| `removeRemotes` | array of string \| null |  |  | Remotes to remove from the list of owners of this shard. |

#### Origin

Information about the origin of a task in a distributed Meilisearch deployment. This tracks where a task was originally created before being replicated to other nodes.

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remoteName` (required) | string |  |  | The name of the remote Meilisearch instance where this task originated. This corresponds to a remote defined in the network configuration. |
| `taskUid` (required) | integer |  |  | The unique task identifier on the originating remote. This allows tracking the same task across different nodes in the network. |
| `networkVersion` | string |  |  | The version of the network topology when this task was created. Used to ensure consistent task routing during network topology changes. |

#### Message

One of: object

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remote` (required) | string |  |  | Name of the remote that will no longer export any document to this instance. |
| `type` (required) | `exportNoIndexForRemote` |  |  |  |

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remote` (required) | string |  |  | Name of the remote that finished importing its documents. |
| `successful` (required) | boolean |  |  | Whether the import was successful. |
| `type` (required) | `importFinishedForRemote` |  |  |  |

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `remote` (required) | string |  |  | Name of the remote whose status will be changed. |
| `status` (required) | `enqueued` \| `processing` \| `succeeded` \| `failed` \| `canceled` |  |  | The new status for the remote. |
| `type` (required) | `statusChangeForRemote` |  |  |  |

#### ExportIndexSettings

Export settings for a specific index

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `filter` | string \| null |  |  | Filter expression to select which documents to export |
| `overrideSettings` | boolean \| null | `false` |  | Whether to override settings on the destination index |

#### RequestId

The request ID MUST NOT match the ID of any other request the sender has issued and not yet received a response for

One of: integer | string

#### ParamsWithMeta

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `_meta` | [McpClientMeta](#mcpclientmeta) \| null |  |  | The _meta property used by the MCP protocol. |
| `name` | string \| null |  |  | The tool name to call used by the MCP protocol. |
| `arguments` | any |  |  | The arguments to give to the tool from the MCP protocol. |

#### McpClientMeta

| Field | Type | Default | LIRA | Description |
|---|---|---|---|---|
| `io.modelcontextprotocol/protocolVersion` (required) | string |  |  |  |
| `io.modelcontextprotocol/clientInfo` (required) | any |  |  |  |
| `io.modelcontextprotocol/clientCapabilities` | any |  |  |  |
