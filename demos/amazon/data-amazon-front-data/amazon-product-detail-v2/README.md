# Amazon Product Detail API

Retrieve detailed Amazon product information by ASIN, including title, Item Highlights when extractable from raw HTML, images, bullet points, specifications, A+ content, pricing, ratings & reviews, variants, and more. Trigger when users mention Amazon product details, ASIN lookup, Item Highlights, product page data, listing analysis, bullet point extraction, product image retrieval, variant inspection, competitor listing research, price lookup, review breakdown, product specification query, or similar terms. Even if the user does not explicitly say "product details," trigger this skill whenever the request involves retrieving structured data from Amazon product pages via ASIN.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-detail-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-detail-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-detail-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-front-data/amazon-product-detail-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-front-data/amazon-product-detail-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-front-data/amazon-product-detail-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productDetailV3`.
