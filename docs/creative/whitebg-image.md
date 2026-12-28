# White Background Product Image API

Generate a square white-background product image from reference photos.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/whitebg-image?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_whitebg_image`

`POST https://api.nexscope.ai/creative/whitebgImage`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/whitebgImage/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/whitebg-image.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageList` | array | Yes | Public reference image URLs of the same product. Provide up to 2 JPG, JPEG, PNG, or WEBP images; each image must be at most 10 MB and between 800 and 4096 pixels. | {"minItems": 1, "maxItems": 2} |
| `prompt` | string | Yes | Describe one target supported by the references, up to 350 characters. Output is fixed to one 1:1 image. | {"maxLength": 350} |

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
    "maxFileSizeBytes": "10485760",
    "maxFiles": 2,
    "minWidthPixels": 800,
    "maxWidthPixels": 4096,
    "minHeightPixels": 800,
    "maxHeightPixels": 4096,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/whitebg-image.json request.json
python3 examples/python/run.py whitebg-image request.json --dry-run
node examples/javascript/run.mjs whitebg-image request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py whitebg-image --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageList": [
    "https://example.com/product.jpg"
  ],
  "prompt": "Show the complete product from the supplied front view."
}
```

## Response

[Complete response definition](../../schemas/whitebg-image.response.json) · [Response example](../../examples/responses/whitebg-image.json)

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
