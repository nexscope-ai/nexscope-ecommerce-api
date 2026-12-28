# Amazon Product Database Search API

Advanced Amazon product search and filtering powered by Nexscope data, supporting multi-dimensional criteria including category, price, monthly sales, keywords, BSR rank, review count, rating, package dimensions, weight, fulfillment type, and more. Trigger when users mention Nexscope product selection, Amazon product search, advanced product selection, BSR filtering, sales rank filtering, keyword-based product discovery, category search, competitor screening, niche product discovery, historical rank filtering, or similar terms. Even if the user does not explicitly mention "Nexscope," trigger this skill whenever the request involves multi-criteria Amazon product search, sales-metric-based filtering, or advanced product selection beyond simple keyword search.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-database-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-database-search-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-database-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-kp/amazon-product-database-search-v2
node demos/clients/node/run.mjs demos/amazon/data-kp/amazon-product-database-search-v2
java demos/clients/java/Run.java demos/amazon/data-kp/amazon-product-database-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productDatabaseSearchV2`.
