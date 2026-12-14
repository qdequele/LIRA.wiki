# Launch options

> Generated on 2026-12-14 from LIRA commit `848c583e8` by `tools/api_reference.py`, and compared with Meilisearch at the fork point, `94a613c79 (Meilisearch v1.60.0)`. Do not edit by hand: run the script again.
>
> **`LIRA only`** marks what Meilisearch does not have. **`LIRA changed`** marks what both have with a different default.

71 options of the `meilisearch` binary, from `--help`. Each one can also be set by its environment variable or in the configuration file.

| Option | Environment variable | Default | LIRA | Description |
|---|---|---|---|---|
| `--config-file-path` <CONFIG_FILE_PATH> |  |  |  | Set the path to a configuration file that should be used to setup the engine. Format must be TOML |
| `--db-path` <DB_PATH> | `MEILI_DB_PATH` | `./data.ms` |  | Designates the location where database files will be created and retrieved |
| `--dump-dir` <DUMP_DIR> | `MEILI_DUMP_DIR` | `dumps/` |  | Sets the directory where Meilisearch will create dump files |
| `--env` <ENV> | `MEILI_ENV` | `development` |  | Configures the instance's environment. Value must be either `production` or `development` Values: development, production. |
| `--experimental-adaptive-indexing-threads` | `MEILI_EXPERIMENTAL_ADAPTIVE_INDEXING_THREADS` |  | **`LIRA only`** | Experimental: each indexing batch chooses its number of indexing threads from the search load of the last 60 seconds. With no search, a batch uses every core, or `--max-indexing-threads` when it is set; with searches, it leaves two threads per search request… |
| `--experimental-allowed-ip-networks` <EXPERIMENTAL_ALLOWED_IP_NETWORKS> | `MEILI_EXPERIMENTAL_ALLOWED_IP_NETWORKS` |  |  | Experimental control over IP policy. |
| `--experimental-config-embedder-failure-modes` <EXPERIMENTAL_CONFIG_EMBEDDER_FAILURE_MODES> | `MEILI_EXPERIMENTAL_CONFIG_EMBEDDER_FAILURE_MODES` |  |  | Experimental embedder failure modes feature |
| `--experimental-contains-filter` | `MEILI_EXPERIMENTAL_CONTAINS_FILTER` |  |  | Experimental contains filter feature. For more information, see: <https://github.com/orgs/meilisearch/discussions/763> |
| `--experimental-documents-compression` | `MEILI_EXPERIMENTAL_DOCUMENTS_COMPRESSION` |  | **`LIRA only`** | Experimental: compresses the stored documents of each index with a zstd dictionary trained on its documents, once the index holds at least 1,000 documents. The next batch on an index brings its documents to the format the option asks for: it compresses them… |
| `--experimental-drop-search-after` <EXPERIMENTAL_DROP_SEARCH_AFTER> | `MEILI_EXPERIMENTAL_DROP_SEARCH_AFTER` | `60` |  | Experimental drop search after. For more information, see: <https://github.com/orgs/meilisearch/discussions/783> |
| `--experimental-embedding-cache-entries` <EXPERIMENTAL_EMBEDDING_CACHE_ENTRIES> | `MEILI_EXPERIMENTAL_EMBEDDING_CACHE_ENTRIES` | `0` |  | Enables experimental caching of search query embeddings. The value represents the maximal number of entries in the cache of each distinct embedder. |
| `--experimental-enable-logs-route` | `MEILI_EXPERIMENTAL_ENABLE_LOGS_ROUTE` |  |  | Experimental logs route feature. For more information, see: <https://github.com/orgs/meilisearch/discussions/721> |
| `--experimental-enable-metrics` | `MEILI_EXPERIMENTAL_ENABLE_METRICS` |  |  | Experimental metrics feature. For more information, see: <https://github.com/meilisearch/meilisearch/discussions/3518> |
| `--experimental-enable-tasks-streaming-route` | `MEILI_EXPERIMENTAL_ENABLE_TASKS_STREAMING_ROUTE` |  |  | Experimental tasks and batches routes feature. For more information, see: <https://github.com/orgs/meilisearch/discussions/889> |
| `--experimental-equality-only-facet-values` | `MEILI_EXPERIMENTAL_EQUALITY_ONLY_FACET_VALUES` |  | **`LIRA only`** | Experimental: a field that is faceted only for equality filters (no comparison, no sort, no `:asc`/`:desc` ranking rule, not the distinct attribute, no facet search, not a geo field) keeps no per-document facet values (`field_id_docid_facet_f64s` and… |
| `--experimental-equality-only-number-levels` | `MEILI_EXPERIMENTAL_EQUALITY_ONLY_NUMBER_LEVELS` |  | **`LIRA only`** | Experimental: a number field that is faceted only for equality filters (`=`, `!=`, `IN`), with no comparison, no sort and no `:asc`/`:desc` ranking rule, gets no facet levels above level 0, as string fields already do. These filters only read level 0. Off by… |
| `--experimental-legacy-search-default` | `MEILI_EXPERIMENTAL_LEGACY_SEARCH` |  |  | Experimental legacy search feature. |
| `--experimental-limit-batched-tasks-total-size` <EXPERIMENTAL_LIMIT_BATCHED_TASKS_TOTAL_SIZE> | `MEILI_EXPERIMENTAL_LIMIT_BATCHED_TASKS_TOTAL_SIZE` |  |  | Experimentally controls the maximum total size, in bytes, of tasks that will be processed simultaneously. When unspecified, defaults to half of the maximum indexing memory and clamped to 10 GiB. |
| `--experimental-logs-mode` <EXPERIMENTAL_LOGS_MODE> | `MEILI_EXPERIMENTAL_LOGS_MODE` | `HUMAN` |  | Experimental logs mode feature. For more information, see: <https://github.com/orgs/meilisearch/discussions/723> |
| `--experimental-max-concurrent-index-batches` <EXPERIMENTAL_MAX_CONCURRENT_INDEX_BATCHES> | `MEILI_EXPERIMENTAL_MAX_CONCURRENT_INDEX_BATCHES` | `1` | **`LIRA only`** | Experimentally processes batches of document and settings operations on different indexes at the same time. The value is the maximum number of such batches that run together; they share the indexing threads and split `--max-indexing-memory` between them.… |
| `--experimental-max-number-of-batched-tasks` <EXPERIMENTAL_MAX_NUMBER_OF_BATCHED_TASKS> | `MEILI_EXPERIMENTAL_MAX_NUMBER_OF_BATCHED_TASKS` | `18446744073709551615` |  | Experimentally reduces the maximum number of tasks that will be processed at once, see: <https://github.com/orgs/meilisearch/discussions/713> |
| `--experimental-nb-searches-per-core` <EXPERIMENTAL_NB_SEARCHES_PER_CORE> | `MEILI_EXPERIMENTAL_NB_SEARCHES_PER_CORE` | `4` |  | Experimental number of searches per core. For more information, see: <https://github.com/orgs/meilisearch/discussions/784> |
| `--experimental-numeric-cache-keys` | `MEILI_EXPERIMENTAL_NUMERIC_CACHE_KEYS` |  | **`LIRA only`** | Experimental numeric cache keys. During a document import, each indexing thread gives each distinct word a number, and the caches of the word databases and of the word pair proximities are keyed on these numbers instead of on the bytes of the words. The… |
| `--experimental-ordered-document-writes` | `MEILI_EXPERIMENTAL_ORDERED_DOCUMENT_WRITES` |  | **`LIRA only`** | Experimental: sends the documents of a batch to the database in document id order, and appends the new documents at the end of the documents database, which leaves its pages full. Off by default, to compare it with the previous writes on the same binary |
| `--experimental-ordered-index-writes` | `MEILI_EXPERIMENTAL_ORDERED_INDEX_WRITES` |  | **`LIRA only`** | Experimental: sends the word and facet postings to the database in ascending key order. Off by default, to compare it with the previous merge on the same binary |
| `--experimental-parallel-cache-freeze` | `MEILI_EXPERIMENTAL_PARALLEL_CACHE_FREEZE` |  | **`LIRA only`** | Experimental parallel cache freeze. Before a merge, the entries that the indexing threads spilled to disk are sorted and written on all the indexing threads, instead of on one. It shortens document imports that use many indexing threads |
| `--experimental-personalization-api-key` <EXPERIMENTAL_PERSONALIZATION_API_KEY> | `MEILI_EXPERIMENTAL_PERSONALIZATION_API_KEY` |  |  | Experimental personalization API key feature. |
| `--experimental-reduce-indexing-memory-usage` | `MEILI_EXPERIMENTAL_REDUCE_INDEXING_MEMORY_USAGE` |  |  | Experimental RAM reduction during indexing, do not use in production, see: <https://github.com/meilisearch/product/discussions/652> |
| `--experimental-s3-compression-level` <EXPERIMENTAL_S3_COMPRESSION_LEVEL> | `MEILI_EXPERIMENTAL_S3_COMPRESSION_LEVEL` | `0` |  | The compression level. Defaults to no compression (0). |
| `--experimental-s3-max-in-flight-parts` <EXPERIMENTAL_S3_MAX_IN_FLIGHT_PARTS> | `MEILI_EXPERIMENTAL_S3_MAX_IN_FLIGHT_PARTS` | `10` |  | The maximum number of parts that can be uploaded in parallel. |
| `--experimental-s3-multipart-part-size` <EXPERIMENTAL_S3_MULTIPART_PART_SIZE> | `MEILI_EXPERIMENTAL_S3_MULTIPART_PART_SIZE` | `393216000` |  | The size of the multipart parts. |
| `--experimental-s3-role-arn` <EXPERIMENTAL_S3_ROLE_ARN> | `MEILI_EXPERIMENTAL_S3_ROLE_ARN` |  |  | The IAM role ARN for web identity federation. Conflicts with --s3-access-key and --s3-secret-key |
| `--experimental-s3-signature-duration-seconds` <EXPERIMENTAL_S3_SIGNATURE_DURATION_SECONDS> | `MEILI_EXPERIMENTAL_S3_SIGNATURE_DURATION_SECONDS` | `28800` |  | The signature duration for the multipart upload. |
| `--experimental-s3-web-identity-token-file` <EXPERIMENTAL_S3_WEB_IDENTITY_TOKEN_FILE> | `MEILI_EXPERIMENTAL_S3_WEB_IDENTITY_TOKEN_FILE` |  |  | The path to the web identity token file. Conflicts with --s3-access-key and --s3-secret-key |
| `--experimental-search-queue-size` <EXPERIMENTAL_SEARCH_QUEUE_SIZE> | `MEILI_EXPERIMENTAL_SEARCH_QUEUE_SIZE` | `1000` |  | Experimental search queue size. For more information, see: <https://github.com/orgs/meilisearch/discussions/729> |
| `--experimental-search-threads` <EXPERIMENTAL_SEARCH_THREADS> | `MEILI_EXPERIMENTAL_SEARCH_THREADS` | `0` | **`LIRA only`** | Experimental: number of extra threads search requests share to run their independent parts at the same time. |
| `--experimental-word-pair-ids` | `MEILI_EXPERIMENTAL_WORD_PAIR_IDS` |  | **`LIRA only`** | Experimental word pair numbering. During a document import, each distinct word of a document gets a number, and the word pairs of the proximity database are computed and sorted on those numbers instead of on copies of the words |
| `--experimental-writer-leaf-finger` | `MEILI_EXPERIMENTAL_WRITER_LEAF_FINGER` |  | **`LIRA only`** | Experimental: turns on ZeroDB's leaf finger for the databases that the indexing writer fills, during the write transaction of the batch. A put whose key falls in the leaf of the previous put then skips the descent from the root. Meant to be used with… |
| `--help` |  |  |  | Print help (see a summary with '-h') |
| `--http-addr` <HTTP_ADDR> | `MEILI_HTTP_ADDR` | `localhost:7700` |  | Sets the HTTP address and port Meilisearch will use |
| `--http-payload-size-limit` <HTTP_PAYLOAD_SIZE_LIMIT> | `MEILI_HTTP_PAYLOAD_SIZE_LIMIT` | `100000000` |  | Sets the maximum size of accepted payloads. Value must be given in bytes or explicitly stating a base unit (for instance: 107374182400, '107.7Gb', or '107374 Mb') |
| `--ignore-dump-if-db-exists` | `MEILI_IGNORE_DUMP_IF_DB_EXISTS` |  |  | Prevents a Meilisearch instance with an existing database from throwing an error when using `--import-dump`. Instead, the dump will be ignored and Meilisearch will launch using the existing database. |
| `--ignore-missing-dump` | `MEILI_IGNORE_MISSING_DUMP` |  |  | Prevents Meilisearch from throwing an error when `--import-dump` does not point to a valid dump file. Instead, Meilisearch will start normally without importing any dump. |
| `--ignore-missing-snapshot` | `MEILI_IGNORE_MISSING_SNAPSHOT` |  |  | Prevents a Meilisearch instance from throwing an error when `--import-snapshot` does not point to a valid snapshot file. |
| `--ignore-snapshot-if-db-exists` | `MEILI_IGNORE_SNAPSHOT_IF_DB_EXISTS` |  |  | Prevents a Meilisearch instance with an existing database from throwing an error when using `--import-snapshot`. Instead, the snapshot will be ignored and Meilisearch will launch using the existing database. |
| `--import-dump` <IMPORT_DUMP> | `MEILI_IMPORT_DUMP` |  |  | Imports the dump file located at the specified path. Path must point to a `.dump` file. If a database already exists, Meilisearch will throw an error and abort launch |
| `--import-snapshot` <IMPORT_SNAPSHOT> | `MEILI_IMPORT_SNAPSHOT` |  |  | Launches Meilisearch after importing a previously-generated snapshot at the given filepath |
| `--log-level` <LOG_LEVEL> | `MEILI_LOG_LEVEL` | `INFO` |  | Defines how much detail should be present in Meilisearch's logs. |
| `--master-key` <MASTER_KEY> | `MEILI_MASTER_KEY` |  |  | Sets the instance's master key, automatically protecting all routes except `GET /health` |
| `--max-indexing-memory` <MAX_INDEXING_MEMORY> | `MEILI_MAX_INDEXING_MEMORY` | `"21.333333333022892 GiB"` |  | Sets the maximum amount of RAM Meilisearch can use when indexing. By default, Meilisearch uses no more than two thirds of available memory |
| `--max-indexing-threads` <MAX_INDEXING_THREADS> | `MEILI_MAX_INDEXING_THREADS` | `unlimited` |  | Sets the maximum number of threads Meilisearch can use during indexation. By default, the indexer avoids using more than half of a machine's total processing units. This ensures Meilisearch is always ready to perform searches, even while you are updating an… |
| `--no-analytics` | `MEILI_NO_ANALYTICS` |  |  | Deactivates Meilisearch's built-in telemetry when provided. |
| `--s3-access-key` <S3_ACCESS_KEY> | `MEILI_S3_ACCESS_KEY` |  |  | The S3 access key. Conflicts with --experimental-s3-role-arn and --experimental-s3-web-identity-token-file |
| `--s3-bucket-name` <S3_BUCKET_NAME> | `MEILI_S3_BUCKET_NAME` |  |  | The bucket name |
| `--s3-bucket-region` <S3_BUCKET_REGION> | `MEILI_S3_BUCKET_REGION` |  |  | The region in the format us-east-1 |
| `--s3-bucket-url` <S3_BUCKET_URL> | `MEILI_S3_BUCKET_URL` |  |  | The S3 bucket URL in the format https://s3.<region>.amazonaws.com |
| `--s3-secret-key` <S3_SECRET_KEY> | `MEILI_S3_SECRET_KEY` |  |  | The S3 secret key. Conflicts with --experimental-s3-role-arn and --experimental-s3-web-identity-token-file |
| `--s3-snapshot-prefix` <S3_SNAPSHOT_PREFIX> | `MEILI_S3_SNAPSHOT_PREFIX` |  |  | The prefix path where to put the snapshot, uses normal slashes (/) |
| `--schedule-snapshot` [<SNAPSHOT_INTERVAL_SEC>] | `MEILI_SCHEDULE_SNAPSHOT` | `""` |  | Activates scheduled snapshots when provided. Snapshots are disabled by default. |
| `--snapshot-dir` <SNAPSHOT_DIR> | `MEILI_SNAPSHOT_DIR` | `snapshots/` |  | Sets the directory where Meilisearch will store snapshots |
| `--ssl-auth-path` <SSL_AUTH_PATH> | `MEILI_SSL_AUTH_PATH` |  |  | Enables client authentication in the specified path |
| `--ssl-cert-path` <SSL_CERT_PATH> | `MEILI_SSL_CERT_PATH` |  |  | Sets the server's SSL certificates |
| `--ssl-key-path` <SSL_KEY_PATH> | `MEILI_SSL_KEY_PATH` |  |  | Sets the server's SSL key files |
| `--ssl-ocsp-path` <SSL_OCSP_PATH> | `MEILI_SSL_OCSP_PATH` |  |  | Sets the server's OCSP file. *Optional* |
| `--ssl-require-auth` | `MEILI_SSL_REQUIRE_AUTH` |  |  | Makes SSL authentication mandatory |
| `--ssl-resumption` | `MEILI_SSL_RESUMPTION` |  |  | Activates SSL session resumption |
| `--ssl-tickets` | `MEILI_SSL_TICKETS` |  |  | Activates SSL tickets |
| `--task-webhook-authorization-header` <TASK_WEBHOOK_AUTHORIZATION_HEADER> | `MEILI_TASK_WEBHOOK_AUTHORIZATION_HEADER` |  |  | The Authorization header to send on the webhook URL whenever a task finishes so a third party can be notified. See also the dedicated API `/webhooks` |
| `--task-webhook-url` <TASK_WEBHOOK_URL> | `MEILI_TASK_WEBHOOK_URL` |  |  | Called whenever a task finishes so a third party can be notified. See also the dedicated API `/webhooks` |
| `--upgrade-db` | `MEILI_UPGRADE_DB` |  |  | Upgrade the database from a previous Meilisearch version without a dump. For more information, see: <https://github.com/orgs/meilisearch/discussions/804> |
| `--version` |  |  |  | Print version |
