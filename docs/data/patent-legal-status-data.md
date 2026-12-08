# Patent Legal Status Data API

Query patent legal status information from the Nexscope (Nexscope) database.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-legal-status-data?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

Query patent legal status information from the Nexscope (Nexscope) database.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/patent-legal-status-data/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Only a single value is supported; multiple values separated by commas are not allowed. Max length: 60000 characters. | {} |
| `patentNumber` | string | No | Publication (grant) number. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Only a single value is supported; multiple values separated by commas are not allowed. Max length: 60000 characters. | {} |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/patent-legal-status-data.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh patent-legal-status-data request.json
# Or: node examples/javascript/run.mjs patent-legal-status-data request.json
# Or: python3 examples/python/run.py patent-legal-status-data request.json
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

Check that the HTTP request succeeded and that the response envelope has `code: 0`. Read the operation result in `data`. The `legalDate` field is an eight-digit `YYYYMMDD` integer. Format a valid date for display and preserve unrecognized values as returned.

### Published response example

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id",
        "simpleLegalStatus": [],
        "legalStatus": [],
        "eventStatus": [],
        "legalDate": 20190702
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

- [Request definition](../../schemas/patent-legal-status-data.request.json) — field-descriptors
- [Response definition](../../schemas/patent-legal-status-data.response.json) — json-schema
- [Editable request sample](../../payloads/patent-legal-status-data.json)
- [Response fixture](../../examples/responses/patent-legal-status-data.json)

Some source definitions use field descriptors rather than JSON Schema; these are preserved and labeled rather than presented as strict validation schemas.

## MCP

Tool name: `nexscope_patent_legal_status_data`. See [MCP integration](../calling-apis.md#mcp).

Production contract verified: 2026-12-08. See [source and validation notes](../source-notes.md).
