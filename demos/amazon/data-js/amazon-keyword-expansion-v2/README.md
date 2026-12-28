# Amazon Keyword Expansion API

Nexscope keyword expansion tool that expands a seed keyword into a list of related keywords with search volume, trends, PPC bids, ranking difficulty, and other metrics, covering 10 Amazon marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword expansion, keyword mining, long-tail keyword mining, related keywords, keyword suggestions, keyword discovery, PPC bid research, keyword competition, keyword discovery, Nexscope keywords, keyword expansion, keyword discovery, keyword scout, related keywords, long-tail keywords, keyword suggestions, PPC bid research, keyword competition, seed keyword expansion, keyword mining. Even if the user does not explicitly mention "Nexscope", if their need involves finding more related keywords and their search volume, competition, and other metrics starting from a seed keyword, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-keyword-expansion-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-keyword-expansion-v2.json)

[Repository API reference](../../../../docs/data/amazon-keyword-expansion-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-js/amazon-keyword-expansion-v2
node demos/clients/node/run.mjs demos/amazon/data-js/amazon-keyword-expansion-v2
java demos/clients/java/Run.java demos/amazon/data-js/amazon-keyword-expansion-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/keywordExpansionV2`.
