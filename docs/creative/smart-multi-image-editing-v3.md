# Smart Multi-Image Editing API v3

Fuse multiple images with an instruction prompt.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/smart-multi-image-editing-v3?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_smart_multi_image_editing_v3`

`POST https://api.nexscope.ai/creative/smartMultiImageEditingV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/smartMultiImageEditingV3/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/smart-multi-image-editing-v3.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageList` | array | Yes | Public image URLs to combine or reference. Provide no more than 6 JPG, JPEG, PNG, or WEBP images; each image must be at most 10 MB and between 800 and 4096 pixels. | {"minItems": 1, "maxItems": 6} |
| `provider` | string | Yes | Image model. Supported values: BANANA_3, GPT_2_6_IMAGE, GPT_2_6_F_IMAGE, SEEDREAM5_5, MINIMAX_H3_IMAGE, MINIMAX_H3_IMAGE_FAST, BANANA, BANANA_2, BANANA_PRO, WAN2_7, QWEN_IMAGE_3_PRO, SEEDREAM5, GPT_2_IMAGE, or AIDRAW_EDIT. | {"allowedValues": ["BANANA_3", "GPT_2_6_IMAGE", "GPT_2_6_F_IMAGE", "SEEDREAM5_5", "MINIMAX_H3_IMAGE", "MINIMAX_H3_IMAGE_FAST", "BANANA", "BANANA_2", "BANANA_PRO", "WAN2_7", "QWEN_IMAGE_3_PRO", "SEEDREAM5", "GPT_2_IMAGE", "AIDRAW_EDIT"]} |
| `prompt` | string | No | Optional fusion instruction, up to 600 characters. |  |
| `outputNum` | integer | No | Number of images to generate. Defaults to 1. |  |
| `resolution` | string | No | Target resolution preset. |  |
| `aspectRatio` | string | No | Target aspect ratio. |  |
| `supplyType` | string | No | Generation route. Supported values: eco or stable. Defaults to stable. |  |
| `needOptimize` | boolean | No | Whether the prompt should be optimized upstream. |  |
| `template` | string | No | Optional fusion template. Supported values: outfit-fusion, outfit-try-on. |  |
| `quality` | string | No | GPT Image quality only. Supported values: low, medium, high, xhigh, or max (GPT Image 2 supports low, medium, or high). Defaults to medium. |  |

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
    "maxFiles": 6,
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
cp payloads/smart-multi-image-editing-v3.json request.json
python3 examples/python/run.py smart-multi-image-editing-v3 request.json --dry-run
node examples/javascript/run.mjs smart-multi-image-editing-v3 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py smart-multi-image-editing-v3 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageList": [
    "https://example.com/product.jpg",
    "https://example.com/model-reference.jpg"
  ],
  "provider": "BANANA_PRO",
  "prompt": "combine the product with the model in a clean studio scene",
  "outputNum": 1,
  "resolution": "1K",
  "aspectRatio": "1:1",
  "supplyType": "stable",
  "needOptimize": true,
  "template": "outfit-fusion",
  "quality": "medium"
}
```

## Response

[Complete response definition](../../schemas/smart-multi-image-editing-v3.response.json) · [Response example](../../examples/responses/smart-multi-image-editing-v3.json)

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
