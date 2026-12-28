# Amazon Opportunity Search By Metrics API

Amazon reverse product selection: filter Amazon niches and keywords by 30+ business dimensions (market size & growth, price tiers & share, competition density & top concentration, demographics such as age/gender/income, review highlights & pain points) from a metrics pool aggregated from historical business insight reports. Trigger when users mention reverse product selection, metrics filtering, niche reverse lookup, blue ocean niche discovery, low-competition niche, newcomer-friendly niche, brand-fragmented market, pain-point entry, feature reverse lookup, pricing tier opportunity, demographic-based selection, or similar terms. Even if the user does not explicitly say "reverse product selection," trigger this skill whenever the request involves filtering Amazon niches that match specific business criteria.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-opportunity-search-by-metrics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-opportunity-search-by-metrics-v2.json)

[Repository API reference](../../../../docs/data/amazon-opportunity-search-by-metrics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-business-insight/amazon-opportunity-search-by-metrics-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-business-insight/amazon-opportunity-search-by-metrics-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-business-insight/amazon-opportunity-search-by-metrics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/opportunitySearchByMetricsV2`.
