# Amazon Search API

Simulates a real user searching on Amazon's storefront to get real-time keyword ranking and search results page data. Use when the user mentions Amazon product search, search result scraping, keyword ranking on search pages, ASIN ranking position check, competitor discovery, search page price comparison, sponsored product analysis, new product monitoring, or storefront search simulation. Even if the user does not explicitly mention "search simulation", trigger this skill whenever their need involves real-time Amazon search results, product ranking data, or storefront SERP analysis.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-search-v2.json)

[Repository API reference](../../../../docs/data/amazon-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-front-data/amazon-search-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-front-data/amazon-search-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-front-data/amazon-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/searchV3`.
