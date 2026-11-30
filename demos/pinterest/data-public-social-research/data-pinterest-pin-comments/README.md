# Pinterest Pin Comments API

Read comments and their continuation cursor for a public Pin. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge.

[Official API documentation](https://www.nexscope.ai/api-docs/data-pinterest-pin-comments?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-pinterest-pin-comments.json)

[Repository API reference](../../../../docs/data/data-pinterest-pin-comments.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/pinterest/data-public-social-research/data-pinterest-pin-comments
node demos/clients/node/run.mjs demos/pinterest/data-public-social-research/data-pinterest-pin-comments
java demos/clients/java/Run.java demos/pinterest/data-public-social-research/data-pinterest-pin-comments
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/pinterest/pinComments`.
