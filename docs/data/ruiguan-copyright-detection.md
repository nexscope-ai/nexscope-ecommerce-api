# Ruiguan Copyright Detection API

Detect image copyright infringement risks by comparing against a database of registered copyrighted works with similarity scoring, TRO litigation history, and radar-based infringement assessment.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ruiguan-copyright-detection?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Detect image copyright infringement risks by comparing against a database of registered copyrighted works with similarity scoring, TRO litigation history, and radar-based infringement assessment.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/ruiguan-copyright-detection/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. |
| `topNumber` | integer | Yes | Recall quantity, range 10-200 |
| `enableRadar` | boolean | Yes | Whether to enable radar detection |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/ruiguan-copyright-detection.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh ruiguan-copyright-detection request.json
# Or: node examples/javascript/run.mjs ruiguan-copyright-detection request.json
# Or: python3 examples/python/run.py ruiguan-copyright-detection request.json
```

### Published request example

```json
{
  "enableRadar": false,
  "topNumber": 10,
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
        "subRadarResult": 1,
        "copyrightUrl": "https://example.com/image.jpg",
        "troCase": false,
        "troHolder": false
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

## Full definitions

- [Request definition](../../schemas/ruiguan-copyright-detection.request.json) — json-schema
- [Response definition](../../schemas/ruiguan-copyright-detection.response.json) — json-schema
- [Editable request sample](../../payloads/ruiguan-copyright-detection.json)
- [Response fixture](../../examples/responses/ruiguan-copyright-detection.json)

The linked JSON Schemas describe the public request and HTTP response.

## MCP

Tool name: `nexscope_ruiguan_copyright_detection`. See [MCP integration](../calling-apis.md#mcp).

Contract verified: 2026-11-30. See [source and validation notes](../source-notes.md).
