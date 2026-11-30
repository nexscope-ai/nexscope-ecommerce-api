# Ruiguan Gun Parts Search API

Check product images against a database of policy-violating items using visual similarity matching.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ruiguan-gun-parts-search?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Check product images against a database of policy-violating items using visual similarity matching.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/ruiguan-gun-parts-search/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/ruiguan-gun-parts-search.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh ruiguan-gun-parts-search request.json
# Or: node examples/javascript/run.mjs ruiguan-gun-parts-search request.json
# Or: python3 examples/python/run.py ruiguan-gun-parts-search request.json
```

### Published request example

```json
{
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
        "pdImgOssUrl": "https://example.com/image.jpg",
        "cosine": 1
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

- [Request definition](../../schemas/ruiguan-gun-parts-search.request.json) — json-schema
- [Response definition](../../schemas/ruiguan-gun-parts-search.response.json) — json-schema
- [Editable request sample](../../payloads/ruiguan-gun-parts-search.json)
- [Response fixture](../../examples/responses/ruiguan-gun-parts-search.json)

The linked JSON Schemas describe the public request and HTTP response.

## MCP

Tool name: `nexscope_ruiguan_gun_parts_search`. See [MCP integration](../calling-apis.md#mcp).

Contract verified: 2026-11-30. See [source and validation notes](../source-notes.md).
