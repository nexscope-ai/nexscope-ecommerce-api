# Amazon Asin Keywords API

Use Nexscope data to reverse-lookup traffic keywords for any Amazon ASIN, including organic ranking, ad ranking, search volume, traffic share, organic/paid scores, ABA TOP3 click concentration, click conversion rate, year-over-year search volume changes, and weekly/monthly time windows. Trigger when the user mentions ASIN keyword analysis, ASIN reverse lookup, traffic keyword research, organic ranking query, ad ranking query, keyword position tracking, Nexscope keyword data, competitor keyword peeking, viewing which keywords drive traffic to a product, analyzing keyword performance for a specific ASIN, time windows by week/month/recent N days, ASIN reverse keyword lookup, traffic keywords, organic ranking, ad ranking, search volume, Nexscope keywords, competitor keyword reverse lookup, click concentration, click-to-purchase conversion, week-over-week search volume. Even if the user does not explicitly mention "Nexscope", if their need involves finding keywords associated with a specific Amazon product (ASIN), this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-asin-keywords-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-asin-keywords-v2.json)

[Repository API reference](../../../../docs/data/amazon-asin-keywords-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-sf-search-intelligence/amazon-asin-keywords-v2
node demos/clients/node/run.mjs demos/amazon/data-sf-search-intelligence/amazon-asin-keywords-v2
java demos/clients/java/Run.java demos/amazon/data-sf-search-intelligence/amazon-asin-keywords-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/asinKeywordsV2`.
