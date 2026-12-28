# Amazon Keyword Overview API

Nexscope overview analysis of Amazon keyword market competition. Trigger when the user mentions keyword competition, supply-demand ratio, competitor count, keyword search volume estimation, market competitiveness assessment, keyword popularity ranking, ad competition analysis, number of products under a keyword, keyword competition, supply-demand ratio, competitor count, search popularity, market competition analysis, Nexscope, keyword overview. Even if the user does not explicitly say "Nexscope", if their need involves assessing keyword-level competition intensity, supply-demand balance, or search result product count on Amazon, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-keyword-overview-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-keyword-overview-v2.json)

[Repository API reference](../../../../docs/data/amazon-keyword-overview-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-sf-search-intelligence/amazon-keyword-overview-v2
node demos/clients/node/run.mjs demos/amazon/data-sf-search-intelligence/amazon-keyword-overview-v2
java demos/clients/java/Run.java demos/amazon/data-sf-search-intelligence/amazon-keyword-overview-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/keywordOverviewV2`.
