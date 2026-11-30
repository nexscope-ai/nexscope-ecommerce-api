# Ruiguan Detection Patent Design API

Detect design patent infringement risks by comparing a product image against a global design patent database across 25+ jurisdictions.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ruiguan-detection-patent-design?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Detect design patent infringement risks by comparing a product image against a global design patent database across 25+ jurisdictions.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/ruiguan-detection-patent-design/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. |
| `queryMode` | string | Yes | Image search mode. Use physical photos, line drawings or hybrid retrieval. |
| `topNumber` | integer | Yes | Number of recalled patents, maximum 100 |
| `regions` | string | No | The country/region codes where the product is sold, separated by commas when selecting multiple items. support `US`, `EU`, `CN`, `JP`, `KR`, `DE`, `GB`, `FR`, `IT`, `AU`, `CA`, `BR`, `MX`, `IN`, `TH`, `SE`, `CH`, `IE`, `IL`, `DK`, `NZ`, `AT`, `BX`, `FI`, `WO`, max. 1000 characters |
| `productTitle` | string | No | Product title, used to supplement search context, maximum 1000 characters |
| `productDescription` | string | No | Product description, used to supplement search context, maximum 1000 characters |
| `patentStatus` | string | No | Patent validity filter: `1` (valid patent), `0` (invalidated patent), `1,0` (all), maximum 1000 characters |
| `enableRadar` | boolean | No | Whether to enable radar chart (AI infringement determination analysis) |
| `topLoc` | string | No | First-level Locarno classes 01 through 32, comma-separated, or ALL. Omit to use predicted classes. |
| `sourceLanguage` | string | No | The original language code needs to be marked for uniform translation into English, such as `zh-CN`; when the text is in English, just pass it empty, the maximum length is 1000 characters |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/ruiguan-detection-patent-design.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh ruiguan-detection-patent-design request.json
# Or: node examples/javascript/run.mjs ruiguan-detection-patent-design request.json
# Or: python3 examples/python/run.py ruiguan-detection-patent-design request.json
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

Follow the response envelope and field paths in the current official API reference linked above. HTTP 200 alone does not establish business success; when the response includes `code`, check that it is `0` before reading `data`. For asynchronous APIs, distinguish the submission receipt from the final task result and follow the documented task polling contract. The response example below shows the published Nexscope HTTP envelope.

### Published response example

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

## Full definitions

- [Request definition](../../schemas/ruiguan-detection-patent-design.request.json) — json-schema
- [Response definition](../../schemas/ruiguan-detection-patent-design.response.json) — json-schema
- [Editable request sample](../../payloads/ruiguan-detection-patent-design.json)
- [Response fixture](../../examples/responses/ruiguan-detection-patent-design.json)

The linked JSON Schemas describe the public request and HTTP response.

## MCP

Tool name: `nexscope_ruiguan_detection_patent_design`. See [MCP integration](../calling-apis.md#mcp).

Contract verified: 2026-11-30. See [source and validation notes](../source-notes.md).
