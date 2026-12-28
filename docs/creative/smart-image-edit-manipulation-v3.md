# Smart Image Edit & Manipulation API v3

Edit an image using an instruction prompt.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/smart-image-edit-manipulation-v3?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_smart_image_edit_manipulation_v3`

`POST https://api.nexscope.ai/creative/smartImageEditManipulationV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/smartImageEditManipulationV3/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/smart-image-edit-manipulation-v3.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the image to edit. The image must be between 300 and 4096 pixels in both width and height, and its width-to-height ratio must be between 0.4 and 2.5. |  |
| `prompt` | string | Yes | Editing instruction. |  |
| `provider` | string | Yes | Image model. Supported values: BANANA_3, GPT_2_6_IMAGE, GPT_2_6_F_IMAGE, SEEDREAM5_5, MINIMAX_H3_IMAGE, MINIMAX_H3_IMAGE_FAST, BANANA, BANANA_2, BANANA_PRO, WAN2_7, QWEN_IMAGE_3_PRO, SEEDREAM5, GPT_2_IMAGE, or AIDRAW_EDIT. | {"allowedValues": ["BANANA_3", "GPT_2_6_IMAGE", "GPT_2_6_F_IMAGE", "SEEDREAM5_5", "MINIMAX_H3_IMAGE", "MINIMAX_H3_IMAGE_FAST", "BANANA", "BANANA_2", "BANANA_PRO", "WAN2_7", "QWEN_IMAGE_3_PRO", "SEEDREAM5", "GPT_2_IMAGE", "AIDRAW_EDIT"]} |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. |  |
| `resolution` | string | No | Target resolution preset. |  |
| `aspectRatio` | string | No | Target aspect ratio. |  |
| `supplyType` | string | No | Generation route. Supported values: eco or stable. Defaults to stable. |  |
| `needOptimize` | boolean | No | Whether the prompt should be optimized upstream. |  |
| `template` | string | No | Optional Nexscope editing template. Supported values: white-background, product-main-image-retouching, scene-generation, poster-design, add-person-or-object, change-animal, flat-lay-apparel, 3d-apparel, mannequin-to-model, cartoon-illustration, body-reshape, change-style, remove-element, remove-text, remove-watermark, add-watermark. |  |
| `source` | string | No | Optional traffic or product source code. |  |
| `quality` | string | No | GPT Image quality only. Supported values: low, medium, high, xhigh, or max (GPT Image 2 supports low, medium, or high). Defaults to medium. |  |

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
    "minAspectRatio": 0.4,
    "maxAspectRatio": 2.5
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/smart-image-edit-manipulation-v3.json request.json
python3 examples/python/run.py smart-image-edit-manipulation-v3 request.json --dry-run
node examples/javascript/run.mjs smart-image-edit-manipulation-v3 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py smart-image-edit-manipulation-v3 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "prompt": "make the background pure white and keep the product unchanged",
  "provider": "BANANA_PRO",
  "outputNum": 1,
  "resolution": "1K",
  "aspectRatio": "1:1",
  "supplyType": "stable",
  "needOptimize": true,
  "template": "white-background",
  "source": "api",
  "quality": "medium"
}
```

## Response

[Complete response definition](../../schemas/smart-image-edit-manipulation-v3.response.json) · [Response example](../../examples/responses/smart-image-edit-manipulation-v3.json)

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
