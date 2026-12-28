# Tiktok Product Search API

Search and analyze TikTok product data including sales, influencer sales data, pricing, and commission rates across 16 TikTok Shop sites. Trigger when users mention TikTok product search, TikTok Shop product analysis, TikTok sales data, influencer sales, TikTok product selection, TikTok commission rate, TikTok product ranking, Nexscope data query, TikTok product search, TikTok sales, influencer sales, TikTok commission, TikTok product selection, short-video e-commerce, TikTok data. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching products on TikTok Shop or analyzing TikTok product performance metrics.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-product-search-v2-insights?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-product-search-v2-insights.json)

[Repository API reference](../../../../docs/data/tiktok-product-search-v2-insights.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-et-tiktok/tiktok-product-search-v2-insights
node demos/clients/node/run.mjs demos/tiktok/data-et-tiktok/tiktok-product-search-v2-insights
java demos/clients/java/Run.java demos/tiktok/data-et-tiktok/tiktok-product-search-v2-insights
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/productSearchV2Insights`.
