# TikTok Creator Search API

TikTok Creator Search with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-search-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_search_v2`

`POST https://api.nexscope.ai/tiktok/creatorSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 10, "type": "integer"} |
| `keyword` | string | No | Creator search keyword. | {"type": "string", "description": "Creator search keyword.", "example": "beauty"} |
| `category` | string | No | Creator category. | {"type": "string", "description": "Creator category."} |
| `hasContact` | boolean | No | Filter by availability of public contact information. | {"type": "boolean", "description": "Filter by availability of public contact information.", "example": true} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "gmv_30d:desc", "example": "gmv_30d:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^[A-Za-z0-9_]+:(asc\|desc)$"} |
| `minFollowers` | number | No | Minimum follower count. | {"type": "number", "description": "Minimum follower count."} |
| `maxFollowers` | number | No | Maximum follower count. | {"type": "number", "description": "Maximum follower count."} |
| `minGmv30d` | number | No | Minimum 30-day GMV. | {"type": "number", "description": "Minimum 30-day GMV."} |
| `maxGmv30d` | number | No | Maximum 30-day GMV. | {"type": "number", "description": "Maximum 30-day GMV."} |
| `minAvgViews` | number | No | Minimum average view count. | {"type": "number", "description": "Minimum average view count."} |
| `maxAvgViews` | number | No | Maximum average view count. | {"type": "number", "description": "Maximum average view count."} |
| `minEngagement` | number | No | Minimum engagement rate. | {"type": "number", "description": "Minimum engagement rate."} |
| `maxEngagement` | number | No | Maximum engagement rate. | {"type": "number", "description": "Maximum engagement rate."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-search-v2.json request.json
python3 examples/python/run.py tiktok-creator-search-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "keyword": "beauty",
  "pageSize": 5
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-search-v2.response.json) · [Response example](../../examples/responses/tiktok-creator-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "account_type": null,
          "author_avg_engagement_rate": null,
          "bio_email": null
        }
      ]
    }
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
