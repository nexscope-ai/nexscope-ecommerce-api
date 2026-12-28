# Ozon Product Trend API

Nexscope Ozon Russia single SKU daily time-series performance. Returns daily sales units, price, stock, rating, and optionally search position/visibility data for one Ozon product by date granularity. Use for validating growth trends, seasonality, and anomaly detection. Trigger when the user mentions Ozon trend, Ozon sales trend, Ozon price trend, Ozon daily data, Ozon stock trend, Ozon search ranking, Ozon product history, Nexscope trend, Ozon daily performance, Ozon time series, Ozon search visibility, Russian marketplace product history. Also trigger when the intent is to view the daily/period trend of an Ozon product, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-product-trend-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_product_trend_v2`

`POST https://api.nexscope.ai/ozon/productTrendV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-product-trend-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productId` | integer | Yes | Ozon product SKU |  |
| `startDate` | string | No | Statistics start date, YYYY-MM-DD; data delayed by T-1, latest is yesterday |  |
| `endDate` | string | No | Statistics end date, YYYY-MM-DD; data delayed by T-1, latest is yesterday |  |
| `includeFbs` | boolean | No | Whether to include FBS data |  |
| `includeSearchStats` | boolean | No | Whether to include search position / visibility; not supported for some niches |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-product-trend-v2.json request.json
python3 examples/python/run.py ozon-product-trend-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-product-trend-v2 request.json --dry-run
```

### Published request example

```json
{
  "startDate": "2026-01-01",
  "includeFbs": false,
  "includeSearchStats": false,
  "endDate": "2026-01-31",
  "productId": 1664362124
}
```

## Response

[Complete response definition](../../schemas/ozon-product-trend-v2.response.json) · [Response example](../../examples/responses/ozon-product-trend-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "date": "2026-01-01",
        "hasData": false,
        "price": 1,
        "oldPrice": 1,
        "ozonCardPrice": 1,
        "discount": 1,
        "sales": 1,
        "balance": 1,
        "rating": 1,
        "comments": 1,
        "isBestseller": false,
        "isNew": false
      }
    ],
    "columns": [],
    "costTime": 1,
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
