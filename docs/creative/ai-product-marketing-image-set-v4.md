# AI Product Marketing Image Set API v4

Generate product marketing image sets.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-product-marketing-image-set-v4?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_product_marketing_image_set_v4`

`POST https://api.nexscope.ai/creative/aiProductMarketingImageSetV4`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiProductMarketingImageSetV4/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-product-marketing-image-set-v4.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageList` | array | Yes | Public product image URLs. Provide no more than 5 JPG, JPEG, PNG, or WEBP images; each image must be at most 10 MB and between 800 and 4096 pixels. | {"minItems": 1, "maxItems": 5} |
| `provider` | string | No | Image model. Defaults to BANANA_2. Supported values: BANANA_3, GPT_2_6_IMAGE, GPT_2_6_F_IMAGE, SEEDREAM5_5, MINIMAX_H3_IMAGE, MINIMAX_H3_IMAGE_FAST, BANANA_2, BANANA_2_LITE, BANANA_PRO, WAN2_7, SEEDREAM5_PRO, GPT_2_IMAGE. |  |
| `sellerPoint` | string | No | Product selling points, up to 2500 characters. Required when isExtractPrePoint is false. | {"maxLength": 2500, "requiredWhen": {"isExtractPrePoint": [false]}} |
| `isExtractPrePoint` | boolean | No | Whether to automatically extract selling points. Defaults to false. When false, sellerPoint is required. |  |
| `resolution` | string | No | Target resolution supported by the selected provider. |  |
| `aspectRatio` | string | No | Target aspect ratio supported by the selected provider. |  |
| `noText` | boolean | No | Whether generated images should avoid text. |  |
| `brandKey` | string | No | Optional brand information serialized as a JSON string. Supported keys: brandColor, fontStyle, salesRegion, language, platform, customSettings. |  |
| `quality` | string | No | GPT Image quality only. Supported values: low, medium, high, xhigh, or max (GPT Image 2 supports low, medium, or high). |  |
| `sensitiveLibraryId` | integer | No | Optional sensitive-word library ID used to screen generated copy. |  |
| `replaceLibraryId` | integer | No | Optional replacement-word library ID used to rewrite generated copy. |  |
| `aPlusNum` | integer | No | Number of standard A+ images, from 0 to 12. Defaults to 0. |  |
| `aPlusProNum` | integer | No | Number of premium A+ images, from 0 to 12. Defaults to 0. |  |
| `aPlusHasPhone` | boolean | No | Whether A+ output includes phone display layouts. |  |
| `aPlusAspectRatio` | string | No | Premium A+ aspect ratio. Supported values: 16:9, 9:16, 1:1, 1:3.7. |  |
| `sellerTypeNum` | integer | No | Number of selling-point images, from 0 to 12. Defaults to 0. |  |
| `sceneTypeNum` | integer | No | Number of scene images, from 0 to 12. Defaults to 0. |  |
| `closeUpTypeNum` | integer | No | Number of close-up images, from 0 to 12. Defaults to 0. |  |
| `closeUpWhiteTypeNum` | integer | No | Number of white-background close-up images, from 0 to 12. Defaults to 0. |  |
| `whiteBgTypeNum` | integer | No | Number of white-background images, from 0 to 12. Defaults to 0. |  |
| `aPlusStyles` | array | No | Optional A+ style entries. Each item may contain a saved style id or a custom prompt. |  |
| `pointStyles` | array | No | Optional selling-point style entries. Each item may contain a saved style id or a custom prompt. |  |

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
    "maxFiles": 5,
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
cp payloads/ai-product-marketing-image-set-v4.json request.json
python3 examples/python/run.py ai-product-marketing-image-set-v4 request.json --dry-run
node examples/javascript/run.mjs ai-product-marketing-image-set-v4 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-product-marketing-image-set-v4 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageList": [
    "https://example.com/product.jpg"
  ],
  "provider": "BANANA_2",
  "sellerPoint": "Shockproof, slim, clear phone case",
  "isExtractPrePoint": false,
  "resolution": "2K",
  "aspectRatio": "1:1",
  "noText": false,
  "brandKey": "{\"brandColor\":\"#0775FA\",\"fontStyle\":\"sans serif\",\"salesRegion\":\"North America\",\"language\":\"English\",\"platform\":\"Amazon\"}",
  "quality": "medium",
  "sensitiveLibraryId": 1001,
  "replaceLibraryId": 1002,
  "aPlusNum": 0,
  "aPlusProNum": 0,
  "aPlusHasPhone": false,
  "aPlusAspectRatio": "1:1",
  "sellerTypeNum": 0,
  "sceneTypeNum": 0,
  "closeUpTypeNum": 0,
  "closeUpWhiteTypeNum": 0,
  "whiteBgTypeNum": 0,
  "aPlusStyles": [
    {
      "id": 1
    },
    {
      "prompt": "clean premium layout"
    }
  ],
  "pointStyles": [
    {
      "id": 2
    },
    {
      "prompt": "minimal feature callouts"
    }
  ]
}
```

## Response

[Complete response definition](../../schemas/ai-product-marketing-image-set-v4.response.json) · [Response example](../../examples/responses/ai-product-marketing-image-set-v4.json)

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
