# Patent Detailed Bibliography API

Query patent bibliographic (catalog) information from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent bibliographic info queries, patent catalog information, patent applicant queries, patent inventor queries, patent classification codes, patent abstract retrieval, patent citation analysis, patent priority claims, patent application citations, patent examiner information, patent bibliographic data, inventor lookup, applicant lookup, patent classification, patent metadata, Nexscope, or patent citations. Even if the user does not explicitly mention "bibliographic info," this skill should be triggered whenever their need involves querying detailed metadata for a specific patent by patent ID or publication number.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-detailed-bibliography-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-detailed-bibliography-v2.json)

[Repository API reference](../../../../docs/data/patent-detailed-bibliography-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-detailed-bibliography-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-detailed-bibliography-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-detailed-bibliography-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/detailedBibliographyV2`.
