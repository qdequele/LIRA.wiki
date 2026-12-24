# LIRA wiki

LIRA is an experimental fork of [Meilisearch](https://github.com/meilisearch/meilisearch) v1.60.0 whose storage layer is [ZeroDB](https://github.com/qdequele/ZeroDB). It is not a product. [`CHANGES.md`](https://github.com/qdequele/LIRA/blob/main/CHANGES.md) lists what it changes from Meilisearch and why.

The wiki separates measurements, the documented API and proposals being explored in LIRA.

## Meilisearch V2 research

- [Revue V2](Meilisearch-V2) — storage, API changes under discussion, agents and the proposed edition split.
- [Journal](V2-Journal) — decisions, open questions and superseded proposals.
- [Sept études de pertinence](V2-Pertinence) — French reports with [reproduction files](V2-Reproduction) and [English summaries](Tests-Search-and-relevance#14-irregular-word-forms).

The review is a working document for this fork. See the [API reference](API-Reference) for the documented behavior of LIRA.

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

The API pages identify the revisions they describe. Each test records its own date and method.
