# TikTok Product Image Search API

TikTok Product Image Search with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-image-search?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_image_search`

`POST https://api.nexscope.ai/tiktok/productImageSearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-image-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `osKey` | string | Yes | osKey returned after uploading the image through the Nexscope provider upload flow; obtain this value before calling. | {"minLength": 1, "type": "string", "description": "osKey returned after uploading the image through the Nexscope provider upload flow; obtain this value before calling."} |
| `country` | string | No | Uppercase two-letter market code. | {"default": "US", "example": "US", "description": "Uppercase two-letter market code.", "type": "string", "pattern": "^[A-Z]{2}$"} |

### Asset upload constraints

```json
[
  {
    "fieldName": "osKey",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png"
    ],
    "maxFileSizeBytes": "20971520",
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
cp payloads/tiktok-product-image-search.json request.json
python3 examples/python/run.py tiktok-product-image-search request.json --dry-run
node examples/javascript/run.mjs tiktok-product-image-search request.json --dry-run
```

### Published request example

```json
{
  "osKey": "REPLACE_WITH_UPLOADED_OS_KEY",
  "country": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-image-search.response.json) · [Response example](../../examples/responses/tiktok-product-image-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "product_id": null,
          "product_name": null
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
