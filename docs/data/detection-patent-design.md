# Nexscope Detection Patent Design API

Detect design patent infringement risks by comparing a product image against a global design patent database across 25+ jurisdictions. Triggered when users mention design patent detection, patent infringement check, patent risk analysis, TRO case lookup, design patent search, product design patent screen, or visual patent similarity. Even if the user does not explicitly say "design patent," this skill should be triggered whenever the need involves checking whether a product image may infringe existing design patents.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/detection-patent-design?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_detection_patent_design`

`POST https://api.nexscope.ai/tools/detectionPatentDesign`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/detection-patent-design.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. | {"maxLength": 1000, "minLength": 1} |
| `queryMode` | string | Yes | Image search mode. Use physical photos, line drawings or hybrid retrieval. | {"minLength": 1, "maxLength": 1000, "allowedValues": ["physical", "line", "hybrid"]} |
| `topNumber` | integer | Yes | Number of recalled patents, maximum 100 | {"maximum": 100} |
| `regions` | string | No | The country/region codes where the product is sold, separated by commas when selecting multiple items. support `US`, `EU`, `CN`, `JP`, `KR`, `DE`, `GB`, `FR`, `IT`, `AU`, `CA`, `BR`, `MX`, `IN`, `TH`, `SE`, `CH`, `IE`, `IL`, `DK`, `NZ`, `AT`, `BX`, `FI`, `WO`, max. 1000 characters | {"maxLength": 1000} |
| `productTitle` | string | No | Product title, used to supplement search context, maximum 1000 characters | {"maxLength": 1000} |
| `productDescription` | string | No | Product description, used to supplement search context, maximum 1000 characters | {"maxLength": 1000} |
| `patentStatus` | string | No | Patent validity filter: `1` (valid patent), `0` (invalidated patent), `1,0` (all), maximum 1000 characters | {"maxLength": 1000, "allowedValues": ["1", "0", "1,0"]} |
| `enableRadar` | boolean | No | Whether to enable radar chart (AI infringement determination analysis) |  |
| `topLoc` | string | No | First-level Locarno classes 01 through 32, comma-separated, or ALL. Omit to use predicted classes. | {"maxLength": 1000} |
| `sourceLanguage` | string | No | The original language code needs to be marked for uniform translation into English, such as `zh-CN`; when the text is in English, just pass it empty, the maximum length is 1000 characters | {"maxLength": 1000} |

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
cp payloads/detection-patent-design.json request.json
python3 examples/python/run.py detection-patent-design request.json --dry-run
node examples/javascript/run.mjs detection-patent-design request.json --dry-run
```

### Published request example

```json
{
  "productTitle": "Magnetic phone case",
  "patentStatus": "1,0",
  "queryMode": "physical",
  "productDescription": "A protective smartphone case with a magnetic ring stand and shockproof corners.",
  "topNumber": 10,
  "regions": "US",
  "enableRadar": false,
  "imageUrl": "https://m.media-amazon.com/images/I/719mRAn2VrL._AC_SL1500_.jpg"
}
```

## Response

[Complete response definition](../../schemas/detection-patent-design.response.json) · [Response example](../../examples/responses/detection-patent-design.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentImageUrl": "https://example.com/image.jpg",
        "images": [],
        "inventors": [],
        "applicants": [],
        "applicantAddresses": [],
        "troCase": false,
        "troHolder": false,
        "radarResult": {
          "same": false
        },
        "applicationDate": "2026-01-01",
        "publicationDate": "2026-01-01",
        "grantDate": "2026-01-01",
        "estimatedDueDate": "2026-01-01",
        "patentFamily": [],
        "globalPatentId": "example-id",
        "globalImageId": "example-id"
      }
    ],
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
