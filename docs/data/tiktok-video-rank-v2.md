# TikTok Video Rank API

TikTok Video Rank public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-rank-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_rank_v2`

`POST https://api.nexscope.ai/tiktok/videoRankV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-rank-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `date` | string | Yes | Ranking date in YYYY-MM-DD format |  |
| `rankType` | integer | Yes | Ranking type: 1, 2, or 3 |  |
| `region` | string | Yes | TikTok market region code |  |
| `videoRankField` | integer | Yes | Video ranking field: 1 or 2 |  |
| `productCategoryId` | string | No | Optional product category ID |  |
| `createdByAi` | string | No | Filter AI-created videos using the string true or false |  |
| `pageNum` | integer | No | Page number, starting at 1 |  |
| `pageSize` | integer | No | Page size from 10 to 100 in multiples of 10; default 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-rank-v2.json request.json
python3 examples/python/run.py tiktok-video-rank-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-video-rank-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageNum": 1,
  "date": "2026-12-26",
  "pageSize": 10,
  "rankType": 1,
  "videoRankField": 1,
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-rank-v2.response.json) · [Response example](../../examples/responses/tiktok-video-rank-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "videos": [
      {
        "region": "US",
        "totalViewsCnt": 1,
        "videoId": "example-video-id"
      }
    ],
    "total": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
