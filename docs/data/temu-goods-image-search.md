# Nexscope Temu Image Search API

Image Search using Nexscope Temu data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-goods-image-search?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_goods_image_search`

`POST https://api.nexscope.ai/temu/goodsImageSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-goods-image-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Provider OSS temporary image URL, obtained through presignedPut and a successful PUT upload with the signature query removed. Replace the example.invalid placeholder before calling; external URLs are rejected upstream. Actual image must be at most 10 MB and JPEG, PNG, GIF, WebP or BMP. | {"maxLength": 2048, "description": "Provider OSS temporary image URL, obtained through presignedPut and a successful PUT upload with the signature query removed. Replace the example.invalid placeholder before calling; external URLs are rejected upstream. Actual image must be at most 10 MB and JPEG, PNG, GIF, WebP or BMP.", "minLength": 1, "type": "string", "format": "uri"} |
| `contentType` | string | No | Must match OSS response and actual image bytes; omitted means server detection. | {"maxLength": 100, "description": "Must match OSS response and actual image bytes; omitted means server detection.", "enum": ["image/jpeg", "image/png", "image/gif", "image/webp", "image/bmp"], "type": "string"} |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrl",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/gif",
      "image/webp",
      "image/bmp"
    ],
    "maxFileSizeBytes": "10000000",
    "maxFiles": 1,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-goods-image-search.json request.json
python3 examples/python/run.py temu-goods-image-search request.json --dry-run
node examples/javascript/run.mjs temu-goods-image-search request.json --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.invalid/replace-with-provider-oss-image",
  "contentType": "image/jpeg"
}
```

## Response

[Complete response definition](../../schemas/temu-goods-image-search.response.json) · [Response example](../../examples/responses/temu-goods-image-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "columns": [],
    "items": [],
    "total": 0
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
