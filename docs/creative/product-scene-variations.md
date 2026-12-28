# Product Scene Variations API

Create scene variations from an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/product-scene-variations?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_product_scene_variations`

`POST https://api.nexscope.ai/product/sceneVariations`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/product/sceneVariations/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/product-scene-variations.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the product image. The image must be up to 20 MB and between 385 and 8192 pixels in both width and height. |  |
| `segImageUrl` | string | No | Optional segmentation mask URL. |  |
| `strength` | number | No | Variation strength from 0.1 to 1. Defaults to 0.5. |  |
| `prompt` | string | No | Scene generation prompt, up to 600 characters. |  |
| `imageOutputWidth` | integer | No | Desired output width in pixels, from 32 to 2048. |  |
| `imageOutputHeight` | integer | No | Desired output height in pixels, from 32 to 2048. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. |  |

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
    "minWidthPixels": 385,
    "maxWidthPixels": 8192,
    "minHeightPixels": 385,
    "maxHeightPixels": 8192,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "segImageUrl",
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
cp payloads/product-scene-variations.json request.json
python3 examples/python/run.py product-scene-variations request.json --dry-run
node examples/javascript/run.mjs product-scene-variations request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py product-scene-variations --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "segImageUrl": "https://example.com/mask.png",
  "strength": 0.5,
  "prompt": "modern kitchen countertop",
  "imageOutputWidth": 1024,
  "imageOutputHeight": 1024,
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/product-scene-variations.response.json) · [Response example](../../examples/responses/product-scene-variations.json)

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
