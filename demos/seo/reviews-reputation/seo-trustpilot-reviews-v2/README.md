# Trustpilot Business Reviews API

Recent Trustpilot reviews for one business domain, with observed text, rating and time.

[Official API documentation](https://www.nexscope.ai/api-docs/seo-trustpilot-reviews-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/seo-trustpilot-reviews-v2.json)

[Repository API reference](../../../../docs/data/seo-trustpilot-reviews-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/seo/reviews-reputation/seo-trustpilot-reviews-v2
node demos/clients/node/run.mjs demos/seo/reviews-reputation/seo-trustpilot-reviews-v2
java demos/clients/java/Run.java demos/seo/reviews-reputation/seo-trustpilot-reviews-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/seo/trustpilotReviewsV2`.

Use the task ID returned as `data.callId` to read the same call without submitting it again. See the [free result readback example](../../../../docs/data/seo-trustpilot-reviews-v2.md#retrieve-the-task-result).
