# Tiktok Video Search API

Search and analyze TikTok video data, filter videos by region, creator, product, category, views, duration, publish time, selling/ad/AI video flags, and return views, likes, comments, shares, favorites, video sales and GMV metrics across 16 TikTok Shop sites. Trigger when users mention TikTok video search, TikTok video list, TikTok promotional videos, TikTok video data, TikTok video views, TikTok video sales, TikTok video analytics, Nexscope video, TikTok video search, TikTok video list, TikTok video analytics, TikTok promotional videos, TikTok video views, TikTok video engagement. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching or analyzing TikTok video performance metrics by criteria.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-search-v2-insights?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_search_v2_insights`

`POST https://api.nexscope.ai/tiktok/videoSearchV2Insights`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-search-v2-insights.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | Yes | Region code. Options: US (United States), ID (Indonesia), TH (Thailand), PH (Philippines), MY (Malaysia), VN (Vietnam), GB (United Kingdom), MX (Mexico), SG (Singapore), SA (Saudi Arabia), BR (Brazil), ES (Spain), JP (Japan), DE (Germany), IT (Italy), FR (France) |  |
| `userId` | string | No | Creator ID filter. Max length 1000 |  |
| `productId` | string | No | Associated product ID. Max length 1000 |  |
| `productCategoryId` | string | No | Associated product category ID. Max length 1000 |  |
| `minTotalViewsCnt` | integer | No | Video view count filter (minimum) |  |
| `maxTotalViewsCnt` | integer | No | Video view count filter (maximum) |  |
| `minDuration` | integer | No | Video duration range filter (seconds) - minimum |  |
| `maxDuration` | integer | No | Video duration range filter (seconds) - maximum |  |
| `minCreateTime` | integer | No | Publish time range filter (seconds-level timestamp) - minimum |  |
| `maxCreateTime` | integer | No | Publish time range filter (seconds-level timestamp) - maximum |  |
| `salesFlag` | integer | No | Whether a promotional video: 0=non-promotional video, 1=promotional video |  |
| `isAd` | integer | No | Whether an ad video: 0=non-ad video, 1=ad video |  |
| `createdByAi` | string | No | AI video filter; accepts only the strings "true" or "false", not a JSON boolean |  |
| `videoSortField` | integer | No | Sort field, default 3: 1=total_digg_cnt (likes), 2=create_time (publish time), 3=total_views_cnt (views) |  |
| `sortType` | integer | No | Sort direction: 0=ascending, 1=descending |  |
| `pageNum` | integer | No | Page number, starting from 1 |  |
| `pageSize` | integer | No | Items per page, default 50. Must be a multiple of 10, max 100; the third-party API limit is 10 per page, internally the gateway fetches 10 per page in multiple rounds and merges |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-search-v2-insights.json request.json
python3 examples/python/run.py tiktok-video-search-v2-insights request.json --dry-run
node examples/javascript/run.mjs tiktok-video-search-v2-insights request.json --dry-run
```

### Published request example

```json
{
  "sortType": 1,
  "pageSize": 50,
  "videoSortField": 3,
  "region": "US",
  "pageNum": 1
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-search-v2-insights.response.json) · [Response example](../../examples/responses/tiktok-video-search-v2-insights.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "videoId": "example-id",
        "officialUrl": "https://example.com/image.jpg",
        "coverUrl": "https://example.com/image.jpg",
        "duration": 1,
        "createDate": "2026-01-01",
        "userId": "example-id",
        "uniqueId": "example-id",
        "totalViewsCnt": 1,
        "totalViews1dCnt": 1,
        "totalViews7dCnt": 1,
        "totalViews30dCnt": 1,
        "totalDiggCnt": 1,
        "totalDigg1dCnt": 1,
        "totalDigg7dCnt": 1,
        "totalDigg30dCnt": 1,
        "totalCommentsCnt": 1,
        "totalSharesCnt": 1,
        "totalFavoritesCnt": 1,
        "totalVideoSaleCnt": 1,
        "totalVideoSaleGmvAmt": 1,
        "region": "US"
      }
    ],
    "columns": [],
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
