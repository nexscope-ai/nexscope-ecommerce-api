# Patent Legal Status Data API

Query patent legal status information from the Nexscope (Nexscope) database. Triggered when users mention patent legal status, patent validity check, patent status query, patent event history, simple legal status, legal events such as transfer, license, pledge, opposition, litigation, re-examination, patent legal status, patent validity, patent events, transfer/license/pledge, Nexscope, or patent status lookup. Also triggered when users ask whether a patent is active, inactive, pending, expired, granted, withdrawn, or revoked, or want to look up legal status by patent ID or publication number.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-legal-status-data-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-legal-status-data-v2.json)

[Repository API reference](../../../../docs/data/patent-legal-status-data-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-legal-status-data-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-legal-status-data-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-legal-status-data-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/legalStatusDataV2`.
