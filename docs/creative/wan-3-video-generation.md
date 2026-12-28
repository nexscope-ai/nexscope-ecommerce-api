# Wan 3 Video Generation

Generate ecommerce videos with the wan3 model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/wan-3-video-generation?view=api&co-from=github-ecommerce-api)

Category: Video Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_wan_3_video_generation`

`POST https://api.nexscope.ai/creative/wan3VideoGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/wan3VideoGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/wan-3-video-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `videoTime` | integer | Yes | Video duration in seconds. Supported values: 5, 10, 15, 20, 25, 30. | {"allowedValues": [5, 10, 15, 20, 25, 30]} |
| `prompt` | string | Yes | Video generation prompt describing motion, subject consistency, camera movement, and the ecommerce scene. Maximum 10000 characters. | {"maxLength": 10000} |
| `promptOptimizer` | boolean | No | Whether Nexscope should optimize the video prompt before generation. Defaults to false. |  |
| `isPro` | boolean | No | Whether to use the model's professional generation mode when supported. Defaults to false. |  |
| `resolution` | string | Yes | Output resolution. Supported values: 480p, 720p, 1080p. | {"allowedValues": ["480p", "720p", "1080p"]} |
| `imageUrl` | string | No | Public URL of a first-frame or primary reference image. |  |
| `imageList` | array | No | Public reference image URLs. Provide 1 to 10 images. | {"minItems": 1, "maxItems": 10} |
| `video` | array | No | Optional public reference-video URL list. Reference-video mode cannot be combined with image references or a final-frame image. | {"minItems": 1, "conflictsWith": ["imageUrl", "imageList", "lastFrameImageUrl"]} |
| `audio` | array | No | Optional mp3/wav reference audio URLs, <=15 MB each. Up to 5 clips, each 1..15s and total <=15s. Requires an image or reference video. Describe how the audio should influence the video in prompt. | {"conflictsWith": ["lastFrameImageUrl"], "maxItems": 5} |
| `aspectRatio` | string | No | Target video aspect ratio supported by this model. Supported values: 16:9, 4:3, 1:1, 3:4, 9:16. | {"allowedValues": ["16:9", "4:3", "1:1", "3:4", "9:16"]} |
| `lastFrameImageUrl` | string | No | Optional public URL of the final-frame image. Use imageUrl for the first frame; do not combine first-and-last-frame mode with imageList or video. | {"conflictsWith": ["imageList", "video"]} |

### Required alternatives

```json
[
  {
    "fields": [
      "imageUrl",
      "imageList",
      "video"
    ],
    "message": "Add at least one reference using imageUrl, imageList, or video."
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
    "maxFiles": 10,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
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
    "maxFiles": 5,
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
cp payloads/wan-3-video-generation.json request.json
python3 examples/python/run.py wan-3-video-generation request.json --dry-run
node examples/javascript/run.mjs wan-3-video-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py wan-3-video-generation --task TASK_ID --dry-run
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

[Complete response definition](../../schemas/wan-3-video-generation.response.json) · [Response example](../../examples/responses/wan-3-video-generation.json)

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
