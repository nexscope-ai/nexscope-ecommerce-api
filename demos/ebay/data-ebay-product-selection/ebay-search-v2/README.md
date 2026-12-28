# Ebay Search API

Search and browse product listings across multiple eBay international sites. Trigger when user mentions eBay product search, eBay listing query, eBay price comparison, eBay market browsing, eBay sold items, eBay auction search, eBay product research, eBay products, eBay pricing, eBay competitors, eBay auctions, eBay market analysis — even if "eBay" is not explicitly mentioned, as long as the need involves searching products on eBay, comparing eBay prices, finding sold listings, or analyzing eBay market data.

[Official API documentation](https://www.nexscope.ai/api-docs/ebay-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ebay-search-v2.json)

[Repository API reference](../../../../docs/data/ebay-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ebay/data-ebay-product-selection/ebay-search-v2
node demos/clients/node/run.mjs demos/ebay/data-ebay-product-selection/ebay-search-v2
java demos/clients/java/Run.java demos/ebay/data-ebay-product-selection/ebay-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ebay/searchV3`.
