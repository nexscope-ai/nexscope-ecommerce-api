# Product TRO Detection API

Assess product imagery for TRO, trademark, patent, and copyright infringement risk.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/product-tro-detection?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_product_tro_detection`

`POST https://api.nexscope.ai/product/troDetection`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/product-tro-detection.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `mainProductImage` | string | Yes | Main product image as a public URL or data:image/...;base64, URI; maximum 1,000 characters. |  |
| `referenceImages` | array | No | Up to 3 reference images, each a public URL or image data URI. |  |
| `otherProductImages` | array | No | Up to 5 additional product images, each a public URL or image data URI. |  |
| `ipImages` | array | No | Up to 3 intellectual-property evidence images, each a public URL or image data URI. |  |
| `referenceText` | string | No | Similar-product text, maximum 1,000 characters. |  |
| `description` | string | No | Product description, preferably the title; maximum 1,000 characters. |  |
| `ipKeywords` | array | No | Up to 20 intellectual-property keywords. |  |
| `language` | string | No | Legal report language: zh (default) or en; affects report only. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "mainProductImage",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 1,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "referenceImages",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 3,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "otherProductImages",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 5,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "ipImages",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 3,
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
cp payloads/product-tro-detection.json request.json
python3 examples/python/run.py product-tro-detection request.json --dry-run
node examples/javascript/run.mjs product-tro-detection request.json --dry-run
```

### Published request example

```json
{
  "language": "zh",
  "mainProductImage": "https://example.com/product.jpg"
}
```

## Response

[Complete response definition](../../schemas/product-tro-detection.response.json) · [Response example](../../examples/responses/product-tro-detection.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "checkId": "check-id",
    "status": "success",
    "total": 2,
    "results": [],
    "nonResults": [],
    "costToken": 225000
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
