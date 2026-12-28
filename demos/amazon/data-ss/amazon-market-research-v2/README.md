# Amazon Market Research API

Use Nexscope market list capability to filter Amazon niche markets by category dimensions, supporting market size, competition, top concentration, seller structure, new product share, price/rating/margin ranges, and many other criteria for discovering viable markets and evaluating product selection directions. Trigger when the user mentions Amazon market research, niche category research, market opportunity screening, market concentration analysis, new product opportunities, market selection, Nexscope market research, category market research. Even if the user does not explicitly mention "Nexscope", if the need is to screen and evaluate Amazon markets by category dimensions, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-market-research-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-market-research-v2.json)

[Repository API reference](../../../../docs/data/amazon-market-research-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-ss/amazon-market-research-v2
node demos/clients/node/run.mjs demos/amazon/data-ss/amazon-market-research-v2
java demos/clients/java/Run.java demos/amazon/data-ss/amazon-market-research-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/marketResearchV2`.
