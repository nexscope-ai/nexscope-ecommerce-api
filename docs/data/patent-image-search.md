# Nexscope Patent Image Search API

Perform visual similarity search for design patents using an image URL, with filtering by country, legal status, date ranges, Locarno classification, and assignee. Supports design patents (type D) and utility model patents (type U). Triggered when users mention patent image search, design patent search, search patent by image, visual patent lookup, patent similarity detection, patent image matching, or design patent infringement check. Even if the user does not explicitly mention "patent image," this skill should be triggered whenever the need involves searching for similar design patents through an image. For utility model patents, use patentType U and model 3 or 4 through this API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-image-search?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_image_search`

`POST https://api.nexscope.ai/patent/imageSearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-image-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `url` | string | Yes | Image URL (maximum 1,000 characters) |  |
| `patentType` | string | Yes | Use D for design patents or U for utility model patents. | {"allowedValues": ["D", "U"]} |
| `model` | integer | No | Required for D: 1 (smart association) or 2 (search this image). For U: 3 (match shape) or 4 (match shape, pattern, and color), default 4. | {"allowedValues": [1, 2, 3, 4]} |
| `country` | string | No | Patent authority codes for countries, organizations, or regions, separated by commas, for example CN,US,JP. Omit to search all patent authorities |  |
| `loc` | string | No | LOC classifications (Locarno classification numbers). Join multiple classifications with AND, OR, or NOT |  |
| `legalStatus` | string | No | Comma-separated patent legal-status codes. Values: 1 (published), 2 (substantive examination), 3 (granted), 8 (duplicate-grant avoidance), 11 (withdrawn), 12 (withdrawn-unspecified), 17 (deemed withdrawn), 18 (voluntarily withdrawn), 13 (rejected), 14 (fully revoked), 15 (expired), 16 (annual fee unpaid), 21 (rights restored), 22 (rights terminated), 23 (partially invalid), 24 (application terminated), 30 (abandoned), 19 (deemed abandoned), 20 (voluntarily abandoned), 25 (abandoned-unspecified), 222 (PCT did not enter designated state within designation period), 223 (PCT entered designated state within designation period), 224 (PCT entered designated state after designation period), and 225 (PCT did not enter designated state after designation period) |  |
| `simpleLegalStatus` | string | No | Comma-separated simplified patent legal-status codes. Values: 0 (inactive), 1 (active), 2 (pending), 220 (PCT designation period expired), 221 (within PCT designation period), and 999 (unconfirmed) |  |
| `assignees` | string | No | Applicant or patent owner (maximum 1,000 characters) |  |
| `applyStartTime` | string | No | Patent application start date in yyyyMMdd format |  |
| `applyEndTime` | string | No | Patent application end date in yyyyMMdd format |  |
| `publicStartTime` | string | No | Patent publication start date in yyyyMMdd format |  |
| `publicEndTime` | string | No | Patent publication end date in yyyyMMdd format |  |
| `limit` | integer | No | Number of patents to return, from 1 to 100. Default: 10 |  |
| `offset` | integer | No | Result offset, from 0 to 1,000. Default: 0 |  |
| `field` | string | No | Result sort field: SCORE (relevance), APD (application date), PBD (publication date), or ISD (grant date). Default: SCORE |  |
| `order` | string | No | Available when field is APD, PBD, or ISD: desc (descending) or asc (ascending). Default: desc |  |
| `lang` | string | No | Preferred title language: original (original patent title), cn (Chinese-translated title), or en (English-translated title). Default: original |  |
| `preFilter` | integer | No | Whether to enable country/LOC pre-filtering: 1 for enabled and 0 for disabled. Default: 1 |  |
| `stemming` | integer | No | Whether to enable stemming: 1 for enabled and 0 for disabled. Default: 0 |  |
| `mainField` | string | No | Primary patent fields, including title, abstract, claims, specification, publication number, application number, applicant, inventor, and IPC/UPC/LOC classifications (maximum 1,000 characters) |  |
| `includeMachineTranslation` | boolean | No | Include machine-translated data in the search |  |
| `scoreExpansion` | boolean | No | Score expansion |  |
| `isHttps` | integer | No | Whether to return images over HTTPS: 1 for HTTPS and 0 for HTTP. Default: 0 |  |
| `returnImgId` | boolean | No | Whether to return img_id. Default: false |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "url",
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
cp payloads/patent-image-search.json request.json
python3 examples/python/run.py patent-image-search request.json --dry-run
node examples/javascript/run.mjs patent-image-search request.json --dry-run
```

### Published request example

```json
{
  "offset": 0,
  "stemming": 0,
  "limit": 10,
  "isHttps": 0,
  "preFilter": 1,
  "model": 1,
  "patentType": "D",
  "url": "https://m.media-amazon.com/images/I/719mRAn2VrL._AC_SL1500_.jpg",
  "country": "US"
}
```

## Response

[Complete response definition](../../schemas/patent-image-search.response.json) · [Response example](../../examples/responses/patent-image-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "allRecordsCount": 1,
    "data": [
      {
        "patentId": "example-id",
        "url": "https://example.com/image.jpg",
        "score": 1,
        "loc": [],
        "locMatch": 1,
        "apdt": 1,
        "pbdt": 1,
        "imgId": "example-id"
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
