# Amazon Sales Estimates API

Nexscope ASIN sales estimates query, returning daily estimated sales and latest known price for a specified ASIN over a given time period, covering 10 marketplaces including US, UK, Germany, and Japan. Triggered when users mention ASIN sales estimates, ASIN daily sales, sales estimation, competitor sales monitoring, average daily sales, sales trends, product sales tracking, Nexscope sales data, sales estimates, daily sales, estimated units sold, ASIN sales tracking, competitor sales monitoring, product sales trend, daily unit sales. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves viewing daily estimated sales data for an Amazon ASIN over a time period.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-sales-estimates-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-sales-estimates-v2.json)

[Repository API reference](../../../../docs/data/amazon-sales-estimates-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-js/amazon-sales-estimates-v2
node demos/clients/node/run.mjs demos/amazon/data-js/amazon-sales-estimates-v2
java demos/clients/java/Run.java demos/amazon/data-js/amazon-sales-estimates-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/salesEstimatesV2`.
