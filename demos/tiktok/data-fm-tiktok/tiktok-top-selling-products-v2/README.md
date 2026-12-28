# Tiktok Top Selling Products API

Query TikTok global e-commerce market top-selling product rankings via Nexscope data, supporting daily/weekly/monthly dimensions and category-level analysis. Trigger when users mention TikTok bestseller chart, TikTok hot product ranking, TikTok sales ranking, TikTok GMV ranking, TikTok category bestsellers, TikTok weekly product report, TikTok top-selling rankings, TikTok bestseller charts, TikTok GMV ranking, TikTok category hot sellers, TikTok weekly product report, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok platform bestseller rankings or sales rankings by time dimension.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-top-selling-products-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-top-selling-products-v2.json)

[Repository API reference](../../../../docs/data/tiktok-top-selling-products-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-fm-tiktok/tiktok-top-selling-products-v2
node demos/clients/node/run.mjs demos/tiktok/data-fm-tiktok/tiktok-top-selling-products-v2
java demos/clients/java/Run.java demos/tiktok/data-fm-tiktok/tiktok-top-selling-products-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/topSellingProductsV2`.
