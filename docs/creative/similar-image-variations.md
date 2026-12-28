# Similar Image Variations API

Create similar image variations.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/similar-image-variations?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_similar_image_variations`

`POST https://api.nexscope.ai/creative/similarImageVariations`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/similarImageVariations/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/similar-image-variations.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of a JPG, PNG, or WEBP reference image up to 10 MB and at most 4096 pixels in both width and height. |  |
| `prompt` | string | No | Optional prompt for the desired variation, up to 600 characters. |  |
| `weight` | integer | No | Reference image weight from 0 to 2. Defaults to 2. |  |
| `width` | integer | No | Desired output width in pixels, from 384 to 4096. | {"requiredWhenPresent": ["height"], "minimum": 384, "maximum": 4096} |
| `height` | integer | No | Desired output height in pixels, from 384 to 4096. | {"requiredWhenPresent": ["width"], "minimum": 384, "maximum": 4096} |
| `scale` | string | No | Optional aspect ratio. Provide scale or both width and height. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 4. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "scale",
      "width"
    ],
    "message": "Provide scale or both width and height to define the output shape."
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
    "maxFileSizeBytes": "10485760",
    "maxFiles": 1,
    "minWidthPixels": null,
    "maxWidthPixels": 4096,
    "minHeightPixels": null,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/similar-image-variations.json request.json
python3 examples/python/run.py similar-image-variations request.json --dry-run
node examples/javascript/run.mjs similar-image-variations request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py similar-image-variations --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "prompt": "same product, brighter background",
  "weight": 2,
  "width": 1024,
  "height": 1024,
  "outputNum": 4
}
```

## Response

[Complete response definition](../../schemas/similar-image-variations.response.json) · [Response example](../../examples/responses/similar-image-variations.json)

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
