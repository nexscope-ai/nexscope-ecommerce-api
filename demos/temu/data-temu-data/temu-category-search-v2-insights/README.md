# Temu Category Search API

Search synced Temu category data in the local database by keyword to find category Chinese names, English names, and category IDs for use in product/store filtering. Triggered when users mention Temu categories, Temu category ID, Temu category tree, Temu backend categories, temu categories, syncTemuCategory (Temu category sync) followed by category queries, or Temu category search. Even if the user does not mention the tool name, this skill should be triggered whenever searching for category IDs by keyword in the locally synced Temu category database.

[Official API documentation](https://www.nexscope.ai/api-docs/temu-category-search-v2-insights?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/temu-category-search-v2-insights.json)

[Repository API reference](../../../../docs/data/temu-category-search-v2-insights.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/temu/data-temu-data/temu-category-search-v2-insights
node demos/clients/node/run.mjs demos/temu/data-temu-data/temu-category-search-v2-insights
java demos/clients/java/Run.java demos/temu/data-temu-data/temu-category-search-v2-insights
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/temu/categorySearchV2Insights`.
