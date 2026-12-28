# Walmart Product Detail API

Query Walmart product details via Nexscope, including pricing history and sales trends. Trigger when users mention Walmart product detail, Walmart product data, Nexscope, Walmart price trends, Walmart sales trends, Walmart product detail, Walmart price history, Walmart sales trend, Nexscope product. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing detailed information, historical price changes, or sales trends for a single Walmart product.

[Official API documentation](https://www.nexscope.ai/api-docs/walmart-product-detail-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/walmart-product-detail-v2.json)

[Repository API reference](../../../../docs/data/walmart-product-detail-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/walmart/data-walmart-product-selection/walmart-product-detail-v2
node demos/clients/node/run.mjs demos/walmart/data-walmart-product-selection/walmart-product-detail-v2
java demos/clients/java/Run.java demos/walmart/data-walmart-product-selection/walmart-product-detail-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/walmart/productDetailV2`.
