# Amazon Competitor Lookup API

Use Nexscope data to find and analyze competitors on Amazon, covering 12 marketplaces, with product metrics including sales, BSR, pricing, ratings, and growth trends. Trigger when the user mentions competitor lookup, competitor analysis, ASIN reverse lookup, competitive product research, finding similar products, market competitor discovery, product benchmarking, competitor sales estimation, analyzing competitor listings, competitor analysis, ASIN reverse lookup, competitor sales, competitor research, Nexscope, market competitor discovery, competitor trends. Even if the user does not explicitly mention "Nexscope" or "competitor lookup", if their need involves discovering and analyzing Amazon competitors by ASIN, keyword, seller name, brand, or category, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-competitor-lookup-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-competitor-lookup-v2.json)

[Repository API reference](../../../../docs/data/amazon-competitor-lookup-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-ss/amazon-competitor-lookup-v2
node demos/clients/node/run.mjs demos/amazon/data-ss/amazon-competitor-lookup-v2
java demos/clients/java/Run.java demos/amazon/data-ss/amazon-competitor-lookup-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/competitorLookupV2`.
