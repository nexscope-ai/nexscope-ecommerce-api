# Ozon Category Search API

Nexscope Ozon category product search: fetches the product list for a given Ozon category ID, returning category-level aggregates (total sales, total revenue, average price, average rating, seasonality) and per-product sales, price, rating, review count, brand, seller, and fulfillment method. Use for category selection analysis, category bestseller mining, category capacity and price band analysis, seasonality assessment. Trigger when the user mentions Ozon category products, Ozon category analysis, Ozon category selection, Ozon category bestsellers, Ozon category total sales, Ozon category average price, Ozon category search, Ozon category products, category best-sellers, category analysis. Also trigger when the intent is to view products and category-level summary data within an Ozon category, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-category-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-category-search-v2.json)

[Repository API reference](../../../../docs/data/ozon-category-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-sr-ozon/ozon-category-search-v2
node demos/clients/node/run.mjs demos/ozon/data-sr-ozon/ozon-category-search-v2
java demos/clients/java/Run.java demos/ozon/data-sr-ozon/ozon-category-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/categorySearchV2`.
