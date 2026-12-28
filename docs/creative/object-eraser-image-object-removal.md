# Object Eraser & Image Object Removal API

Erase masked objects from an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/object-eraser-image-object-removal?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_object_eraser_image_object_removal`

`POST https://api.nexscope.ai/creative/objectEraserImageObjectRemoval`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/objectEraserImageObjectRemoval/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/object-eraser-image-object-removal.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the base image. The image must be between 300 and 4096 pixels in both width and height, and its width-to-height ratio must be between 0.4 and 2.5. |  |
| `maskImageUrl` | string | Yes | Public URL of the mask image for the area to erase. |  |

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
    "minWidthPixels": 300,
    "maxWidthPixels": 4096,
    "minHeightPixels": 300,
    "maxHeightPixels": 4096,
    "minAspectRatio": 0.4,
    "maxAspectRatio": 2.5
  },
  {
    "fieldName": "maskImageUrl",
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
cp payloads/object-eraser-image-object-removal.json request.json
python3 examples/python/run.py object-eraser-image-object-removal request.json --dry-run
node examples/javascript/run.mjs object-eraser-image-object-removal request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py object-eraser-image-object-removal --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "maskImageUrl": "https://example.com/mask.png"
}
```

## Response

[Complete response definition](../../schemas/object-eraser-image-object-removal.response.json) · [Response example](../../examples/responses/object-eraser-image-object-removal.json)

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
