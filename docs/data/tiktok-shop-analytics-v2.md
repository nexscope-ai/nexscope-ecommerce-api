# Tiktok Shop Analytics API

Search TikTok e-commerce store leaderboards via Nexscope and query detailed information for specific stores. Supports viewing high-ranking, high-sales TikTok Shop stores by region, currency, language, and date range, and using shopId to retrieve revenue, sales volume, on-sale product count, self-operated/affiliate/shopping mall channel revenue, and creator collaboration count. Trigger when users mention TikTok store ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok Shop store ranking, Nexscope store search, Nexscope store ranking, TikTok store detail, TikTok shop profile, store revenue, store sales, TikTok shop ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok shop detail, TikTok store detail, Nexscope shop search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok store leaderboards or detailed data for a specific TikTok store.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-shop-analytics-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_shop_analytics_v2`

`POST https://api.nexscope.ai/tiktok/shopAnalyticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-shop-analytics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | Region/market code, e.g., US. Max length 1000 |  |
| `dateRange` | string | No | Time range, e.g., last7Day (last 7 days), last30Day (last 30 days). Max length 1000 |  |
| `pageNumber` | integer | No | Page number, value range 1-5 (out of range returns errcode 501) |  |
| `pageSize` | integer | No | Items per page, value range 5-100 |  |
| `language` | string | No | Return language, e.g., zh-CN, en-US. Max length 1000 |  |
| `currency` | string | No | Currency unit, e.g., USD. Max length 1000 |  |
| `sortField` | object | No | Sort criteria; pass an empty object {} for default rank order when not sorting |  |
| `category_ids` | array | No | Category ID list filter; results use the selected category dimension |  |
| `revenue_range` | string | No | Revenue / GMV range filter |  |
| `shop_type` | string | No | Shop type filter: BRAND or RETAILER |  |
| `category_id` | string | No | Optional category ID dimension |  |
| `shopId` | string | No | TikTok shop unique ID (string, to avoid large integer precision loss), e.g., 7495514739648989419. Obtainable from the shop_id field in the shop rank response |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-shop-analytics-v2.json request.json
python3 examples/python/run.py tiktok-shop-analytics-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-shop-analytics-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageNumber": 1,
  "shopId": "7496162162184128712",
  "pageSize": 10,
  "dateRange": "last30Day",
  "sortField": {},
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-shop-analytics-v2.response.json) · [Response example](../../examples/responses/tiktok-shop-analytics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "rank": 1,
        "shop_id": "example-id",
        "revenue": 1,
        "sales_volumn": 1,
        "on_sell_product_count": 1,
        "unit_price": 1,
        "revenue_growth_rate": 1,
        "self_promotion_revenue": 1,
        "affiliate_revenue": 1,
        "shopping_mall_revenue": 1,
        "region": "US",
        "product_number": 1,
        "self_account_revenue": 1,
        "shoppingmall_revenue": 1,
        "creator_number": 1,
        "video_number": 1,
        "live_number": 1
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
