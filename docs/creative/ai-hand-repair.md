# AI Hand Repair API

Repair distorted hands in an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-hand-repair?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_hand_repair`

`POST https://api.nexscope.ai/creative/aiHandRepair`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiHandRepair/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-hand-repair.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the image requiring hand repair. The image must be between 300 and 4096 pixels in both width and height, and its width-to-height ratio must be between 0.4 and 2.5. |  |
| `personType` | integer | Yes | Person type. Supported values: 0 (girl), 1 (boy), 2 (adult woman), 3 (adult man). |  |
| `maskUrl` | string | No | Optional mask URL for the hand repair area. |  |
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
    "minWidthPixels": 300,
    "maxWidthPixels": 4096,
    "minHeightPixels": 300,
    "maxHeightPixels": 4096,
    "minAspectRatio": 0.4,
    "maxAspectRatio": 2.5
  },
  {
    "fieldName": "maskUrl",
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
cp payloads/ai-hand-repair.json request.json
python3 examples/python/run.py ai-hand-repair request.json --dry-run
node examples/javascript/run.mjs ai-hand-repair request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-hand-repair --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/model-reference.jpg",
  "personType": 2,
  "maskUrl": "https://example.com/mask.png",
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-hand-repair.response.json) · [Response example](../../examples/responses/ai-hand-repair.json)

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
