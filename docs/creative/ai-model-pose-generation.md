# AI Model Pose Generation API

Create new pose variants for a model image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-model-pose-generation?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_model_pose_generation`

`POST https://api.nexscope.ai/creative/aiModelPoseGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiModelPoseGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-model-pose-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the model image. The image must be up to 20 MB and between 385 and 4096 pixels in both width and height. |  |
| `prompt` | string | No | Text prompt describing the target pose. |  |
| `postureUrl` | string | No | Optional posture reference image URL. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "prompt",
      "postureUrl"
    ],
    "message": "Provide either prompt or postureUrl to guide the target pose."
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
    "maxWidthPixels": 4096,
    "minHeightPixels": 385,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "postureUrl",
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
cp payloads/ai-model-pose-generation.json request.json
python3 examples/python/run.py ai-model-pose-generation request.json --dry-run
node examples/javascript/run.mjs ai-model-pose-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-model-pose-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/model-reference.jpg",
  "prompt": "standing naturally with one hand holding the product",
  "postureUrl": "https://example.com/pose.jpg",
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-model-pose-generation.response.json) · [Response example](../../examples/responses/ai-model-pose-generation.json)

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
