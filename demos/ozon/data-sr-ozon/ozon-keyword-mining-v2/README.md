# Ozon Keyword Mining API

Nexscope Ozon keyword mining: mines Ozon (and Wildberries) related keywords around a seed keyword with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, price, relevancy, title density, cart-add conversion, etc. Each mined keyword carries a full market profile (monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products). Use for Ozon keyword expansion, long-tail keyword mining, and seed keyword opportunity analysis. Trigger when the user mentions Ozon keyword mining, Ozon keyword expansion, Ozon long-tail keyword mining, find related keywords around a term, Ozon blue-ocean keyword mining, Nexscope Ozon, Ozon keyword mining, Ozon keyword expansion, Ozon related keywords, mine Ozon keywords. Also trigger when the intent is to mine Ozon related keywords around a seed term and view market profiles, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-keyword-mining-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-keyword-mining-v2.json)

[Repository API reference](../../../../docs/data/ozon-keyword-mining-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-sr-ozon/ozon-keyword-mining-v2
node demos/clients/node/run.mjs demos/ozon/data-sr-ozon/ozon-keyword-mining-v2
java demos/clients/java/Run.java demos/ozon/data-sr-ozon/ozon-keyword-mining-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/keywordMiningV2`.
