# Nexscope Detection Patent Design API

Detect design patent infringement risks by comparing a product image against a global design patent database across 25+ jurisdictions. Triggered when users mention design patent detection, patent infringement check, patent risk analysis, TRO case lookup, design patent search, product design patent screen, or visual patent similarity. Even if the user does not explicitly say "design patent," this skill should be triggered whenever the need involves checking whether a product image may infringe existing design patents.

[Official API documentation](https://www.nexscope.ai/api-docs/detection-patent-design?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/detection-patent-design.json)

[Repository API reference](../../../../docs/data/detection-patent-design.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-rg-ip-detection/detection-patent-design
node demos/clients/node/run.mjs demos/cross-platform/data-rg-ip-detection/detection-patent-design
java demos/clients/java/Run.java demos/cross-platform/data-rg-ip-detection/detection-patent-design
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tools/detectionPatentDesign`.
