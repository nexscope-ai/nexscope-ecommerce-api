# Tiktok Product Discovery API

Search and filter TikTok global e-commerce products based on Nexscope data, supporting keyword search, multi-dimensional filtering (category, shop type, commission rate, sales, creator count, etc.) and sorting. Trigger when users mention TikTok product selection, TikTok product search, TikTok product data, TikTok creator sales, TikTok commission rate, TikTok bestseller tracking, TikTok GMV analysis, TikTok product search, TikTok product research, TikTok creator sales, TikTok commission rate, TikTok GMV analysis, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves searching product data or analyzing product performance on TikTok.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-product-discovery-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-product-discovery-v2.json)

[Repository API reference](../../../../docs/data/tiktok-product-discovery-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-fm-tiktok/tiktok-product-discovery-v2
node demos/clients/node/run.mjs demos/tiktok/data-fm-tiktok/tiktok-product-discovery-v2
java demos/clients/java/Run.java demos/tiktok/data-fm-tiktok/tiktok-product-discovery-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/productDiscoveryV2`.
