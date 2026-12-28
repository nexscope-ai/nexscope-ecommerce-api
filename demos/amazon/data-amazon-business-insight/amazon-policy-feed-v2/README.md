# Amazon Policy Feed API

Query Amazon is latest policy, regulation, and compliance feed. Supports paginated browsing by marketplace and time range (with AI-generated Chinese summaries), and fetching full article body by record ID. Trigger when users mention Amazon policies & regulations, seller compliance announcements, platform rule changes, policy alerts, FBA/fee policy updates, multi-marketplace policy tracking, policy original text, news details, or similar terms. Even if the user does not explicitly mention "policy feed," trigger this skill whenever the request involves Amazon is officially published policies, regulations, and news for sellers, including their full text.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-policy-feed-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-policy-feed-v2.json)

[Repository API reference](../../../../docs/data/amazon-policy-feed-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-business-insight/amazon-policy-feed-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-business-insight/amazon-policy-feed-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-business-insight/amazon-policy-feed-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/policyFeedV2`.
