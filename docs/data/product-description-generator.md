# Product Description Generator API

Create or query asynchronous product-description generation tasks.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/product-description-generator?view=api&co-from=github-ecommerce-api)

Category: AI Content Generation · Data API

## Endpoint

MCP tool: `nexscope_product_description_generator`

`POST https://api.nexscope.ai/product/descriptionGenerator`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/product-description-generator.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | No | create (default) or query. | {"allowedValues": ["create", "query"]} |
| `prompt` | string | No | Product-copy generation instruction; required by create. | {"maxLength": 100000, "requiredWhen": {"operation": ["create"]}} |
| `imageUrls` | array | No | Media URLs used as context. Pass an empty array for text-only generation; use up to 10 images or typically one video. | {"maxItems": 10} |
| `thinkingLevel` | string | No | Reasoning level required by create. GEM_3_1_PRO does not support minimal. | {"allowedValuesBy": {"model": {"GEM_3_1_PRO": ["low", "medium", "high"], "GEM_3_FLASH": ["minimal", "low", "medium", "high"]}}, "allowedValues": ["minimal", "low", "medium", "high"], "requiredWhen": {"operation": ["create"]}} |
| `model` | string | No | Text-generation model. GEM_3_FLASH is the default. | {"allowedValues": ["GEM_3_FLASH", "GEM_3_1_PRO"]} |
| `memberId` | string | No | Optional provider member identifier used by create and query. |  |
| `taskId` | string | No | Provider task ID returned by create; required by operation=query. | {"requiredWhen": {"operation": ["query"]}} |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrls",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp",
      "video/mp4",
      "video/quicktime"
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
cp payloads/product-description-generator.json request.json
python3 examples/python/run.py product-description-generator request.json --dry-run
node examples/javascript/run.mjs product-description-generator request.json --dry-run
```

### Published request example

```json
{
  "imageUrls": [],
  "prompt": "Write a product description for a wireless speaker.",
  "model": "GEM_3_FLASH",
  "thinkingLevel": "minimal",
  "operation": "create"
}
```

## Response

[Complete response definition](../../schemas/product-description-generator.response.json) · [Response example](../../examples/responses/product-description-generator.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "taskId": "123456789",
    "status": "PROCESSING",
    "content": "Example product description.",
    "promptTokens": 120,
    "completionTokens": 350,
    "totalTokens": 470,
    "costToken": 1
  },
  "code": 0,
  "msg": "Generation failed.",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
