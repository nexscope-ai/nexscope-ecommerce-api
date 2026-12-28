# MiniMax H3 Lite Video Generation

Generate ecommerce videos with the minimax-h3-lite model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/minimax-h3-lite-video-generation?view=api&co-from=github-ecommerce-api)

Category: Video Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_minimax_h3_lite_video_generation`

`POST https://api.nexscope.ai/creative/minimaxH3LiteVideoGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/minimaxH3LiteVideoGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/minimax-h3-lite-video-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `videoTime` | integer | Yes | Video duration in seconds. Supported values: 5, 10, 15. | {"allowedValues": [5, 10, 15]} |
| `prompt` | string | Yes | Video generation prompt describing motion, subject consistency, camera movement, and the ecommerce scene. Maximum 10000 characters. | {"maxLength": 10000} |
| `promptOptimizer` | boolean | No | Whether Nexscope should optimize the video prompt before generation. Defaults to false. |  |
| `isPro` | boolean | No | Whether to use the model's professional generation mode when supported. Defaults to false. |  |
| `resolution` | string | Yes | Output resolution. Supported values: 768p. | {"allowedValues": ["768p"]} |
| `imageList` | array | Yes | Public reference image URLs. Provide 1 to 9 images. | {"minItems": 1, "maxItems": 9} |
| `aspectRatio` | string | No | Target video aspect ratio supported by this model. Supported values: adaptive, 9:16, 16:9, 1:1, 4:3, 3:4, 21:9. | {"allowedValues": ["adaptive", "9:16", "16:9", "1:1", "4:3", "3:4", "21:9"]} |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageList",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 9,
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
cp payloads/minimax-h3-lite-video-generation.json request.json
python3 examples/python/run.py minimax-h3-lite-video-generation request.json --dry-run
node examples/javascript/run.mjs minimax-h3-lite-video-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py minimax-h3-lite-video-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "videoTime": 5,
  "prompt": "Keep the product consistent while the camera slowly orbits and highlights material details.",
  "imageList": [
    "https://example.com/product.jpg",
    "https://example.com/ref-2.jpg"
  ],
  "resolution": "768p"
}
```

## Response

[Complete response definition](../../schemas/minimax-h3-lite-video-generation.response.json) · [Response example](../../examples/responses/minimax-h3-lite-video-generation.json)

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
