# AI Clothes Changer API for Tops & Bottoms

Generate try-on images for separate upper and lower garments.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-clothes-changer-for-tops-bottoms?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_clothes_changer_for_tops_bottoms`

`POST https://api.nexscope.ai/creative/aiClothesChangerForTopsBottoms`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiClothesChangerForTopsBottoms/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-clothes-changer-for-tops-bottoms.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `modelImageUrl` | string | Yes | Public URL of the model image. |  |
| `upperOriginUrl` | string | No | Public URL of the original upper garment image. The image must be up to 20 MB and between 385 and 4096 pixels in both width and height. |  |
| `downOriginUrl` | string | No | Public URL of the original lower garment image. The image must be up to 20 MB and between 385 and 4096 pixels in both width and height. |  |
| `upperImageUrl` | string | No | Optional processed upper garment mask or crop URL. |  |
| `downImageUrl` | string | No | Optional processed lower garment mask or crop URL. |  |
| `modelMaskImageUrl` | string | No | Optional mask URL for the model body area. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "upperOriginUrl",
      "downOriginUrl"
    ],
    "message": "Provide at least one garment origin URL: upperOriginUrl or downOriginUrl."
  }
]
```

### Asset upload constraints

```json
[
  {
    "fieldName": "modelImageUrl",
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
    "fieldName": "upperOriginUrl",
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
    "fieldName": "downOriginUrl",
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
    "fieldName": "upperImageUrl",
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
    "fieldName": "downImageUrl",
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
    "fieldName": "modelMaskImageUrl",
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
cp payloads/ai-clothes-changer-for-tops-bottoms.json request.json
python3 examples/python/run.py ai-clothes-changer-for-tops-bottoms request.json --dry-run
node examples/javascript/run.mjs ai-clothes-changer-for-tops-bottoms request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-clothes-changer-for-tops-bottoms --task TASK_ID --dry-run
```

### Published request example

```json
{
  "modelImageUrl": "https://example.com/model-reference.jpg",
  "upperOriginUrl": "https://example.com/top.jpg",
  "downOriginUrl": "https://example.com/bottom.jpg",
  "upperImageUrl": "https://example.com/top-mask.png",
  "downImageUrl": "https://example.com/bottom-mask.png",
  "modelMaskImageUrl": "https://example.com/mask.png",
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-clothes-changer-for-tops-bottoms.response.json) · [Response example](../../examples/responses/ai-clothes-changer-for-tops-bottoms.json)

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
