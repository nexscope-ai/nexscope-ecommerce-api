# Ozon Seller Products API

Nexscope Ozon Russia seller drill-down product list by seller ID. Returns all SKUs under a seller with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for store structure analysis, seller bestseller analysis, competitor store benchmarking. Trigger when the user mentions Ozon seller products, Ozon store analysis, Ozon seller drill-down, Ozon seller SKUs, Ozon store bestsellers, Ozon competitor store, Nexscope seller, Ozon seller drill-down, Ozon shop audit, Russian marketplace seller SKUs, Ozon store structure. Also trigger when the intent is to view all products and their sales performance under an Ozon seller ID, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-seller-products-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-seller-products-v2.json)

[Repository API reference](../../../../docs/data/ozon-seller-products-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-seller-products-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-seller-products-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-seller-products-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/sellerProductsV2`.
