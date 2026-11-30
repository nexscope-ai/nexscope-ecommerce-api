# Reddit User Activity API

Read public submissions or comments from a Reddit account. The provider meters the valid records returned for this request. Each continuation is a separate query.

[Official API documentation](https://www.nexscope.ai/api-docs/data-reddit-user-activity?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-reddit-user-activity.json)

[Repository API reference](../../../../docs/data/data-reddit-user-activity.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/reddit/data-public-social-research/data-reddit-user-activity
node demos/clients/node/run.mjs demos/reddit/data-public-social-research/data-reddit-user-activity
java demos/clients/java/Run.java demos/reddit/data-public-social-research/data-reddit-user-activity
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/reddit/userActivity`.
