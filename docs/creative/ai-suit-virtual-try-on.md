# AI Suit Virtual Try-On API

Generate try-on images for one-piece outfits.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-suit-virtual-try-on?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_suit_virtual_try_on`

`POST https://api.nexscope.ai/creative/aiSuitVirtualTryOn`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiSuitVirtualTryOn/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-suit-virtual-try-on.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `suitOriginUrl` | string | Yes | Public URL of the original one-piece garment image. The image must be up to 20 MB and between 385 and 4096 pixels in both width and height. |  |
| `modelImageUrl` | string | Yes | Public URL of the model image. |  |
| `suitImageUrl` | string | No | Optional processed suit mask or crop URL. |  |
| `modelMaskImageUrl` | string | No | Optional mask URL for the model body area. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 1. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "suitOriginUrl",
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
    "fieldName": "suitImageUrl",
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
cp payloads/ai-suit-virtual-try-on.json request.json
python3 examples/python/run.py ai-suit-virtual-try-on request.json --dry-run
node examples/javascript/run.mjs ai-suit-virtual-try-on request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-suit-virtual-try-on --task TASK_ID --dry-run
```

### Published request example

```json
{
  "suitOriginUrl": "https://example.com/suit.jpg",
  "modelImageUrl": "https://example.com/model-reference.jpg",
  "suitImageUrl": "https://example.com/suit-mask.png",
  "modelMaskImageUrl": "https://example.com/mask.png",
  "outputNum": 1
}
```

## Response

[Complete response definition](../../schemas/ai-suit-virtual-try-on.response.json) · [Response example](../../examples/responses/ai-suit-virtual-try-on.json)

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
