# Amazon Market Product Search API

Multi-dimensional Amazon product search and filtering based on Nexscope data, covering 14 marketplaces, with support for historical monthly snapshot lookback. Trigger when the user mentions Nexscope product search, Amazon product filtering, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot review, product search, monthly sales/revenue, ABA keyword product discovery, price range filtering, new product discovery, multi-condition combined filtering, product search, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot. Even if the user does not explicitly mention "Nexscope", if their need involves Amazon product search, filtering, comparison, or product exploration by category/brand/seller dimensions, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-market-product-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-market-product-search-v2.json)

[Repository API reference](../../../../docs/data/amazon-market-product-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-st/amazon-market-product-search-v2
node demos/clients/node/run.mjs demos/amazon/data-st/amazon-market-product-search-v2
java demos/clients/java/Run.java demos/amazon/data-st/amazon-market-product-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/marketProductSearchV2`.
