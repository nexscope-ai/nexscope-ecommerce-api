# Text Trademark Detector API

Text trademark detection and infringement risk analysis for e-commerce product listings.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/text-trademark-detector?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Text trademark detection and infringement risk analysis for e-commerce product listings.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/text-trademark-detector/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `productTitle` | string | Yes | Product title, used for trademark detection, maximum 1000 characters |
| `regions` | string | No | Country/region codes, separate multiples with commas. support `US`, `EM`, `GB`, `DE`, `FR`, `IT`, `ES`, `AU`, `CA`, `MX`, `JP`, `CN`, `WO`, `TR`, `BX` |
| `limit` | integer | Yes | Limit on the number of returned results, maximum 500 |
| `productText` | string | No | Other text information about the product, such as five-point description or product description, maximum 1000 characters |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/text-trademark-detector.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh text-trademark-detector request.json
# Or: node examples/javascript/run.mjs text-trademark-detector request.json
# Or: python3 examples/python/run.py text-trademark-detector request.json
```

### Published request example

```json
{
  "productTitle": "Wireless Bluetooth Headphones Noise Cancelling Over Ear",
  "regions": "US",
  "limit": 10
}
```

## Response

Follow the response envelope and field paths in the current official API reference linked above. HTTP 200 alone does not establish business success; when the response includes `code`, check that it is `0` before reading `data`. For asynchronous APIs, distinguish the submission receipt from the final task result and follow the documented task polling contract. The response example below shows the published Nexscope HTTP envelope.

### Published response example

```json
{
  "data": {
    "data": [],
    "detectId": "example-text-detection",
    "columns": [],
    "blacklistTrademarks": [],
    "type": "table",
    "whitelistTrademarks": [],
    "textTrademarkRadar": "0"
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

- [Request definition](../../schemas/text-trademark-detector.request.json) — json-schema
- [Response definition](../../schemas/text-trademark-detector.response.json) — json-schema
- [Editable request sample](../../payloads/text-trademark-detector.json)
- [Response fixture](../../examples/responses/text-trademark-detector.json)

The linked JSON Schemas describe the public request and HTTP response.

## MCP

Tool name: `nexscope_text_trademark_detector`. See [MCP integration](../calling-apis.md#mcp).

Contract verified: 2026-11-30. See [source and validation notes](../source-notes.md).
