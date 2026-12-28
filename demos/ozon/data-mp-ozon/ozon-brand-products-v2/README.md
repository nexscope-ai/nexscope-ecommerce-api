# Ozon Brand Products API

Nexscope Ozon Russia brand drill-down product list. Returns all products under an Ozon brand display name (Russian/Latin) with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for brand benchmarking, competitor analysis, brand product structure research, SKU-level bestseller analysis. Trigger when the user mentions Ozon brand drill-down, Ozon brand products, Ozon competitor brand analysis, brand structure, brand SKUs, brand bestsellers, Ozon brand sales, Nexscope brand, Ozon brand products, brand drill-down, brand competitor analysis, Russian marketplace brand SKUs, brand revenue share. Also trigger when the intent is to view all products and their sales/price/rating performance under an Ozon brand, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-brand-products-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-brand-products-v2.json)

[Repository API reference](../../../../docs/data/ozon-brand-products-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-brand-products-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-brand-products-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-brand-products-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/brandProductsV2`.
