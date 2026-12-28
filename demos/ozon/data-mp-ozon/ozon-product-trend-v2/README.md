# Ozon Product Trend API

Nexscope Ozon Russia single SKU daily time-series performance. Returns daily sales units, price, stock, rating, and optionally search position/visibility data for one Ozon product by date granularity. Use for validating growth trends, seasonality, and anomaly detection. Trigger when the user mentions Ozon trend, Ozon sales trend, Ozon price trend, Ozon daily data, Ozon stock trend, Ozon search ranking, Ozon product history, Nexscope trend, Ozon daily performance, Ozon time series, Ozon search visibility, Russian marketplace product history. Also trigger when the intent is to view the daily/period trend of an Ozon product, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/ozon-product-trend-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/ozon-product-trend-v2.json)

[Repository API reference](../../../../docs/data/ozon-product-trend-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/ozon/data-mp-ozon/ozon-product-trend-v2
node demos/clients/node/run.mjs demos/ozon/data-mp-ozon/ozon-product-trend-v2
java demos/clients/java/Run.java demos/ozon/data-mp-ozon/ozon-product-trend-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/ozon/productTrendV2`.
