# Amazon Search By Image API

Perform image-based visual product search on Amazon across 8 marketplaces. Use an image URL to find visually similar products, with optional Nexscope enrichment for sales data. Triggered when users mention Amazon image search, Amazon visual search, find similar products on Amazon, reverse image lookup Amazon, Amazon search by photo, or competitor image search. Even if the user does not explicitly mention "image search," this skill should be triggered whenever a user provides an image URL and wants to find visually matching or similar products on Amazon.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-search-by-image-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-search-by-image-v2.json)

[Repository API reference](../../../../docs/data/amazon-search-by-image-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-front-data/amazon-search-by-image-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-front-data/amazon-search-by-image-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-front-data/amazon-search-by-image-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/searchByImageV3`.
