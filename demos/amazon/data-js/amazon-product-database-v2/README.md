# Amazon Product Database API

Nexscope Product Database multi-condition filtering. Filter Amazon products by category, price, sales volume, revenue, reviews, rating, weight, BSR rank, LQS, seller type, and more across 10 marketplaces. Trigger when users mention Amazon product selection, product database filtering, BSR rank filtering, category-based product discovery, high-rating low-competition products, FBA product search, Amazon product discovery, or similar terms. Even if the user does not explicitly mention "Nexscope" or "product database," trigger this skill whenever the request involves filtering Amazon products by multiple criteria or discovering potential products.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-database-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-database-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-database-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-js/amazon-product-database-v2
node demos/clients/node/run.mjs demos/amazon/data-js/amazon-product-database-v2
java demos/clients/java/Run.java demos/amazon/data-js/amazon-product-database-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productDatabaseV2`.
