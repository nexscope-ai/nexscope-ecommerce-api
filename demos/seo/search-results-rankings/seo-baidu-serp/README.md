# BAIDU Organic SERP

Bounded baidu organic search results with observed ranking and source URLs.

[Official API documentation](https://www.nexscope.ai/api-docs/seo-baidu-serp?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/seo-baidu-serp.json)

[Repository API reference](../../../../docs/data/seo-baidu-serp.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/seo/search-results-rankings/seo-baidu-serp
node demos/clients/node/run.mjs demos/seo/search-results-rankings/seo-baidu-serp
java demos/clients/java/Run.java demos/seo/search-results-rankings/seo-baidu-serp
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/api/skill-api/v1/skills/seo-baidu-serp/run`.

Use the task ID returned as `data.callId` to read the same call without submitting it again. See the [free result readback example](../../../../docs/data/seo-baidu-serp.md#retrieve-the-task-result).
