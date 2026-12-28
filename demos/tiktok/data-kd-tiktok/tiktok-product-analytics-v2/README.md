# Tiktok Product Analytics API

Query TikTok e-commerce product leaderboards via Nexscope and query detailed data for specific products. Supports viewing high-ranking/hot-selling products by region, currency, language, and date range, and using productId to retrieve price range, sales, revenue, commission rate, listing/delisting time, and owning shop. Trigger when users mention TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, TikTok product profile, product price, product sales, TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, Nexscope product detail, product analytics. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok product leaderboards or detailed data for a specific TikTok product.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-product-analytics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-product-analytics-v2.json)

[Repository API reference](../../../../docs/data/tiktok-product-analytics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-kd-tiktok/tiktok-product-analytics-v2
node demos/clients/node/run.mjs demos/tiktok/data-kd-tiktok/tiktok-product-analytics-v2
java demos/clients/java/Run.java demos/tiktok/data-kd-tiktok/tiktok-product-analytics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/productAnalyticsV2`.
