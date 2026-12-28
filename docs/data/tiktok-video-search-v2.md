# TikTok Video Keyword Search API

TikTok Video Keyword Search

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-search-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_search_v2`

`POST https://api.nexscope.ai/tiktok/videoSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase request market. Returned country_code may differ; preserve both. | {"enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"]} |
| `page` | integer | No | Page number, starting at 1. No automatic pagination. | {"minimum": 1, "default": 1} |
| `pageSize` | integer | No | Items per page, from 1 to 10. Omission preserves the upstream default. | {"minimum": 1, "maximum": 10} |
| `keyword` | string | No | Video copy or related keyword. |  |
| `category` | string | No | Use only provider-approved categories; no category enum is published. |  |
| `isCommercial` | boolean | No | Filter videos promoting products. |  |
| `minViews` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxViews` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `minLikes` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxLikes` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `minGmv30d` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxGmv30d` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `minEngagement` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxEngagement` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `accountType` | integer | No | Provider account type; business labels are unpublished. | {"enum": [0, 3, 4]} |
| `sort` | string | No | Provider-approved field followed by :asc or :desc. No complete field enum is published. | {"pattern": "^[^:]+:(asc\|desc)$", "default": "views:desc"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-search-v2.json request.json
python3 examples/python/run.py tiktok-video-search-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-video-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageSize": 3,
  "page": 1,
  "country": "us"
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-search-v2.response.json) · [Response example](../../examples/responses/tiktok-video-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [],
      "total_count": 0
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
