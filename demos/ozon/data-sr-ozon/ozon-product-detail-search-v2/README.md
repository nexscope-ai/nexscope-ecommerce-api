# Ozon Product Detail Search API

Nexscope Ozon product detail query: fetches the complete detail of a single Ozon product by SKU, returning title, price (RUB), rating, review count, QA count, total and daily average sales within the stats window, revenue, stock, category ranking, daily sales trend, brand, seller, fulfillment method (FBO/FBS/OZON), weight, and listing time/days/months. Use for single product deep analysis, competitor product teardown, Ozon product selection assessment, listing diagnosis, sales trend and category ranking tracking. Trigger when the user mentions Ozon product detail, Ozon single product analysis, Ozon SKU query, competitor product data, Ozon sales trend, Ozon category ranking, Ozon stock, Ozon listing time, Nexscope Ozon product search, Ozon product detail, Ozon SKU lookup, single product analysis, competitor product teardown, Ozon sales trend, category rank. Also trigger when the intent is to view detailed data of an Ozon product, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-product-detail-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-product-detail-search-v2.json)

[Repository API reference](../../../../docs/data/ozon-product-detail-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-sr-ozon/ozon-product-detail-search-v2
node demos/clients/node/run.mjs demos/ozon/data-sr-ozon/ozon-product-detail-search-v2
java demos/clients/java/Run.java demos/ozon/data-sr-ozon/ozon-product-detail-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/productDetailSearchV2`.
