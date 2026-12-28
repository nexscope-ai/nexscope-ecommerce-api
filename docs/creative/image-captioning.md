# Image Captioning API

Create an image prompt extraction task and return the completed result.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/image-captioning?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_image_captioning`

`POST https://api.nexscope.ai/image/captioning`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/image/captioning/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/image-captioning.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `type` | integer | Yes | Analysis type. Supported values: 5 (similar-image prompt), 13 (scene prompt), 30 (image-to-video analysis), 69 (apparel selling points), 71 (product selling points), 73 (sales-video script), 89 (video-reclone prompt). |  |
| `imageUrlList` | array | Yes | Public image URLs used for analysis. Provide no more than 6 images for modes that accept multiple images. | {"minItems": 1, "maxItems": 6} |
| `keyword` | string | No | Optional keyword context. |  |
| `provider` | string | No | Analysis provider. Supported values: API_PRE_POINT (default), API_LAYOUT_DESC. |  |
| `refVideoUrl` | string | No | Reference video URL. Required when type is 89. | {"requiredWhen": {"type": [89]}} |
| `saleCountry` | string | No | Target sale country code. |  |
| `targetLanguage` | string | No | Target language for generated text. Used by video-reclone analysis. |  |
| `duration` | integer | No | Target duration in seconds. Used by video-reclone analysis. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrlList",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 6,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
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
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/image-captioning.json request.json
python3 examples/python/run.py image-captioning request.json --dry-run
node examples/javascript/run.mjs image-captioning request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py image-captioning --task TASK_ID --dry-run
```

### Published request example

```json
{
  "type": 71,
  "imageUrlList": [
    "https://example.com/product.jpg"
  ],
  "keyword": "phone case",
  "provider": "API_PRE_POINT"
}
```

## Response

[Complete response definition](../../schemas/image-captioning.response.json) · [Response example](../../examples/responses/image-captioning.json)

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
