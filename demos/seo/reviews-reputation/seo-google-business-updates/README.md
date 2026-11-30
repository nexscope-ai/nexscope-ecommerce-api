# Google Business Updates

Bounded Google business updates observations.

[Official API documentation](https://www.nexscope.ai/api-docs/seo-google-business-updates?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/seo-google-business-updates.json)

[Repository API reference](../../../../docs/data/seo-google-business-updates.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/seo/reviews-reputation/seo-google-business-updates
node demos/clients/node/run.mjs demos/seo/reviews-reputation/seo-google-business-updates
java demos/clients/java/Run.java demos/seo/reviews-reputation/seo-google-business-updates
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-updates/run`.

Use the task ID returned as `data.callId` to read the same call without submitting it again. See the [free result readback example](../../../../docs/data/seo-google-business-updates.md#retrieve-the-task-result).
