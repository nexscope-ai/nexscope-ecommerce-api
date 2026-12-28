# TikTok Product Analytics API

Retrieve detailed performance data for a TikTok product.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-analytics-api-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_analytics_api_v2`

`POST https://api.nexscope.ai/tiktok/productAnalyticsApiV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-analytics-api-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productId` | string | Yes | TikTok product ID. |  |
| `region` | string | No | TikTok Shop market region. |  |
| `currency` | string | No | Currency code. |  |
| `language` | string | No | Response language. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-analytics-api-v2.json request.json
python3 examples/python/run.py tiktok-product-analytics-api-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-product-analytics-api-v2 request.json --dry-run
```

### Published request example

```json
{
  "productId": "1732505564636812173",
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-analytics-api-v2.response.json) · [Response example](../../examples/responses/tiktok-product-analytics-api-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "product_id": "1732505564636812173",
        "product_name": "Example product",
        "unit_price": 12.99,
        "sales_volumn": 100,
        "revenue": 1000,
        "video_revenue": 600,
        "live_revenue": 300,
        "showcase_revenue": 100,
        "revenue_growth_rate": 12.5,
        "commission_rate": 20,
        "launch_date": "2026-01-01",
        "product_region": "US",
        "product_shop_id": "shop-id",
        "min_price": 9.99,
        "max_price": 19.99,
        "product_review_count": 200,
        "video_number": 25,
        "live_number": 5,
        "creator_number": 10
      }
    ]
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
