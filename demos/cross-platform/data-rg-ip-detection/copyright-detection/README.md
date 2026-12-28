# Nexscope Copyright Detection API

Detect image copyright infringement risks by comparing against a database of registered copyrighted works with similarity scoring, TRO litigation history, and radar-based infringement assessment. Triggered when users mention copyright detection, image infringement check, copyright risk analysis, TRO risk, copyright similarity search, rights owner lookup, or copyright compliance verification. Even if the user does not explicitly say "copyright," this skill should be triggered whenever the need involves checking whether an image may infringe registered copyright works.

[Official API documentation](https://www.nexscope.ai/api-docs/copyright-detection?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/copyright-detection.json)

[Repository API reference](../../../../docs/data/copyright-detection.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-rg-ip-detection/copyright-detection
node demos/clients/node/run.mjs demos/cross-platform/data-rg-ip-detection/copyright-detection
java demos/clients/java/Run.java demos/cross-platform/data-rg-ip-detection/copyright-detection
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tools/copyrightDetection`.
