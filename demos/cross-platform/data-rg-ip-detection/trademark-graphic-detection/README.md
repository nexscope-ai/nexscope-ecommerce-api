# Nexscope Trademark Graphic Detection API

Detect graphic trademarks in product images by comparing against registered trademark databases across 15 major trademark offices using YOLO-based object detection and visual similarity. Triggered when users mention graphic trademark detection, logo infringement check, trademark similarity analysis, image trademark risk assessment, product image trademark screening, or logo detection. Even if the user does not explicitly say "trademark detection," this skill should be triggered whenever the need involves comparing a product image against registered graphic trademarks or assessing trademark infringement risk.

[Official API documentation](https://www.nexscope.ai/api-docs/trademark-graphic-detection?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/trademark-graphic-detection.json)

[Repository API reference](../../../../docs/data/trademark-graphic-detection.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-rg-ip-detection/trademark-graphic-detection
node demos/clients/node/run.mjs demos/cross-platform/data-rg-ip-detection/trademark-graphic-detection
java demos/clients/java/Run.java demos/cross-platform/data-rg-ip-detection/trademark-graphic-detection
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tools/trademarkGraphicDetection`.
