# Reddit User Profile API

Look up public Reddit account details and activity metadata. The provider typically meters one valid profile. See the receipt for any included records.

[Official API documentation](https://www.nexscope.ai/api-docs/data-reddit-user-profile?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-reddit-user-profile.json)

[Repository API reference](../../../../docs/data/data-reddit-user-profile.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/reddit/data-public-social-research/data-reddit-user-profile
node demos/clients/node/run.mjs demos/reddit/data-public-social-research/data-reddit-user-profile
java demos/clients/java/Run.java demos/reddit/data-public-social-research/data-reddit-user-profile
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/reddit/userProfile`.
