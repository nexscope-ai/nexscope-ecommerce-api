# AI Apparel Image Set & Photography API v3

Generate apparel marketing image sets.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-apparel-image-set-photography-v3?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_apparel_image_set_photography_v3`

`POST https://api.nexscope.ai/creative/aiApparelImageSetPhotographyV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiApparelImageSetPhotographyV3/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-apparel-image-set-photography-v3.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageList` | array | Yes | Public apparel image URLs. Provide no more than 5 JPG, JPEG, PNG, or WEBP images; each image must be at most 10 MB and between 384 and 4096 pixels. | {"minItems": 1, "maxItems": 5} |
| `provider` | string | No | Image model. Defaults to BANANA_2. Supported values: BANANA_3, GPT_2_6_IMAGE, GPT_2_6_F_IMAGE, SEEDREAM5_5, MINIMAX_H3_IMAGE, MINIMAX_H3_IMAGE_FAST, BANANA_2, BANANA_2_LITE, BANANA_PRO, WAN2_7, SEEDREAM5_PRO, GPT_2_IMAGE. |  |
| `sellerPoint` | string | No | Product selling points, up to 2500 characters. Required when isExtractPrePoint is false. | {"maxLength": 2500, "requiredWhen": {"isExtractPrePoint": [false]}} |
| `isExtractPrePoint` | boolean | No | Whether to automatically extract selling points. Defaults to false. When false, sellerPoint is required. |  |
| `resolution` | string | No | Target resolution supported by the selected provider. |  |
| `aspectRatio` | string | No | Target aspect ratio. |  |
| `noText` | boolean | No | Whether generated images should avoid text. |  |
| `brandKey` | string | No | Optional brand information serialized as a JSON string. Supported keys: brandColor, fontStyle, salesRegion, language, platform, customSettings. |  |
| `quality` | string | No | GPT Image quality only. Supported values: low, medium, high, xhigh, or max (GPT Image 2 supports low, medium, or high). |  |
| `sensitiveLibraryId` | integer | No | Optional sensitive-word library ID used to screen generated copy. |  |
| `replaceLibraryId` | integer | No | Optional replacement-word library ID used to rewrite generated copy. |  |
| `modelImageUrl` | string | No | Optional model reference image URL. |  |
| `sceneImageUrl` | string | No | Optional scene reference image URL. |  |
| `isExactScene` | boolean | No | Whether to match the provided scene closely. Defaults to true. |  |
| `modelAndSceneInfo` | string | No | Model and scene information serialized as a JSON string or concise structured text. |  |
| `aPlusNum` | integer | No | Number of standard A+ images, from 0 to 12. Defaults to 0. |  |
| `aPlusProNum` | integer | No | Number of premium A+ images, from 0 to 12. Defaults to 0. |  |
| `aPlusHasPhone` | boolean | No | Whether A+ output includes phone display layouts. |  |
| `aPlusAspectRatio` | string | No | A+ output aspect ratio. Supported values: 16:9, 9:16, 1:1, 1:3.7. |  |
| `modelTypeNum` | integer | No | Number of model images, from 0 to 12. Defaults to 0. |  |
| `insTypeNum` | integer | No | Number of social-style images, from 0 to 12. Defaults to 0. |  |
| `sellerTypeNum` | integer | No | Number of selling-point images, from 0 to 12. Defaults to 0. |  |
| `sizeTypeNum` | integer | No | Number of size-information images, from 0 to 12. Defaults to 0. |  |
| `whiteTypeNum` | integer | No | Number of white-background images, from 0 to 12. Defaults to 0. |  |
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
    "minWidthPixels": 384,
    "maxWidthPixels": 4096,
    "minHeightPixels": 384,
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
    "fieldName": "sceneImageUrl",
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
cp payloads/ai-apparel-image-set-photography-v3.json request.json
python3 examples/python/run.py ai-apparel-image-set-photography-v3 request.json --dry-run
node examples/javascript/run.mjs ai-apparel-image-set-photography-v3 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-apparel-image-set-photography-v3 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageList": [
    "https://example.com/product.jpg"
  ],
  "provider": "BANANA_2",
  "sellerPoint": "Lightweight breathable summer dress",
  "isExtractPrePoint": false,
  "resolution": "2K",
  "aspectRatio": "1:1",
  "noText": false,
  "brandKey": "{\"brandColor\":\"#0775FA\",\"fontStyle\":\"sans serif\",\"salesRegion\":\"North America\",\"language\":\"English\",\"platform\":\"Amazon\"}",
  "quality": "medium",
  "sensitiveLibraryId": 1001,
  "replaceLibraryId": 1002,
  "modelImageUrl": "https://example.com/model-reference.jpg",
  "sceneImageUrl": "https://example.com/scene.jpg",
  "isExactScene": true,
  "modelAndSceneInfo": "{\"model\":\"female adult\",\"scene\":\"studio\"}",
  "aPlusNum": 0,
  "aPlusProNum": 0,
  "aPlusHasPhone": false,
  "aPlusAspectRatio": "1:1",
  "modelTypeNum": 0,
  "insTypeNum": 0,
  "sellerTypeNum": 0,
  "sizeTypeNum": 0,
  "whiteTypeNum": 0,
  "aPlusStyles": [
    {
      "id": 1
    },
    {
      "prompt": "clean editorial layout"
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

[Complete response definition](../../schemas/ai-apparel-image-set-photography-v3.response.json) · [Response example](../../examples/responses/ai-apparel-image-set-photography-v3.json)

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
