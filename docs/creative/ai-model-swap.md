# AI Model Swap API

Swap an ecommerce product image onto a target model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-model-swap?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_model_swap`

`POST https://api.nexscope.ai/creative/aiModelSwap`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiModelSwap/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-model-swap.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the source product or outfit image. The image must be up to 20 MB and between 385 and 8192 pixels in both width and height. |  |
| `modelHeadImageUrl` | string | Yes | Public URL of the target model head image. The image must be up to 5 MB and between 512 and 2048 pixels in both width and height. |  |
| `imageSegUrl` | string | No | Optional segmentation mask URL for the source image. |  |
| `sceneImgUrl` | string | No | Optional scene reference image URL. The image must be up to 10 MB and between 768 and 4096 pixels in both width and height. |  |
| `sceneStrength` | number | No | Scene reference strength from 0 to 1. Defaults to 0.7. |  |
| `modelPrompt` | string | No | Comma-separated model appearance terms, such as smile, laugh, sitting, lying, fat, plump, slim, sideways, profile, back, or bald. |  |
| `customPrompt` | string | No | Positive generation prompt, up to 600 characters. |  |
| `customNegPrompt` | string | No | Negative prompt to avoid unwanted artifacts. |  |
| `genOriRes` | boolean | No | Whether to generate the original resolution. Defaults to false. |  |
| `realModel` | boolean | No | Whether to prefer a realistic model style. |  |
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
    "minWidthPixels": 385,
    "maxWidthPixels": 8192,
    "minHeightPixels": 385,
    "maxHeightPixels": 8192,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "modelHeadImageUrl",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "5242880",
    "maxFiles": 1,
    "minWidthPixels": 512,
    "maxWidthPixels": 2048,
    "minHeightPixels": 512,
    "maxHeightPixels": 2048,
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
    "maxFileSizeBytes": "10485760",
    "maxFiles": 1,
    "minWidthPixels": 768,
    "maxWidthPixels": 4096,
    "minHeightPixels": 768,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ai-model-swap.json request.json
python3 examples/python/run.py ai-model-swap request.json --dry-run
node examples/javascript/run.mjs ai-model-swap request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-model-swap --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/source-image.jpg",
  "modelHeadImageUrl": "https://example.com/model-reference.jpg",
  "imageSegUrl": "https://example.com/mask.png",
  "sceneImgUrl": "https://example.com/scene.jpg",
  "sceneStrength": 0.7,
  "modelPrompt": "smile, slim",
  "customPrompt": "clean ecommerce catalog photo",
  "customNegPrompt": "blur, distorted hands",
  "genOriRes": false,
  "realModel": true,
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-model-swap.response.json) · [Response example](../../examples/responses/ai-model-swap.json)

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
