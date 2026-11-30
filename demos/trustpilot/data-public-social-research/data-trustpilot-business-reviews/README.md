# Trustpilot Business Reviews API

Read public business reviews with rating, language, date and topic filters. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge.

[Official API documentation](https://www.nexscope.ai/api-docs/data-trustpilot-business-reviews?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-trustpilot-business-reviews.json)

[Repository API reference](../../../../docs/data/data-trustpilot-business-reviews.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/trustpilot/data-public-social-research/data-trustpilot-business-reviews
node demos/clients/node/run.mjs demos/trustpilot/data-public-social-research/data-trustpilot-business-reviews
java demos/clients/java/Run.java demos/trustpilot/data-public-social-research/data-trustpilot-business-reviews
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/trustpilot/businessReviews`.
