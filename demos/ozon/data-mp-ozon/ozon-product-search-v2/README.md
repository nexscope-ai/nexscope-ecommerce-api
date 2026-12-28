# Ozon Product Search API

Nexscope Ozon Russia product search and reverse lookup. Searches Ozon products in the Nexscope database by Russian keyword or SKU, returning product ID, title, brand, and seller information. The entry point for Ozon product discovery and competitor analysis chains. Trigger when the user mentions Ozon product selection, Ozon product search, Russian e-commerce product selection, Ozon keyword search, Ozon SKU query, Nexscope Ozon, Ozon product search, Nexscope Ozon, Russian marketplace, Ozon SKU lookup, Ozon keyword search. Also trigger when the intent is to discover or reverse-lookup products on Ozon Russia by keyword or SKU, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-product-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-product-search-v2.json)

[Repository API reference](../../../../docs/data/ozon-product-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-product-search-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-product-search-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-product-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/productSearchV2`.
