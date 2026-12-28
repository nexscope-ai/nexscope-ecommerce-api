# Happy Horse 2 Video Generation

Generate ecommerce videos with the happyhorse-v2 model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/happy-horse-2-video-generation?view=api&co-from=github-ecommerce-api)

Category: Video Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_happy_horse_2_video_generation`

`POST https://api.nexscope.ai/creative/happyHorse2VideoGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/happyHorse2VideoGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/happy-horse-2-video-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `videoTime` | integer | Yes | Video duration in seconds. Supported values: 5, 10, 15. | {"allowedValues": [5, 10, 15]} |
| `prompt` | string | Yes | Video generation prompt describing motion, subject consistency, camera movement, and the ecommerce scene. Maximum 10000 characters. | {"maxLength": 10000} |
| `promptOptimizer` | boolean | No | Whether Nexscope should optimize the video prompt before generation. Defaults to false. |  |
| `isPro` | boolean | No | Whether to use the model's professional generation mode when supported. Defaults to false. |  |
| `resolution` | string | Yes | Output resolution. Supported values: 720p, 1080p. | {"allowedValues": ["720p", "1080p"]} |
| `imageList` | array | Yes | Public reference image URLs. Provide 1 to 9 images. | {"minItems": 1, "maxItems": 9} |
| `aspectRatio` | string | No | Target video aspect ratio supported by this model. Supported values: 9:16, 16:9. | {"allowedValues": ["9:16", "16:9"]} |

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
cp payloads/happy-horse-2-video-generation.json request.json
python3 examples/python/run.py happy-horse-2-video-generation request.json --dry-run
node examples/javascript/run.mjs happy-horse-2-video-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py happy-horse-2-video-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "videoTime": 10,
  "prompt": "Keep the product consistent while the camera slowly orbits and highlights material details.",
  "imageList": [
    "https://example.com/product.jpg",
    "https://example.com/ref-2.jpg"
  ],
  "resolution": "1080p"
}
```

## Response

[Complete response definition](../../schemas/happy-horse-2-video-generation.response.json) · [Response example](../../examples/responses/happy-horse-2-video-generation.json)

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
