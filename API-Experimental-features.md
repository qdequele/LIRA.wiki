# Experimental features

> Generated on 2026-12-13 from LIRA commit `cbc3595cd (#62) with the launch options of #60 and #61` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

Runtime features, read with `GET /experimental-features` and changed with `PATCH /experimental-features`. Launch options that start with `--experimental-` are on the [launch options](API-Launch-options) page.

| Feature | Type | Default | LIRA | Description |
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
