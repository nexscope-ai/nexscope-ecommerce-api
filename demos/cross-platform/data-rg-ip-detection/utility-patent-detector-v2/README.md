# Utility Patent Detector API

Detect and search for similar utility/invention patents based on product information. Trigger when users mention utility patent detection, patent infringement risk, patent similarity search, patent screening, invention patent search, patent risk assessment, TRO (Temporary Restraining Order) risk analysis, utility patent, invention patent detection, patent infringement risk, patent search, TRO risk, Nexscope. Even if the user does not explicitly say "utility patent", trigger this skill whenever their need involves checking whether a product may infringe existing utility/invention patents before selling in a target market.

[Official API documentation](https://www.nexscope.ai/api-docs/utility-patent-detector-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/utility-patent-detector-v2.json)

[Repository API reference](../../../../docs/data/utility-patent-detector-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-rg-ip-detection/utility-patent-detector-v2
node demos/clients/node/run.mjs demos/cross-platform/data-rg-ip-detection/utility-patent-detector-v2
java demos/clients/java/Run.java demos/cross-platform/data-rg-ip-detection/utility-patent-detector-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tools/utilityPatentDetectorV2`.
