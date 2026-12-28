# 1688 Search By Image API

Perform image-based product search on the 1688 platform. Use an image URL to find visually similar supplier products, returning title, price, minimum order quantity, monthly sales, repurchase rate, trade score, and seller identity. Triggered when users mention 1688 image search, 1688 visual search, find supplier by image, reverse image search 1688, 1688 product sourcing by image, or Alibaba 1688 image search. Even if the user does not explicitly mention "image search," this skill should be triggered whenever a user provides an image URL and wants to find matching or similar products on the 1688 wholesale platform.

[Official API documentation](https://www.nexscope.ai/api-docs/1688-search-by-image-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/1688-search-by-image-v2.json)

[Repository API reference](../../../../docs/data/1688-search-by-image-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/1688/data-1688-sourcing/1688-search-by-image-v2
node demos/clients/node/run.mjs demos/1688/data-1688-sourcing/1688-search-by-image-v2
java demos/clients/java/Run.java demos/1688/data-1688-sourcing/1688-search-by-image-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/1688/searchByImageV2`.
