# Amazon Niche Info API

Query and analyze Nexscope data for Amazon niche market insights, including market metrics, buyer reviews, competitive landscape, price trends, and growth trends. Trigger when the user mentions niche market analysis, market insights, niche market data, market competition analysis, brand concentration, new product launch success rate, out-of-stock rate, price trends, review insights, market demand score, niche market insights, market metrics, competition analysis, price trends, growth trends, Nexscope data, market intelligence, out-of-stock rate. Even if the user does not explicitly mention "Nexscope" or "niche market", if their need involves querying market-level intelligence for a specific Amazon niche market by market ID, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-niche-info-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-niche-info-v2.json)

[Repository API reference](../../../../docs/data/amazon-niche-info-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-jm/amazon-niche-info-v2
node demos/clients/node/run.mjs demos/amazon/data-jm/amazon-niche-info-v2
java demos/clients/java/Run.java demos/amazon/data-jm/amazon-niche-info-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/nicheInfoV2`.
