# Amazon Related Asins API

Find Amazon same-niche competitors by ASIN, with multi-dimensional filtering by click conversion rate, composite conversion rate, click volume, sales volume, reviews, ratings, price, and gross margin to identify potential competitors. Triggered when users mention same-niche competitors, ASIN competitor mining, niche competitor analysis, similar product benchmarking, ASIN benchmarking, niche market competitor list, high-conversion competitor screening, Nexscope product mining, niche competitor by ASIN, ASIN competitor analysis, same niche products, similar products discovery, conversion rate comparison, potential competitor screening, Nexscope ASIN mining. Even if users do not explicitly mention "niche" or "same niche", this skill should be triggered whenever the task involves discovering competitor lists or screening potential competitors based on a specific ASIN within the same market segment.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-related-asins-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-related-asins-v2.json)

[Repository API reference](../../../../docs/data/amazon-related-asins-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-jm/amazon-related-asins-v2
node demos/clients/node/run.mjs demos/amazon/data-jm/amazon-related-asins-v2
java demos/clients/java/Run.java demos/amazon/data-jm/amazon-related-asins-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/relatedAsinsV2`.
