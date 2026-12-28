# Patent Family Data API

Retrieve simple, INPADOC, and Nexscope patent family records.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-family-data-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-family-data-v2.json)

[Repository API reference](../../../../docs/data/patent-family-data-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-family-data-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-family-data-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-family-data-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/familyDataV2`.
