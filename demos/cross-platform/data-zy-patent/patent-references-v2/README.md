# Patent References API

Retrieve patent and non-patent references cited by one or more patents.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-references-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-references-v2.json)

[Repository API reference](../../../../docs/data/patent-references-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-references-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-references-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-references-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/referencesV2`.
