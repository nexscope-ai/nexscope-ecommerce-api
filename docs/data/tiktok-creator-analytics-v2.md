# Tiktok Creator Analytics API

Search TikTok e-commerce creator leaderboards via Nexscope and query detailed profiles for specific creators. Supports viewing top-performing influencer-sellers by region, currency, language, and date range, and using creatorId to retrieve follower count, video/live revenue and GPM, contact information, and associated shops. Trigger when users mention TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, TikTok creator profile, creator homepage data, creator contact info, TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, creator analytics, Nexscope creator search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok creator leaderboards or detailed sales performance data for a specific TikTok creator.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-analytics-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_analytics_v2`

`POST https://api.nexscope.ai/tiktok/creatorAnalyticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-analytics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | Region/market code, e.g., US |  |
| `dateRange` | string | No | Time range, e.g., last7Day, last30Day |  |
| `pageNumber` | integer | No | Rank requests only: page number 1-5; detail requests are unaffected. Finite numeric strings and optional null remain accepted for compatibility. |  |
| `pageSize` | integer | No | Rank requests only: items per page 5-100; detail requests are unaffected. Finite numeric strings and optional null remain accepted for compatibility. |  |
| `language` | string | No | Return language, e.g., zh-CN, en-US |  |
| `currency` | string | No | Currency unit, e.g., USD |  |
| `sortField` | object | No | Sort criteria; pass an empty object {} for default rank order when not sorting |  |
| `category_ids` | array | No | Category ID list filter |  |
| `shop_id` | string | No | Shop ID filter |  |
| `revenue_range` | string | No | Revenue / GMV range filter |  |
| `creator_type` | string | No | Creator type filter |  |
| `followers_range` | string | No | Follower range filter |  |
| `engagement_rate` | string | No | Engagement-rate filter |  |
| `creatorId` | string | No | Creator unique ID, e.g., 7153432386608251946, obtainable from the creator_id in the creator rank response |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-analytics-v2.json request.json
python3 examples/python/run.py tiktok-creator-analytics-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-analytics-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageNumber": 1,
  "pageSize": 10,
  "dateRange": "last30Day",
  "sortField": {},
  "creatorId": "68616495085350913",
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-analytics-v2.response.json) · [Response example](../../examples/responses/tiktok-creator-analytics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "creator_id": "example-id",
        "sales_volumn": 1,
        "revenue": 1,
        "video_revenue": 1,
        "live_revenue": 1,
        "revenue_growth_rate": 1,
        "creator_belonged_shop_id": "example-id",
        "new_followers": 1,
        "unit_price": 1,
        "video_number": 1,
        "video_views": 1,
        "video_gpm": 1,
        "live_number": 1,
        "live_views": 1,
        "live_gpm": 1,
        "product_number": 1,
        "shop_number": 1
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
