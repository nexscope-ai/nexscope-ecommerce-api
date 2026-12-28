# Tiktok Batch Product Detail API

Batch query TikTok product detail data, including multi-period sales and GMV (1d/7d/15d/30d/60d/90d/cumulative), live sales and live GMV, promoting video and creator data, views, price, rating, review count, commission rate, and delisted/fully-managed status. Supports batch retrieval by product ID or TikTok Shop product URL. Trigger when users mention TikTok product detail, batch query TikTok products, TikTok product sales analysis, TikTok product GMV, TikTok live sales, TikTok influencer sales data, TikTok product price rating, batch get TikTok product info, Nexscope product detail, TikTok product detail, batch product lookup, TikTok sales analysis, TikTok GMV, TikTok live sales, TikTok influencer data. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves batch retrieval of detailed TikTok product sales and marketing data by product ID or product URL.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-batch-product-detail-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-batch-product-detail-v2.json)

[Repository API reference](../../../../docs/data/tiktok-batch-product-detail-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-et-tiktok/tiktok-batch-product-detail-v2
node demos/clients/node/run.mjs demos/tiktok/data-et-tiktok/tiktok-batch-product-detail-v2
java demos/clients/java/Run.java demos/tiktok/data-et-tiktok/tiktok-batch-product-detail-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/batchProductDetailV2`.
