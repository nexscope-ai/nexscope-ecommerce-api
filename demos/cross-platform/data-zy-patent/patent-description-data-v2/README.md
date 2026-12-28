# Patent Description Data API

Retrieve patent description (specification) data from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent specification, patent full text, patent technical description, patent embodiment details, Nexscope specification data, patent specification, patent full text, technical description, embodiment details, Nexscope, or patent detailed description. Even if the user does not explicitly say "Nexscope," this skill should be triggered whenever they need to view the complete specification/description content of one or more patents.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-description-data-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-description-data-v2.json)

[Repository API reference](../../../../docs/data/patent-description-data-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-description-data-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-description-data-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-description-data-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/descriptionDataV2`.
