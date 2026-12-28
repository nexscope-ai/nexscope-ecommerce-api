# Kling 3 Omni Video Generation

Generate ecommerce videos with the kling-v3-omni model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/kling-3-omni-video-generation?view=api&co-from=github-ecommerce-api)

Category: Video Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_kling_3_omni_video_generation`

`POST https://api.nexscope.ai/creative/kling3OmniVideoGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/kling3OmniVideoGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/kling-3-omni-video-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `videoTime` | integer | Yes | Video duration in seconds. Supported values: 5, 10, 15. | {"allowedValues": [5, 10, 15]} |
| `prompt` | string | Yes | Video generation prompt describing motion, subject consistency, camera movement, and the ecommerce scene. Maximum 10000 characters. | {"maxLength": 10000} |
| `promptOptimizer` | boolean | No | Whether Nexscope should optimize the video prompt before generation. Defaults to false. |  |
| `isPro` | boolean | No | Whether to use the model's professional generation mode when supported. Defaults to false. |  |
| `resolution` | string | No | Output resolution. Supported values: 720p, 1080p. | {"allowedValues": ["720p", "1080p"]} |
| `imageUrl` | string | No | Public URL of a first-frame or primary reference image. |  |
| `imageList` | array | No | Public reference image URLs. Provide 1 to 7 images. | {"minItems": 1, "maxItems": 7} |
| `aspectRatio` | string | No | Target video aspect ratio supported by this model. Supported values: 1:1, 9:16, 16:9. | {"allowedValues": ["1:1", "9:16", "16:9"], "requiredWhenPresent": ["imageList"]} |
| `lastFrameImageUrl` | string | No | Optional public URL of the final-frame image. Requires 1080p. | {"requires": {"resolution": ["1080p"]}} |

### Required alternatives

```json
[
  {
    "fields": [
      "imageUrl",
      "imageList"
    ],
    "message": "Add at least one reference image using either imageUrl or imageList."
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
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "imageList",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 7,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "lastFrameImageUrl",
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
cp payloads/kling-3-omni-video-generation.json request.json
python3 examples/python/run.py kling-3-omni-video-generation request.json --dry-run
node examples/javascript/run.mjs kling-3-omni-video-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py kling-3-omni-video-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "videoTime": 10,
  "prompt": "Keep the product consistent while the camera slowly orbits and highlights material details.",
  "imageUrl": "https://example.com/source-image.jpg",
  "resolution": "1080p"
}
```

## Response

[Complete response definition](../../schemas/kling-3-omni-video-generation.response.json) · [Response example](../../examples/responses/kling-3-omni-video-generation.json)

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
