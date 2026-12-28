# Nexscope Gun Parts Search API

Check product images against a database of policy-violating items using visual similarity matching. Triggered when users mention policy compliance check, product image compliance review, violation detection, prohibited product screening, image-based compliance audit, pre-listing risk screening, or product image risk check. Even if the user does not explicitly say "compliance," this skill should be triggered whenever the need involves comparing product images against a violation database.

[Official API documentation](https://www.nexscope.ai/api-docs/gun-parts-search?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/gun-parts-search.json)

[Repository API reference](../../../../docs/data/gun-parts-search.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-rg-ip-detection/gun-parts-search
node demos/clients/node/run.mjs demos/cross-platform/data-rg-ip-detection/gun-parts-search
java demos/clients/java/Run.java demos/cross-platform/data-rg-ip-detection/gun-parts-search
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tools/gunPartsSearch`.
