# Shopify Product Query API

Filter Shopify standalone store products by multiple dimensions (keyword/URL, price, weekly sales, listing date, Facebook ads, competitiveness, supplier availability, shipping country, etc.). Triggered when users mention Shopify products, Shopify product selection, standalone store product selection, Shopify bestsellers, Shopify dropshipping, standalone store sourcing, Facebook ad products, Shopify product query, or shopify items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing weekly sales/revenue/competitiveness, or filtering products on Shopify standalone stores.

[Official API documentation](https://www.nexscope.ai/api-docs/shopify-product-query-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/shopify-product-query-v2.json)

[Repository API reference](../../../../docs/data/shopify-product-query-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/shopify/data-shopify-data/shopify-product-query-v2
node demos/clients/node/run.mjs demos/shopify/data-shopify-data/shopify-product-query-v2
java demos/clients/java/Run.java demos/shopify/data-shopify-data/shopify-product-query-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/shopify/productQueryV2`.
