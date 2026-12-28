# TikTok Creator Related Videos API

TikTok Creator Related Videos with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-related-videos?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_related_videos`

`POST https://api.nexscope.ai/tiktok/creatorRelatedVideos`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-related-videos.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 10, "type": "integer"} |
| `id` | string | Yes | Creator ID, preserved as a string. | {"example": "7302162228386776110", "description": "Creator ID, preserved as a string.", "minLength": 1, "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-related-videos.json request.json
python3 examples/python/run.py tiktok-creator-related-videos request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-related-videos request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "id": "7302162228386776110",
  "page": 1,
  "pageSize": 5
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-related-videos.response.json) · [Response example](../../examples/responses/tiktok-creator-related-videos.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "tiktok_creator_detail_is_ad": null,
          "tiktok_creator_detail_is_aigc_video": null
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
