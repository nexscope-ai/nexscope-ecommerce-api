# One-Click Image Recoloring API v2

Change product colors in an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/one-click-image-recoloring-v2?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_one_click_image_recoloring_v2`

`POST https://api.nexscope.ai/creative/oneClickImageRecoloringV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/oneClickImageRecoloringV2/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/one-click-image-recoloring-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the product image. The image must be between 300 and 4096 pixels in both width and height. |  |
| `colors` | array | No | Target colors, from 1 to 25 entries. Each value must use full HEX (#RRGGBB), HSB (hsb(H, S%, B%)), or RGB (rgb(R, G, B)) format. Provide colors or refImageUrls, but not both. | {"maxItems": 25, "conflictsWith": ["refImageUrls"], "minItems": 1} |
| `refImageUrls` | array | No | Reference image URLs for reference-image recoloring, from 1 to 25 entries. Provide refImageUrls or colors, but not both. | {"maxItems": 25, "conflictsWith": ["colors"], "minItems": 1} |
| `colorSubject` | string | Yes | Subject to recolor. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "colors",
      "refImageUrls"
    ],
    "message": "Provide either colors or refImageUrls to define the target color."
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
    "minWidthPixels": 300,
    "maxWidthPixels": 4096,
    "minHeightPixels": 300,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "colors",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 25,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  },
  {
    "fieldName": "refImageUrls",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 25,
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
cp payloads/one-click-image-recoloring-v2.json request.json
python3 examples/python/run.py one-click-image-recoloring-v2 request.json --dry-run
node examples/javascript/run.mjs one-click-image-recoloring-v2 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py one-click-image-recoloring-v2 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "colors": [
    "#000000",
    "#FFFFFF"
  ],
  "colorSubject": "phone case"
}
```

## Response

[Complete response definition](../../schemas/one-click-image-recoloring-v2.response.json) · [Response example](../../examples/responses/one-click-image-recoloring-v2.json)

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
