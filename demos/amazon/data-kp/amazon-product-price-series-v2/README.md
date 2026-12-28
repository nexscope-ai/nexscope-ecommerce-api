# Amazon Product Price Series API

Query Amazon product historical time-series data, including price trends, BSR (Best Sellers Rank) trends, rating changes, seller counts, and monthly sales, supporting any ASIN across multiple Amazon marketplaces. Triggered when users mention price history, price tracking, BSR history, BSR trends, historical pricing, price fluctuations, Nexscope data, rank history, price drop alerts, lightning deal historical prices, Buy Box price trends, coupon prices, FBA/FBM price comparison, seller count changes, rating trends, sales history. Even if users do not explicitly mention "Nexscope" or "time-series data", this skill should be triggered whenever the task involves analyzing Amazon product-level historical data (such as price, rank, or sales trends over time).

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-product-price-series-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-product-price-series-v2.json)

[Repository API reference](../../../../docs/data/amazon-product-price-series-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-kp/amazon-product-price-series-v2
node demos/clients/node/run.mjs demos/amazon/data-kp/amazon-product-price-series-v2
java demos/clients/java/Run.java demos/amazon/data-kp/amazon-product-price-series-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/productPriceSeriesV2`.
