# AI Model Scene & Background Replacement API

Place a model image into a new scene.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-model-scene-background-replacement?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_model_scene_background_replacement`

`POST https://api.nexscope.ai/creative/aiModelSceneBackgroundReplacement`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiModelSceneBackgroundReplacement/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-model-scene-background-replacement.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the model image. The image must be up to 20 MB and between 385 and 8192 pixels in both width and height. |  |
| `sceneImgUrl` | string | No | Optional public URL of the target scene reference. |  |
| `scenePrompt` | string | No | Optional text prompt describing the target scene. |  |
| `imageSegUrl` | string | No | Optional model segmentation mask URL. |  |
| `sceneStrength` | number | No | Scene reference strength from 0 to 1. Defaults to 0.7. |  |
| `genOriRes` | boolean | No | Whether to generate the original resolution. Defaults to false. |  |
| `realModel` | boolean | No | Whether to prefer realistic model rendering. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "sceneImgUrl",
      "scenePrompt"
    ],
    "message": "Provide either sceneImgUrl or scenePrompt to describe the target scene."
  }
]
```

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
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ai-model-scene-background-replacement.json request.json
python3 examples/python/run.py ai-model-scene-background-replacement request.json --dry-run
node examples/javascript/run.mjs ai-model-scene-background-replacement request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-model-scene-background-replacement --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/model-reference.jpg",
  "scenePrompt": "bright studio showroom",
  "sceneStrength": 0.7,
  "genOriRes": false,
  "realModel": true,
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-model-scene-background-replacement.response.json) · [Response example](../../examples/responses/ai-model-scene-background-replacement.json)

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
