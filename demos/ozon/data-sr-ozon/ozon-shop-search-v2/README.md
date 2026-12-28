# Ozon Shop Search API

Nexscope Ozon shop product search: fetches the product list of an Ozon shop (seller) by shop ID, returning each product's 30-day sales, price, rating, weight, fulfillment method (FBO/FBS), seller type (local/cross-border), return/cancellation rate, and the shop's total 30-day sales. Use for competitor shop product analysis, shop bestseller mining, seller product structure analysis. Trigger when the user mentions Ozon shop products, Ozon seller product list, competitor shop analysis, Ozon shop bestsellers, Ozon seller analysis, Nexscope Ozon shop search, Ozon shop search, Ozon seller products, competitor shop analysis, Ozon store products. Also trigger when the intent is to view an Ozon shop/seller's products and sales data, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-shop-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-shop-search-v2.json)

[Repository API reference](../../../../docs/data/ozon-shop-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-sr-ozon/ozon-shop-search-v2
node demos/clients/node/run.mjs demos/ozon/data-sr-ozon/ozon-shop-search-v2
java demos/clients/java/Run.java demos/ozon/data-sr-ozon/ozon-shop-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/shopSearchV2`.
