# Ruiguan Trademark Graphic Detection API

Detect graphic trademarks in product images by comparing against registered trademark databases across 15 major trademark offices using YOLO-based object detection and visual similarity.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ruiguan-trademark-graphic-detection?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Detect graphic trademarks in product images by comparing against registered trademark databases across 15 major trademark offices using YOLO-based object detection and visual similarity.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/ruiguan-trademark-graphic-detection/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. |
| `topNumber` | integer | Yes | Returns the maximum number of YOLO coordinates, ranging from 1-100; the actual number returned may be less than the number of parameters passed |
| `productTitle` | string | No | Product title, used for context-aware detection, max 1000 characters |
| `trademarkName` | string | No | Possible graphic logo names, used to narrow the search scope, maximum 1000 characters |
| `regions` | string | No | Country/region codes to be detected, separate with commas if multiple. If not transmitted, all countries will be detected by default. Optional values: `US`, `WO`, `ES`, `GB`, `DE`, `IT`, `CA`, `MX`, `EM`, `AU`, `FR`, `JP`, `TR`, `BX`, `CN` |
| `enableLocalizing` | boolean | No | Whether to enable image cutting |
| `enableRadar` | boolean | No | Whether to enable radar monitoring |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/ruiguan-trademark-graphic-detection.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh ruiguan-trademark-graphic-detection request.json
# Or: node examples/javascript/run.mjs ruiguan-trademark-graphic-detection request.json
# Or: python3 examples/python/run.py ruiguan-trademark-graphic-detection request.json
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product-image.jpg",
  "topNumber": 5,
  "regions": "US,EM",
  "enableRadar": true
}
```

## Response

Follow the response envelope and field paths in the current official API reference linked above. HTTP 200 alone does not establish business success; when the response includes `code`, check that it is `0` before reading `data`. For asynchronous APIs, distinguish the submission receipt from the final task result and follow the documented task polling contract. The response example below shows the published Nexscope HTTP envelope.

### Published response example

```json
{
  "data": {
    "boundingBoxCount": 0,
    "radarResult": null,
    "total": 0,
    "data": [],
    "detectId": "example-graphic-detection",
    "columns": [],
    "type": "table"
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```

## Full definitions

- [Request definition](../../schemas/ruiguan-trademark-graphic-detection.request.json) — json-schema
- [Response definition](../../schemas/ruiguan-trademark-graphic-detection.response.json) — json-schema
- [Editable request sample](../../payloads/ruiguan-trademark-graphic-detection.json)
- [Response fixture](../../examples/responses/ruiguan-trademark-graphic-detection.json)

The linked JSON Schemas describe the public request and HTTP response.

## MCP

Tool name: `nexscope_ruiguan_trademark_graphic_detection`. See [MCP integration](../calling-apis.md#mcp).

Contract verified: 2026-11-30. See [source and validation notes](../source-notes.md).
