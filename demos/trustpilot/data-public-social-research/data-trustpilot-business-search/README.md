# Trustpilot Business Search API

Find reviewed businesses by keyword. The provider meters the valid records returned for this request. Each continuation is a separate query.

[Official API documentation](https://www.nexscope.ai/api-docs/data-trustpilot-business-search?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/data-trustpilot-business-search.json)

[Repository API reference](../../../../docs/data/data-trustpilot-business-search.md)

Review the sample payload and use valid inputs for your request.

Run from the repository root to preview the request:

```bash
python demos/clients/python/run.py demos/trustpilot/data-public-social-research/data-trustpilot-business-search
node demos/clients/node/run.mjs demos/trustpilot/data-public-social-research/data-trustpilot-business-search
java demos/clients/java/Run.java demos/trustpilot/data-public-social-research/data-trustpilot-business-search
```

Use `--execute` to send the request. Requests may consume account credits.

Transport **REST**. Endpoint `https://api.nexscope.ai/trustpilot/businessSearch`.
