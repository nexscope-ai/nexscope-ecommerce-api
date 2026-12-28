# AI Video Reclone API

Recreate a product marketing video from references.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-video-reclone?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_video_reclone`

`POST https://api.nexscope.ai/creative/aiVideoReclone`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiVideoReclone/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-video-reclone.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `refVideoUrl` | string | Yes | Public URL of the reference video. |  |
| `refImageList` | array | Yes | Public image URLs for product or visual references. |  |
| `videoType` | string | Yes | Video model. Supported values: seedance-2-0, seedance-2-0-fast, seedance-2-0-mini, seedance-2-5, happyhorse-v2, or happywan. |  |
| `videoTime` | integer | No | Optional target video duration in seconds. Seedance 2.0, Fast, Mini, and HappyHorse V2 support any integer from 5 through 15; Seedance 2.5 supports 5, 10, 15, 20, 25, or 30; HappyWan supports 5, 10, 15, 20, 25, 30, 35, 40, or 45. | {"allowedValues": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 25, 30, 35, 40, 45], "allowedValuesBy": {"videoType": {"seedance-2-5": [5, 10, 15, 20, 25, 30], "seedance-2-0-mini": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "seedance-2-0-fast": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "happyhorse-v2": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "happywan": [5, 10, 15, 20, 25, 30, 35, 40, 45], "seedance-2-0": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]}}} |
| `resolution` | string | Yes | Target video resolution supported by the selected model, such as 720p or 1080p. |  |
| `aspectRatio` | string | No | Target video aspect ratio supported by the selected model. |  |
| `saleCountry` | string | Yes | Target market country code used to localize the recreated video. |  |
| `targetLanguage` | string | Yes | Target spoken and on-screen language for the recreated video. |  |
| `productInfo` | string | No | Concise product information used to guide the recreation. Maximum 2500 characters. |  |
| `prompt` | string | No | Optional creative direction prompt. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "refVideoUrl",
    "mediaKind": "video",
    "acceptedContentTypes": [
      "video/mp4",
      "video/quicktime"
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
    "fieldName": "refImageList",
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
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ai-video-reclone.json request.json
python3 examples/python/run.py ai-video-reclone request.json --dry-run
node examples/javascript/run.mjs ai-video-reclone request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-video-reclone --task TASK_ID --dry-run
```

### Published request example

```json
{
  "refVideoUrl": "https://example.com/reference-video.mp4",
  "refImageList": [
    "https://example.com/product.jpg"
  ],
  "videoType": "seedance-2-0-fast",
  "videoTime": 10,
  "resolution": "720p",
  "aspectRatio": "9:16",
  "saleCountry": "US",
  "targetLanguage": "English",
  "productInfo": "Slim shockproof phone case with a clear finish.",
  "prompt": "highlight the slim protective design"
}
```

## Response

[Complete response definition](../../schemas/ai-video-reclone.response.json) · [Response example](../../examples/responses/ai-video-reclone.json)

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
