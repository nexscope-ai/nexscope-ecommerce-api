# Amazon Market Statistics API

Use Nexscope market statistics capability to output a market statistics dashboard by category node, including top listing average rating, average price, BSR, sales, seller count, and new product related metrics, suitable for quickly assessing the market quality and competitive landscape of a category. Trigger when the user mentions category market statistics, market selection dashboard, market fundamentals assessment, node market quality, top product statistics, Nexscope market statistics, category statistics. Even if the user does not explicitly mention "Nexscope", if the need is to view aggregated statistical results by category node, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-market-statistics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-market-statistics-v2.json)

[Repository API reference](../../../../docs/data/amazon-market-statistics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-ss/amazon-market-statistics-v2
node demos/clients/node/run.mjs demos/amazon/data-ss/amazon-market-statistics-v2
java demos/clients/java/Run.java demos/amazon/data-ss/amazon-market-statistics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/marketStatisticsV2`.
