# Product Replacement API

Replace a product region in an ecommerce image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/product-replacement?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_product_replacement`

`POST https://api.nexscope.ai/product/replacement`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/product/replacement/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/product-replacement.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the base image. The image must be up to 20 MB and between 384 and 8192 pixels in both width and height. |  |
| `targetOriginUrl` | string | Yes | Public URL of the replacement product image. |  |
| `sourceImageUrl` | string | No | Optional source product crop URL. |  |
| `targetImageUrl` | string | No | Optional processed replacement product URL. |  |
| `denoiseStrength` | number | No | Generation denoise strength from 0 to 1. Defaults to 0.5. |  |
| `imageOutputWidth` | integer | No | Desired output width in pixels, from 32 to 4096. |  |
| `imageOutputHeight` | integer | No | Desired output height in pixels, from 32 to 4096. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |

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
    "minWidthPixels": 384,
    "maxWidthPixels": 8192,
    "minHeightPixels": 384,
    "maxHeightPixels": 8192,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "targetOriginUrl",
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
    "fieldName": "sourceImageUrl",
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
    "fieldName": "targetImageUrl",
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
cp payloads/product-replacement.json request.json
python3 examples/python/run.py product-replacement request.json --dry-run
node examples/javascript/run.mjs product-replacement request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py product-replacement --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/source-image.jpg",
  "targetOriginUrl": "https://example.com/product.jpg",
  "sourceImageUrl": "https://example.com/source-product.jpg",
  "targetImageUrl": "https://example.com/target-product.png",
  "denoiseStrength": 0.5,
  "imageOutputWidth": 1024,
  "imageOutputHeight": 1024,
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/product-replacement.response.json) · [Response example](../../examples/responses/product-replacement.json)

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
