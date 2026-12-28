# AI Model Swap API 2.0

Swap a product image onto a fixed model reference.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-model-swap-2-0?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_model_swap_2_0`

`POST https://api.nexscope.ai/creative/aiModelSwap20`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiModelSwap20/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-model-swap-2-0.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the source product or outfit image. The image must be up to 20 MB and between 385 and 8192 pixels in both width and height. |  |
| `modelImageUrl` | string | Yes | Public URL of the full model reference image. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |
| `imageSegUrl` | string | No | Optional segmentation mask URL for the source image. |  |
| `sceneImgUrl` | string | No | Optional scene reference image URL. |  |
| `sceneStrength` | number | No | Scene reference strength from 0 to 1. Defaults to 0.7. |  |
| `genOriRes` | boolean | No | Whether to generate the original resolution. Defaults to false. |  |
| `realModel` | boolean | No | Whether to prefer a realistic model style. |  |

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
    "fieldName": "modelImageUrl",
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
    "fieldName": "imageSegUrl",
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
    "fieldName": "sceneImgUrl",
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
cp payloads/ai-model-swap-2-0.json request.json
python3 examples/python/run.py ai-model-swap-2-0 request.json --dry-run
node examples/javascript/run.mjs ai-model-swap-2-0 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-model-swap-2-0 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/source-image.jpg",
  "modelImageUrl": "https://example.com/model-reference.jpg",
  "outputNum": 1,
  "imageSegUrl": "https://example.com/mask.png",
  "sceneImgUrl": "https://example.com/scene.jpg",
  "sceneStrength": 0.7,
  "genOriRes": false,
  "realModel": true
}
```

## Response

[Complete response definition](../../schemas/ai-model-swap-2-0.response.json) · [Response example](../../examples/responses/ai-model-swap-2-0.json)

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
