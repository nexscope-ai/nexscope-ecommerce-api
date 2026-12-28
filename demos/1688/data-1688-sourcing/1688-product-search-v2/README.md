# 1688 Product Search API

Search and analyze products on the Chinese 1688 wholesale platform (Alibaba domestic B2B market) for sourcing, supplier discovery, and product selection. Trigger when the user mentions 1688 product search, finding suppliers on 1688, wholesale product queries, factory sourcing, dropshipping supplier search, 1688 keyword product selection, wholesale price comparison, filtering by sales volume, any product research on the 1688 platform, 1688 search, 1688 product selection, find suppliers, factory lookup, wholesale pricing, supplier search, domestic sourcing, 1688 products. Even if the user does not explicitly say "1688", if their need involves searching for wholesale products, finding domestic suppliers, or sourcing from the domestic Chinese market, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/1688-product-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/1688-product-search-v2.json)

[Repository API reference](../../../../docs/data/1688-product-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/1688/data-1688-sourcing/1688-product-search-v2
node demos/clients/node/run.mjs demos/1688/data-1688-sourcing/1688-product-search-v2
java demos/clients/java/Run.java demos/1688/data-1688-sourcing/1688-product-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/1688/productSearchV2`.
