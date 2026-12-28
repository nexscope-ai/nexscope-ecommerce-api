# Image Upscale API

Upscale and enhance an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/image-upscale?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_image_upscale`

`POST https://api.nexscope.ai/image/upscale`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/image/upscale/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/image-upscale.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the image to upscale. Width and height must each be at most 4096 pixels. |  |
| `magnification` | number | Yes | Upscaling magnification factor from 1 to 4. Decimal values are supported. |  |
| `enhanceQuality` | boolean | No | Whether to enhance image quality during upscaling. |  |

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
    "maxWidthPixels": 4096,
    "minHeightPixels": null,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/image-upscale.json request.json
python3 examples/python/run.py image-upscale request.json --dry-run
node examples/javascript/run.mjs image-upscale request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py image-upscale --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "magnification": 2.0,
  "enhanceQuality": true
}
```

## Response

[Complete response definition](../../schemas/image-upscale.response.json) · [Response example](../../examples/responses/image-upscale.json)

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
