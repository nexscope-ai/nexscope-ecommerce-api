# Amazon Traffic Keywords API

Query traffic keyword lists for an Amazon ASIN via Nexscope, including traffic source type, conversion type, organic rank, and ad rank with historical month and multi-dimensional sorting. Trigger when user mentions ASIN reverse traffic keywords, traffic keyword list, keyword traffic structure, organic/ad keyword analysis, keyword conversion type, Nexscope traffic keyword, Amazon traffic keywords, reverse ASIN keywords — even if "Nexscope" is not explicitly mentioned, as long as the need involves viewing keyword traffic sources and keyword lists for a specific ASIN.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-traffic-keywords-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-traffic-keywords-v2.json)

[Repository API reference](../../../../docs/data/amazon-traffic-keywords-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-ss/amazon-traffic-keywords-v2
node demos/clients/node/run.mjs demos/amazon/data-ss/amazon-traffic-keywords-v2
java demos/clients/java/Run.java demos/amazon/data-ss/amazon-traffic-keywords-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/trafficKeywordsV2`.
