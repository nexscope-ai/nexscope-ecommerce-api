# Seedance 2.5 Video Generation

Generate ecommerce videos with the seedance-2-5 model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seedance-2-5-video-generation?view=api&co-from=github-ecommerce-api)

Category: Video Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_seedance_2_5_video_generation`

`POST https://api.nexscope.ai/creative/seedance25VideoGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/seedance25VideoGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/seedance-2-5-video-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `videoTime` | integer | Yes | Video duration in seconds. Supported values: 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30. | {"allowedValues": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]} |
| `prompt` | string | Yes | Video generation prompt describing motion, subject consistency, camera movement, and the ecommerce scene. Maximum 10000 characters. | {"maxLength": 10000} |
| `promptOptimizer` | boolean | No | Whether Nexscope should optimize the video prompt before generation. Defaults to false. |  |
| `isPro` | boolean | No | Whether to use the model's professional generation mode when supported. Defaults to false. |  |
| `resolution` | string | No | Output resolution. Supported values: 480p, 720p, 1080p. | {"allowedValues": ["480p", "720p", "1080p"]} |
| `imageUrl` | string | No | Public URL of a first-frame or primary reference image. Each image must be between 300 and 6000 pixels in both width and height. |  |
| `imageList` | array | No | Public reference image URLs. Provide 1 to 30 images. Each image must be between 300 and 6000 pixels in both width and height. | {"minItems": 1, "maxItems": 30} |
| `video` | array | No | Optional public reference-video URL list. Reference-video mode cannot be combined with image references or a final-frame image. | {"minItems": 1, "conflictsWith": ["imageUrl", "imageList", "lastFrameImageUrl"]} |
| `audio` | array | No | Optional mp3/wav reference audio URLs, <=15 MB each. Seedance 2.0: up to 3 clips, each 2..15s and total <=15s; requires image/video. Seedance 2.5: up to 10 clips, each 2..30s and total <=30s; audio-only allowed. | {"conflictsWith": ["lastFrameImageUrl"], "maxItems": 10} |
| `aspectRatio` | string | No | Target video aspect ratio supported by this model. Supported values: 16:9, 4:3, 1:1, 3:4, 9:16, 21:9. | {"allowedValues": ["16:9", "4:3", "1:1", "3:4", "9:16", "21:9"]} |
| `voice` | boolean | No | Whether to generate an audio track. Defaults to true. | {"default": true} |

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
    "maxWidthPixels": 6000,
    "minHeightPixels": 300,
    "maxHeightPixels": 6000,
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
    "maxFiles": 30,
    "minWidthPixels": 300,
    "maxWidthPixels": 6000,
    "minHeightPixels": 300,
    "maxHeightPixels": 6000,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "video",
    "mediaKind": "video",
    "acceptedContentTypes": [
      "video/mp4",
      "video/quicktime"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 5,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "audio",
    "mediaKind": "audio",
    "acceptedContentTypes": [
      "audio/mpeg",
      "audio/wav",
      "audio/x-wav"
    ],
    "maxFileSizeBytes": "15728640",
    "maxFiles": 10,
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
cp payloads/seedance-2-5-video-generation.json request.json
python3 examples/python/run.py seedance-2-5-video-generation request.json --dry-run
node examples/javascript/run.mjs seedance-2-5-video-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py seedance-2-5-video-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "videoTime": 5,
  "prompt": "Keep the product consistent while the camera slowly orbits and highlights material details.",
  "imageUrl": "https://example.com/source-image.jpg",
  "resolution": "480p"
}
```

## Response

[Complete response definition](../../schemas/seedance-2-5-video-generation.response.json) · [Response example](../../examples/responses/seedance-2-5-video-generation.json)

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
