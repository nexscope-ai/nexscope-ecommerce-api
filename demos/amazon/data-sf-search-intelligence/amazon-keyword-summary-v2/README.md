# Amazon Keyword Summary API

Break down all competitor ASIN traffic sources under a given keyword -- organic search, SP ads, SB brand ads, SBV video ads, SP recommendations, AC/ER/TR recommendation slots, with support for ASIN filtering, custom date ranges, and new traffic keyword filters. Trigger when the user mentions keyword traffic sources, which competitors are grabbing traffic under this keyword, organic traffic vs paid traffic share, SP ad exposure, brand ad share, SP recommendation slots, recommendation ad/non-ad split, search display analysis, Amazon's Choice or editorial recommendation exposure, keyword competitive landscape, ASIN traffic composition, keyword traffic, traffic structure analysis, search share, ad share, traffic source distribution, Nexscope, traffic analysis, SP recommendation, recommend position breakdown. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing competitor ASIN traffic source distribution under a keyword, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-keyword-summary-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-keyword-summary-v2.json)

[Repository API reference](../../../../docs/data/amazon-keyword-summary-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-sf-search-intelligence/amazon-keyword-summary-v2
node demos/clients/node/run.mjs demos/amazon/data-sf-search-intelligence/amazon-keyword-summary-v2
java demos/clients/java/Run.java demos/amazon/data-sf-search-intelligence/amazon-keyword-summary-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/keywordSummaryV2`.
