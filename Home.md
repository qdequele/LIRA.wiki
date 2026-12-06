# LIRA wiki

LIRA is an experimental fork of [Meilisearch](https://github.com/meilisearch/meilisearch) v1.60.0 whose storage layer is [ZeroDB](https://github.com/qdequele/ZeroDB). It is not a product. [`CHANGES.md`](https://github.com/qdequele/LIRA/blob/main/CHANGES.md) lists what it changes from Meilisearch and why.

This wiki holds two things: the tests that were run, with their results, and the state of the API.

## Tests and results

- [Tests and results](Tests-and-results): every test on one page, with what is not measured yet.
- [Storage on ZeroDB](Tests-Storage)
- [Search and relevance](Tests-Search-and-relevance)
- [Indexing](Tests-Indexing)
- [Vector search](Tests-Vector-search)
- [CI and dependencies](Tests-CI-and-dependencies)
- [ZeroDB engine](Tests-ZeroDB-engine)

## API

- [State of the API](API-Reference): what LIRA has that Meilisearch does not.
- [All routes](API-Routes)
- [Search routes](API-Search)
- [Index and document routes](API-Indexes-and-documents)
- [Index settings](API-Settings)
- [Task and administration routes](API-Tasks-and-administration)
- [Experimental features](API-Experimental-features)
- [Launch options](API-Launch-options)
- [Error codes](API-Error-codes)

State of 2026-12-06, LIRA `main` at `fb7a9e806`.
