# Product Logo Detection & Removal API

Detect and remove product logos.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/product-logo-detection-removal?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_product_logo_detection_removal`

`POST https://api.nexscope.ai/product/logoDetectionRemoval`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/product/logoDetectionRemoval/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/product-logo-detection-removal.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the product image. The image must be up to 20 MB. |  |
| `brandName` | string | Yes | Brand name to detect or remove. |  |
| `isDetect` | boolean | No | Whether to only detect instead of removing. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrl",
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
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/product-logo-detection-removal.json request.json
python3 examples/python/run.py product-logo-detection-removal request.json --dry-run
node examples/javascript/run.mjs product-logo-detection-removal request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py product-logo-detection-removal --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "brandName": "SampleBrand",
  "isDetect": false
}
```

## Response

[Complete response definition](../../schemas/product-logo-detection-removal.response.json) · [Response example](../../examples/responses/product-logo-detection-removal.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "taskId": "example-task",
    "status": "PENDING",
    "result": null
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
