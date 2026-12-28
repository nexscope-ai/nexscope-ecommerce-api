# Amazon Asin Traffic Summary API

Use Nexscope (Search Intelligence Framework) data to analyze ASIN traffic source composition and exposure distribution, covering current period/previous period/newly entered/exited period comparisons. Trigger when the user mentions ASIN traffic sources, traffic structure analysis, organic traffic vs paid traffic share, exposure score breakdown, period comparison, new/exited traffic keywords, competitor traffic analysis, SP ad keyword count, brand ad exposure, Amazon's Choice exposure, editorial recommendation exposure, Top Rated exposure, video ad exposure, organic search exposure ratio, PPC traffic sources, promotional deal traffic sources, recommendation slot structure breakdown, ASIN traffic analysis, traffic sources, organic traffic share, ad traffic share, exposure analysis, traffic structure, period-over-period comparison, keyword churn, Nexscope. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing an ASIN's traffic sources, exposure channel distribution, cross-period comparison, or competitor traffic structure comparison, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-asin-traffic-summary-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-asin-traffic-summary-v2.json)

[Repository API reference](../../../../docs/data/amazon-asin-traffic-summary-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-sf-search-intelligence/amazon-asin-traffic-summary-v2
node demos/clients/node/run.mjs demos/amazon/data-sf-search-intelligence/amazon-asin-traffic-summary-v2
java demos/clients/java/Run.java demos/amazon/data-sf-search-intelligence/amazon-asin-traffic-summary-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/asinTrafficSummaryV2`.
