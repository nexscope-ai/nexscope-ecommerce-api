# Tiktok Product Analytics API

Query TikTok e-commerce product leaderboards via Nexscope and query detailed data for specific products. Supports viewing high-ranking/hot-selling products by region, currency, language, and date range, and using productId to retrieve price range, sales, revenue, commission rate, listing/delisting time, and owning shop. Trigger when users mention TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, TikTok product profile, product price, product sales, TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, Nexscope product detail, product analytics. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok product leaderboards or detailed data for a specific TikTok product.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-analytics-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_analytics_v2`

`POST https://api.nexscope.ai/tiktok/productAnalyticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-analytics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | TikTok Shop market region code, e.g., US. If not specified, defaults to the server default (usually US) |  |
| `dateRange` | string | No | Relative date range, e.g., last7Day, last30Day |  |
| `currency` | string | No | Currency code, e.g., USD |  |
| `language` | string | No | Return language, e.g., zh-CN, en-US |  |
| `sortField` | object | No | Sort specification object; omitted to use default ranking |  |
| `category_ids` | array | No | Category ID list filter |  |
| `shop_id` | string | No | Shop ID filter |  |
| `creator_id` | string | No | Creator ID filter |  |
| `video_id` | string | No | Return products associated with the specified video |  |
| `livestream_id` | string | No | Return products associated with the specified livestream |  |
| `revenue_range` | string | No | Revenue / GMV range filter |  |
| `is_affiliate` | string | No | Affiliate filter: PUBLIC_PLAN or NON_AFFILIATE |  |
| `commission_rate` | number | No | Affiliate commission rate, e.g. 0.15 |  |
| `is_tts_product` | integer | No | Fully managed product filter: 1 or 0 |  |
| `unit_price_range` | string | No | Product unit-price range filter |  |
| `pageNumber` | integer | No | Page number, range 1-5 |  |
| `pageSize` | integer | No | Items per page, range 5-100 |  |
| `productId` | string | No | TikTok product ID, e.g., 1729508370969629931 (string format, to avoid large integer precision loss), obtainable from the product_id in the product rank response |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-analytics-v2.json request.json
python3 examples/python/run.py tiktok-product-analytics-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-product-analytics-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageNumber": 1,
  "productId": "1732505564636812173",
  "pageSize": 10,
  "dateRange": "last30Day",
  "sortField": {},
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-analytics-v2.response.json) · [Response example](../../examples/responses/tiktok-product-analytics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "product_id": "example-id",
        "unit_price": 1,
        "sales_volumn": 1,
        "revenue": 1,
        "video_revenue": 1,
        "live_revenue": 1,
        "showcase_revenue": 1,
        "revenue_growth_rate": 1,
        "commission_rate": 1,
        "launch_date": "2026-01-01",
        "product_shop_id": "example-id",
        "pri_cate_id": "example-id",
        "sec_cate_id": "example-id",
        "ter_cate_id": "example-id",
        "min_price": 1,
        "max_price": 1,
        "product_review_count": 1,
        "video_number": 1,
        "live_number": 1,
        "shopping_mall_revenue": 1,
        "creator_number": 1
      }
    ],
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
