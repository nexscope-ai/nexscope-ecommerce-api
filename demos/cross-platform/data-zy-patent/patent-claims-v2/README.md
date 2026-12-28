# Patent Claims API

Retrieves patent claims data from Nexscope (Nexscope). Trigger when the user mentions patent claims, claim text, independent claims, dependent claims, claim count, claims tree, claims analysis, claim scope, claim language, viewing the claims section of a specific patent, patent claims, independent claims, dependent claims, claims text, Nexscope. Also trigger when the user requests patent claims information by patent ID or publication number, even without explicitly mentioning Nexscope or Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-claims-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-claims-v2.json)

[Repository API reference](../../../../docs/data/patent-claims-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-claims-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-claims-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-claims-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/claimsV2`.
