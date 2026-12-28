# TikTok Video Related Products API

TikTok Video Related Products

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-related-products?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_related_products`

`POST https://api.nexscope.ai/tiktok/videoRelatedProducts`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-related-products.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase request market. Returned country_code may differ; preserve both. | {"enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"]} |
| `id` | string | Yes | Video ID returned by its search operation. Keep identifiers as strings to avoid precision loss. | {"minLength": 1} |
| `page` | integer | No | Page number, starting at 1. No automatic pagination. | {"minimum": 1, "default": 1} |
| `pageSize` | integer | No | Items per page, from 1 to 10. Omission preserves the upstream default. | {"minimum": 1, "maximum": 10} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-related-products.json request.json
python3 examples/python/run.py tiktok-video-related-products request.json --dry-run
node examples/javascript/run.mjs tiktok-video-related-products request.json --dry-run
```

### Published request example

```json
{
  "id": "7672655263672864013",
  "country": "us",
  "page": 1,
  "pageSize": 3
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-related-products.response.json) · [Response example](../../examples/responses/tiktok-video-related-products.json)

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
