# TikTok Video Detail API

TikTok Video Detail

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-detail?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_detail`

`POST https://api.nexscope.ai/tiktok/videoDetail`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-detail.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase request market. Returned country_code may differ; preserve both. | {"enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"]} |
| `id` | string | Yes | Video ID returned by its search operation. Keep identifiers as strings to avoid precision loss. | {"minLength": 1} |
| `include` | string | No | Comma-separated expansions: core. Request only needed expansions. | {"pattern": "^(core)(,(core))*$"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-detail.json request.json
python3 examples/python/run.py tiktok-video-detail request.json --dry-run
node examples/javascript/run.mjs tiktok-video-detail request.json --dry-run
```

### Published request example

```json
{
  "include": "core",
  "id": "6788833646091504902",
  "country": "us"
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-detail.response.json) · [Response example](../../examples/responses/tiktok-video-detail.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": []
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
