# Pinterest Profile Details API

Read the profile of a public Pinterest account. The provider typically meters one valid profile. See the receipt for any included records.

[Official API documentation](https://www.nexscope.ai/api-docs/data-pinterest-profile?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-pinterest-profile.json)

[Repository API reference](../../../../docs/data/data-pinterest-profile.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/pinterest/data-public-social-research/data-pinterest-profile
node demos/clients/node/run.mjs demos/pinterest/data-public-social-research/data-pinterest-profile
java demos/clients/java/Run.java demos/pinterest/data-public-social-research/data-pinterest-profile
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/pinterest/profile`.
