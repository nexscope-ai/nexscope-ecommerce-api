# Ozon Category Products API

Nexscope Ozon Russia category drill-down product list by Russian category path. Returns all products in a category with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for category bestseller mining, blue-ocean insight discovery, category ranking analysis, brand landscape observation. Trigger when the user mentions Ozon category drill-down, Ozon category products, Ozon blue-ocean mining, Ozon category bestsellers, Ozon category ranking, Ozon subcategory structure, Ozon niche SKUs, Nexscope category, Ozon category drill-down, Russian marketplace niche, Ozon niche mining, Ozon subcategory bestseller. Also trigger when the intent is to view all products and their sales/price/ranking performance under an Ozon category path, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-category-products-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-category-products-v2.json)

[Repository API reference](../../../../docs/data/ozon-category-products-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-category-products-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-category-products-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-category-products-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/categoryProductsV2`.
