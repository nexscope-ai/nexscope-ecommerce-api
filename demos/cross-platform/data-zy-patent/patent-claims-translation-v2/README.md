# Patent Claims Translation API

Retrieves translated patent claims from the Nexscope (Nexscope) patent database. Trigger when the user asks about patent claims, claims translation, viewing claims in specific languages (Chinese, English, or Japanese), querying patent claims by patent ID or publication number, analyzing claim text, claim translation, patent claim translation, Nexscope, patent translation. Also trigger when the user needs patent claim content in a specific language, even without explicitly mentioning translated claims.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-claims-translation-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-claims-translation-v2.json)

[Repository API reference](../../../../docs/data/patent-claims-translation-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-claims-translation-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-claims-translation-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-claims-translation-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/claimsTranslationV2`.
