# Amazon Product History API

Retrieve Amazon product details by ASIN, including price, title, Item Highlights when available, main image, listing date, material, weight, variant monthly sales, and up to 12 months of monthly sales history. Triggered when users query Amazon product details, ASIN lookup, product pricing, sales rank history, monthly sales trends, product dimensions, FBA fees, product specifications, batch ASIN query, Nexscope product details, ASIN detail lookup, monthly sales data, pricing info, product specifications, FBA fees, batch ASIN query. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves obtaining structured product data for one or more Amazon ASINs.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-history-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-history-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-history-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-kp/amazon-product-history-v2
node demos/clients/node/run.mjs demos/amazon/data-kp/amazon-product-history-v2
java demos/clients/java/Run.java demos/amazon/data-kp/amazon-product-history-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productHistoryV2`.
