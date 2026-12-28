# Shopify Store Query API

Filter Shopify standalone stores by multiple dimensions (store name/domain, country, years since creation, product count, ad count, monthly visits, monthly orders, social media followers, etc.). Triggered when users mention Shopify stores, Shopify store analysis, standalone stores, Shopify sellers, competitor standalone stores, Shopify monthly visits, standalone store ad library, shopify stores, or Shopify store query. Even if the user does not mention the tool name, this skill should be triggered whenever searching for stores, filtering store data, or analyzing store performance on Shopify standalone stores.

[Official API documentation](https://www.nexscope.ai/api-docs/shopify-store-query-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/shopify-store-query-v2.json)

[Repository API reference](../../../../docs/data/shopify-store-query-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/shopify/data-shopify-data/shopify-store-query-v2
node demos/clients/node/run.mjs demos/shopify/data-shopify-data/shopify-store-query-v2
java demos/clients/java/Run.java demos/shopify/data-shopify-data/shopify-store-query-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/shopify/storeQueryV2`.
