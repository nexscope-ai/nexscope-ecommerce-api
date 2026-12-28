# Ozon Product Detail API

Nexscope Ozon Russia SKU full detail query for one product ID per call, returning price, discount, Ozon Card price, rating, review count, stock, sales, revenue, revenue potential/lost revenue, listing date, images, and the complete product card.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-product-detail-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-product-detail-v2.json)

[Repository API reference](../../../../docs/data/ozon-product-detail-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-product-detail-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-product-detail-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-product-detail-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/productDetailV2`.
