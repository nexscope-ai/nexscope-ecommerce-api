# Amazon Keyword Search History API

Nexscope keyword historical search volume query, returning Amazon keyword exact search volume trends in 7-day periods, covering 10 marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword search volume trends, historical search volume, search popularity changes, keyword seasonality, search volume fluctuations, Nexscope search volume, keyword search volume history, keyword trend, search volume over time, seasonal search volume, keyword popularity trend. Even if the user does not explicitly mention "Nexscope", if their need involves viewing the search volume trend of an Amazon keyword over time, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-keyword-search-history-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-keyword-search-history-v2.json)

[Repository API reference](../../../../docs/data/amazon-keyword-search-history-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-js/amazon-keyword-search-history-v2
node demos/clients/node/run.mjs demos/amazon/data-js/amazon-keyword-search-history-v2
java demos/clients/java/Run.java demos/amazon/data-js/amazon-keyword-search-history-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/keywordSearchHistoryV2`.
