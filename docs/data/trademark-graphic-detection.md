# Nexscope Trademark Graphic Detection API

Detect graphic trademarks in product images by comparing against registered trademark databases across 15 major trademark offices using YOLO-based object detection and visual similarity. Triggered when users mention graphic trademark detection, logo infringement check, trademark similarity analysis, image trademark risk assessment, product image trademark screening, or logo detection. Even if the user does not explicitly say "trademark detection," this skill should be triggered whenever the need involves comparing a product image against registered graphic trademarks or assessing trademark infringement risk.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/trademark-graphic-detection?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_trademark_graphic_detection`

`POST https://api.nexscope.ai/tools/trademarkGraphicDetection`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/trademark-graphic-detection.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. | {"maxLength": 1000, "minLength": 1} |
| `topNumber` | integer | Yes | Returns the maximum number of YOLO coordinates, ranging from 1-100; the actual number returned may be less than the number of parameters passed | {"minimum": 1, "maximum": 100} |
| `productTitle` | string | No | Product title, used for context-aware detection, max 1000 characters | {"maxLength": 1000} |
| `trademarkName` | string | No | Possible graphic logo names, used to narrow the search scope, maximum 1000 characters | {"maxLength": 1000} |
| `regions` | string | No | Country/region codes to be detected, separate with commas if multiple. If not transmitted, all countries will be detected by default. Optional values: `US`, `WO`, `ES`, `GB`, `DE`, `IT`, `CA`, `MX`, `EM`, `AU`, `FR`, `JP`, `TR`, `BX`, `CN` | {"maxLength": 1000} |
| `enableLocalizing` | boolean | No | Whether to enable image cutting |  |
| `enableRadar` | boolean | No | Whether to enable radar monitoring |  |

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
cp payloads/trademark-graphic-detection.json request.json
python3 examples/python/run.py trademark-graphic-detection request.json --dry-run
node examples/javascript/run.mjs trademark-graphic-detection request.json --dry-run
```

### Published request example

```json
{
  "regions": "US",
  "imageUrl": "https://m.media-amazon.com/images/I/719mRAn2VrL._AC_SL1500_.jpg",
  "topNumber": 10,
  "enableLocalizing": false,
  "enableRadar": false
}
```

## Response

[Complete response definition](../../schemas/trademark-graphic-detection.response.json) · [Response example](../../examples/responses/trademark-graphic-detection.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "boundingBoxCount": 1,
    "total": 1,
    "data": [
      {
        "image": "https://example.com/image.jpg",
        "niceClass": [],
        "similarity": 1,
        "registrationDate": "2026-01-01",
        "bid": "example-id",
        "applicationDate": "2026-01-01"
      }
    ],
    "detectId": "example-id",
    "columns": [],
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
