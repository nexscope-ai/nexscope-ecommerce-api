# Ozon Keyword Back Search API

Nexscope Ozon keyword reverse lookup: reverse-looks up Ozon (and Wildberries) search keywords by a list of product SKUs (up to 20), returning which search terms those products appear under (organic/ad search terms), with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, natural rank, ad rank, exposure, conversion, cart-add conversion, etc. Each keyword carries monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products, and organic/ad channel, rank, exposure, and conversion (dimension) market profiles. Use for Ozon keyword reverse lookup, listing keyword optimization, competitor traffic word mining, and ad keyword analysis. Trigger when the user mentions Ozon keyword reverse lookup, Ozon reverse keyword search, Ozon SKU keyword reverse, Ozon product traffic keywords, Ozon competitor ranking keywords, Ozon organic/ad keyword reverse lookup, Nexscope Ozon, Ozon keyword back search, Ozon reverse keyword lookup, Ozon SKU keyword reverse. Also trigger when the intent is to reverse-lookup Ozon search keywords by product SKU and view market profiles, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-keyword-back-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-keyword-back-search-v2.json)

[Repository API reference](../../../../docs/data/ozon-keyword-back-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-sr-ozon/ozon-keyword-back-search-v2
node demos/clients/node/run.mjs demos/ozon/data-sr-ozon/ozon-keyword-back-search-v2
java demos/clients/java/Run.java demos/ozon/data-sr-ozon/ozon-keyword-back-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/keywordBackSearchV2`.
