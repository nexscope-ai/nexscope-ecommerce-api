# Amazon Broad Product Search API

Use Nexscope data to search and filter Amazon products, supporting multi-dimensional criteria including price, monthly sales, BSR ranking, gross margin, ratings, fulfillment method, badges, seller origin, and more across multiple Amazon marketplaces. Trigger when the user mentions Amazon product selection research, product filtering, sales filtering, product discovery, BSR analysis, niche product discovery, competitor analysis, market opportunity assessment, product-level market size estimation, gross margin screening, Nexscope product selection, Amazon product selection, sales filtering, BSR analysis, profit screening, market analysis, product selection tool. Even if the user does not explicitly mention "Nexscope", if their need involves filtering and analyzing Amazon product-level data for product selection, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-broad-product-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-broad-product-search-v2.json)

[Repository API reference](../../../../docs/data/amazon-broad-product-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-ss/amazon-broad-product-search-v2
node demos/clients/node/run.mjs demos/amazon/data-ss/amazon-broad-product-search-v2
java demos/clients/java/Run.java demos/amazon/data-ss/amazon-broad-product-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/broadProductSearchV2`.
