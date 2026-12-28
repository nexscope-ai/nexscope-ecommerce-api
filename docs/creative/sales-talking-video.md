# Sales Talking Video API

Generate a talking sales video.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/sales-talking-video?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_sales_talking_video`

`POST https://api.nexscope.ai/creative/salesTalkingVideo`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/salesTalkingVideo/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/sales-talking-video.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `prompt` | string | Yes | Sales script or creative prompt. |  |
| `imageList` | array | Yes | Public product image URLs. Provide up to 50 images for HappyWan, up to 30 images for Seedance 2.5, or up to 9 images for the other supported models. | {"maxItems": 50, "maxItemsBy": {"videoType": {"seedance-2-5": 30, "seedance-2-0-mini": 9, "seedance-2-0-fast": 9, "happyhorse-v2": 9, "happywan": 50, "seedance-2-0": 9}}, "minItems": 1} |
| `videoType` | string | Yes | Video model. Supported values: seedance-2-0, seedance-2-0-fast, seedance-2-0-mini, seedance-2-5, happyhorse-v2, or happywan. | {"allowedValues": ["seedance-2-0", "seedance-2-0-fast", "seedance-2-0-mini", "seedance-2-5", "happyhorse-v2", "happywan"]} |
| `videoTime` | integer | No | Target duration in seconds. Seedance 2.0, Fast, Mini, and HappyHorse V2 support 5, 10, or 15; Seedance 2.5 also supports 30; HappyWan supports 5, 10, 15, 20, 25, 30, 35, 40, or 45. | {"allowedValues": [5, 10, 15, 20, 25, 30, 35, 40, 45], "allowedValuesBy": {"videoType": {"seedance-2-5": [5, 10, 15, 30], "seedance-2-0-mini": [5, 10, 15], "seedance-2-0-fast": [5, 10, 15], "happyhorse-v2": [5, 10, 15], "happywan": [5, 10, 15, 20, 25, 30, 35, 40, 45], "seedance-2-0": [5, 10, 15]}}} |
| `aspectRatio` | string | No | Target aspect ratio: 16:9, 9:16, 1:1, 4:3, 3:4, or 21:9. | {"allowedValues": ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]} |
| `isPro` | boolean | No | Enable Pro mode for any Seedance model. HappyHorse V2 and HappyWan do not support Pro mode. When enabled without resolution, the default is 720p. | {"forbiddenWhen": {"videoType": ["happyhorse-v2", "happywan"]}} |
| `resolution` | string | No | Target resolution. Seedance 2.0, Seedance 2.5, and HappyWan support 480p, 720p, or 1080p; Seedance Fast and Mini support 480p or 720p; HappyHorse V2 supports 720p or 1080p. | {"allowedValues": ["480p", "720p", "1080p"], "allowedValuesBy": {"videoType": {"seedance-2-5": ["480p", "720p", "1080p"], "seedance-2-0-mini": ["480p", "720p"], "seedance-2-0-fast": ["480p", "720p"], "happyhorse-v2": ["720p", "1080p"], "happywan": ["480p", "720p", "1080p"], "seedance-2-0": ["480p", "720p", "1080p"]}}} |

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
    "maxFiles": 50,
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
cp payloads/sales-talking-video.json request.json
python3 examples/python/run.py sales-talking-video request.json --dry-run
node examples/javascript/run.mjs sales-talking-video request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py sales-talking-video --task TASK_ID --dry-run
```

### Published request example

```json
{
  "prompt": "Introduce this shockproof phone case in an upbeat tone.",
  "imageList": [
    "https://example.com/product.jpg"
  ],
  "videoType": "seedance-2-0-fast",
  "videoTime": 10,
  "aspectRatio": "9:16",
  "isPro": false,
  "resolution": "720p"
}
```

## Response

[Complete response definition](../../schemas/sales-talking-video.response.json) · [Response example](../../examples/responses/sales-talking-video.json)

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
