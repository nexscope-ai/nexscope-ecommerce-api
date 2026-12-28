# Temu Product Source Query API

Filter Temu products by multiple dimensions (keyword/product ID/store ID, front/backend categories, price, rating, reviews, total/weekly/daily sales, listing date, fully-managed/semi-managed, semi-managed regions, tags, etc.). Triggered when users mention Temu products, Temu product selection, Pinduoduo cross-border, Temu bestsellers, Temu semi-managed, fully-managed products, Temu product query, or temu items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing sales/ratings/prices, or filtering products on Temu.

[Official API documentation](https://www.nexscope.ai/api-docs/temu-product-source-query-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/temu-product-source-query-v2.json)

[Repository API reference](../../../../docs/data/temu-product-source-query-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/temu/data-temu-data/temu-product-source-query-v2
node demos/clients/node/run.mjs demos/temu/data-temu-data/temu-product-source-query-v2
java demos/clients/java/Run.java demos/temu/data-temu-data/temu-product-source-query-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/temu/productSourceQueryV2`.
