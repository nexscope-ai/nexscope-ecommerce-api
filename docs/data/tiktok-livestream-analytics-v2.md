# Tiktok Livestream Analytics API

Search TikTok e-commerce livestream leaderboards via Nexscope and query detailed data for specific livestreams. Supports viewing high-ranking, high-sales TikTok shopping livestreams by region, currency, language, and date range, and using livestreamId to retrieve revenue, viewers, duration, GPM, and number of products sold. Trigger when users mention TikTok livestream ranking, TikTok live ranking, TikTok top livestreams, TikTok live shopping ranking, TikTok livestream detail, TikTok live data, live viewers, Nexscope livestream search, Nexscope livestream ranking, TikTok livestream ranking, TikTok live ranking, TikTok top livestreams, TikTok live shopping ranking, TikTok livestream detail, Nexscope livestream search/detail, live analytics. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok livestream leaderboards or detailed data for a specific TikTok livestream.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-livestream-analytics-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_livestream_analytics_v2`

`POST https://api.nexscope.ai/tiktok/livestreamAnalyticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-livestream-analytics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | Region/market code, e.g., US. Max length 1000 |  |
| `dateRange` | string | No | Time range, e.g., last7Day (last 7 days), last30Day (last 30 days). Max length 1000 |  |
| `pageNumber` | integer | No | Page number, value range 1-5 (out of range returns errcode 501) |  |
| `pageSize` | integer | No | Items per page, value range 5-100 |  |
| `language` | string | No | Return language, e.g., zh-CN, en-US. Max length 1000 |  |
| `currency` | string | No | Currency unit, e.g., USD. Max length 1000 |  |
| `sortField` | object | No | Sort criteria, structure defined by the gateway; omit sortField for the default rank order |  |
| `category_id` | string | No | Category ID filter |  |
| `shop_id` | string | No | Shop ID filter |  |
| `creator_id` | string | No | Creator ID filter |  |
| `product_id` | string | No | Product ID filter |  |
| `followers_range` | string | No | Creator follower range filter |  |
| `livestreamId` | string | No | Target livestream unique ID (camelCase), e.g., 7661409374878878494. Typically obtained from the livestream_id in the livestream rank endpoint. Max length 1000 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-livestream-analytics-v2.json request.json
python3 examples/python/run.py tiktok-livestream-analytics-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-livestream-analytics-v2 request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "dateRange": "last30Day",
  "pageNumber": 1,
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-livestream-analytics-v2.response.json) · [Response example](../../examples/responses/tiktok-livestream-analytics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "livestream_start_time": 1,
        "livestream_end_time": 1,
        "livestream_duration": 1,
        "livestream_id": "example-id",
        "creator_id": "example-id",
        "views": 1,
        "viewers": 1,
        "gpm": 1,
        "product_number": 1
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
