# Etsy Category Search API

Search Etsy category data by name, ID, or parent IDs to find category identifiers for product/store filtering. Trigger when user mentions Etsy category, Etsy category ID, Etsy category tree, Etsy category lookup, syncEtsyCategory, or category search — even if the tool name is not mentioned, as long as the need is to find a category ID by keyword in a locally synced Etsy category library.

[Official API documentation](https://www.nexscope.ai/api-docs/etsy-category-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/etsy-category-search-v2.json)

[Repository API reference](../../../../docs/data/etsy-category-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/etsy/data-etsy-data/etsy-category-search-v2
node demos/clients/node/run.mjs demos/etsy/data-etsy-data/etsy-category-search-v2
java demos/clients/java/Run.java demos/etsy/data-etsy-data/etsy-category-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/etsy/categorySearchV2`.
