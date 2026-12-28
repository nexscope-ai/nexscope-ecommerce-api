# Shopee Product Search API

Nexscope Shopee product selection tool supporting product query and filtering across all Shopee marketplaces, covering Malaysia, Taiwan (China), Indonesia, Thailand, Philippines, Singapore, Vietnam, Brazil, Mexico, Chile, and Colombia. Triggered when users mention Shopee product selection, Shopee product search, Shopee bestsellers, Shopee market analysis, Shopee category selection, Shopee keyword selection, Shopee sales filtering, Shopee price filtering, Southeast Asia e-commerce product selection, Shopee product search, Shopee product selection, Shopee bestsellers, or Shopee market analysis. Even if the user does not explicitly mention "Nexscope" or "Shopee," this skill should be triggered whenever their need involves searching for products or filtering Shopee product data on the Shopee platform.

[Official API documentation](https://www.nexscope.ai/api-docs/shopee-product-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/shopee-product-search-v2.json)

[Repository API reference](../../../../docs/data/shopee-product-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/shopee/data-shopee-product-selection/shopee-product-search-v2
node demos/clients/node/run.mjs demos/shopee/data-shopee-product-selection/shopee-product-search-v2
java demos/clients/java/Run.java demos/shopee/data-shopee-product-selection/shopee-product-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/shopee/productSearchV2`.
