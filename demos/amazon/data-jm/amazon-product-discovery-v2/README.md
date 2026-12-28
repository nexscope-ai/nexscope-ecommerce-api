# Amazon Product Discovery API

Amazon product discovery and potential bestseller mining via Nexscope data. Triggered when users mention product mining, potential bestsellers, high-conversion product selection, click growth analysis, market growth opportunities, keyword-based product selection, FBA profit screening, niche market product discovery, seller origin filtering, Nexscope data, FBA profitability screening, keyword-based product selection. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves keyword-driven Amazon product selection based on conversion rates, click volume, and profitability metrics.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-discovery-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-discovery-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-discovery-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-jm/amazon-product-discovery-v2
node demos/clients/node/run.mjs demos/amazon/data-jm/amazon-product-discovery-v2
java demos/clients/java/Run.java demos/amazon/data-jm/amazon-product-discovery-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productDiscoveryV2`.
