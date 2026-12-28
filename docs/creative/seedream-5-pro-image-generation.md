# Seedream 5 Pro Image Generation

Generate ecommerce images with the SEEDREAM5_PRO model.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seedream-5-pro-image-generation?view=api&co-from=github-ecommerce-api)

Category: Image Generation Models · Creative API

## Endpoint

MCP tool: `nexscope_seedream_5_pro_image_generation`

`POST https://api.nexscope.ai/creative/seedream5ProImageGeneration`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/seedream5ProImageGeneration/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/seedream-5-pro-image-generation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrls` | array | No | Optional public reference image URLs. Omit this field for text-to-image generation, or provide references for image-to-image generation. When supplied, provide 1 to 10 JPG, PNG, or WEBP images; each image must not exceed 20 MB. | {"minItems": 0, "maxItems": 10} |
| `prompt` | string | Yes | Generation prompt describing the target image, scene, composition, style, and constraints. Maximum 5000 characters. | {"maxLength": 5000} |
| `outputNum` | integer | No | Number of images to generate. Valid range: 1 to 10; defaults to 1. | {"minimum": 1, "maximum": 10} |
| `resolution` | string | No | Output resolution. Supported values: 1K or 2K; defaults to 1K. | {"allowedValues": ["1K", "2K"]} |
| `aspectRatio` | string | No | Output aspect ratio. Supported values: 1:1, 3:4, 4:3, 9:16, 16:9, 3:2, 2:3, 21:9. | {"allowedValues": ["1:1", "3:4", "4:3", "9:16", "16:9", "3:2", "2:3", "21:9"]} |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrls",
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
cp payloads/seedream-5-pro-image-generation.json request.json
python3 examples/python/run.py seedream-5-pro-image-generation request.json --dry-run
node examples/javascript/run.mjs seedream-5-pro-image-generation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py seedream-5-pro-image-generation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrls": [],
  "prompt": "Keep the product consistent and generate a clean white-background ecommerce hero image.",
  "outputNum": 1,
  "resolution": "1K",
  "aspectRatio": "1:1"
}
```

## Response

[Complete response definition](../../schemas/seedream-5-pro-image-generation.response.json) · [Response example](../../examples/responses/seedream-5-pro-image-generation.json)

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
