# Tiktok Video Analytics API

Search TikTok e-commerce trending promotional video leaderboards via Nexscope and query detailed data for specific videos. Supports viewing high-ranking/high-view/hot-selling promotional videos by region, currency, language, and date range, and using videoId to retrieve views, likes, comments, shares, revenue, GPM, and advertising metrics. Trigger when users mention TikTok video search, TikTok video ranking, TikTok viral video chart, TikTok video detail, video analytics, Nexscope video search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok trending promotional video leaderboards or detailed sales and engagement data for a specific TikTok video.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-analytics-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_analytics_v2`

`POST https://api.nexscope.ai/tiktok/videoAnalyticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-analytics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | Region/market code, e.g., US |  |
| `dateRange` | string | No | Time range, e.g., last7Day, last30Day |  |
| `pageNumber` | integer | No | Page number, value range 1-5 |  |
| `pageSize` | integer | No | Items per page, value range 5-100 |  |
| `language` | string | No | Return language, e.g., zh-CN, en-US |  |
| `currency` | string | No | Currency unit, e.g., USD |  |
| `sortField` | object | No | Sort criteria; omitted to use default rank order |  |
| `category_id` | string | No | Category ID filter |  |
| `shop_id` | string | No | Shop ID filter |  |
| `creator_id` | string | No | Creator ID filter |  |
| `product_id` | string | No | Product ID filter |  |
| `revenue_range` | string | No | GMV range; response field revenue is total GMV |  |
| `followers_range` | string | No | Creator follower range filter |  |
| `ads_roas` | number | No | Advertising ROAS filter |  |
| `videoId` | string | No | TikTok video ID, e.g., 7659161409279806734, obtainable from the video_id in the video rank response |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-analytics-v2.json request.json
python3 examples/python/run.py tiktok-video-analytics-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-video-analytics-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageNumber": 1,
  "pageSize": 10,
  "dateRange": "last7Day",
  "sortField": {},
  "videoId": "7659161409279806734",
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-analytics-v2.response.json) · [Response example](../../examples/responses/tiktok-video-analytics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "video_id": "example-id",
        "views": 1,
        "digg_count": 1,
        "comment_count": 1,
        "share_count": 1,
        "revenue": 1,
        "revenue_growth_rate": 1,
        "ad": 1,
        "ad_view_ratio": 1,
        "ad_revenue_ratio": 1,
        "ads_roas": 1,
        "belonged_creator_id": "example-id",
        "sales_volumn": 1,
        "video_gpm": 1,
        "ads_views": 1,
        "ad_cpa": 1,
        "ads_period": 1,
        "duration": 1,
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
