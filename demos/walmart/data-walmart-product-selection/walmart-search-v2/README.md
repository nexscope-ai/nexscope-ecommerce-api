# Walmart Search API

Search and browse Walmart product listings by keyword, category, price range, and other conditions. Trigger when users mention Walmart product search, Walmart product listing, Walmart price comparison, Walmart competitor analysis, Walmart product research, Walmart market data, find products on Walmart, Walmart search, Walmart products, Walmart product selection, Walmart pricing, Walmart competitors, Walmart market. Even if the user does not explicitly mention "Walmart search", trigger this skill whenever their need involves searching for products on Walmart, checking product availability, comparing Walmart prices, or analyzing Walmart product listings.

[Official API documentation](https://www.nexscope.ai/api-docs/walmart-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/walmart-search-v2.json)

[Repository API reference](../../../../docs/data/walmart-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/walmart/data-walmart-product-selection/walmart-search-v2
node demos/clients/node/run.mjs demos/walmart/data-walmart-product-selection/walmart-search-v2
java demos/clients/java/Run.java demos/walmart/data-walmart-product-selection/walmart-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/walmart/searchV3`.
