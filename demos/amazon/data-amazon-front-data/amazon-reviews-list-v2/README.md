# Amazon Reviews List API

Fetch and analyze Amazon product reviews by ASIN, supporting 15 marketplaces (including US) with star rating filtering. Triggered when users mention Amazon reviews, US reviews, product reviews, buyer complaints, negative reviews, positive reviews, star ratings, review analysis, review sentiment, product improvement suggestions, Vine reviews, verified purchase reviews, competitor review research, Amazon reviews, US reviews, Amazon.com reviews, product feedback, negative review analysis, positive review analysis, star rating filter, review sentiment analysis, product improvement insights, Vine reviews, competitor reviews, customer feedback. Even if users do not explicitly say "reviews", this skill should be triggered whenever the task involves reading, filtering, or analyzing Amazon product customer reviews.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-reviews-list-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-reviews-list-v2.json)

[Repository API reference](../../../../docs/data/amazon-reviews-list-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-front-data/amazon-reviews-list-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-front-data/amazon-reviews-list-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-front-data/amazon-reviews-list-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/reviewsListV2`.
