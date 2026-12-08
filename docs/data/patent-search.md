# Patent Search API

Search patent publications with an Analytics query expression.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-search?view=api&co-from=github-ecommerce-api)

Category: Patent Intelligence · Data API

Searches the Nexscope patent database and returns matching patent identifiers and publication numbers.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/patent-search/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `queryText` | string | Yes | Analytics query expression, at most 12,000 characters; supports TACD:, TAC:, TA: and AND/OR/NOT. | {} |
| `limit` | integer | No | Number of records, 1–1000; default 10. | {} |
| `offset` | integer | No | Offset, 0–19,999; limit + offset must not exceed 20,000; default 0. | {} |
| `sort` | array | No | Optional sort rules. Each item requires a field and an order. Field values are PBDT_YEARMONTHDAY, APD_YEARMONTHDAY, ISD, and SCORE. Order values are DESC and ASC. | {"items": {"required": ["field", "order"], "type": "object", "properties": {"field": {"type": "string", "enum": ["PBDT_YEARMONTHDAY", "APD_YEARMONTHDAY", "ISD", "SCORE"]}, "order": {"type": "string", "enum": ["DESC", "ASC"]}}}} |
| `stemming` | integer | No | Stemming: 1 enabled, 0 disabled (default). | {} |
| `collapseType` | string | No | Deduplication: ALL (default), APNO, DOCDB, INPADOC or EXTEND. | {} |
| `collapseBy` | string | No | Deduplication sort field: APD, PBD, AUTHORITY or SCORE. | {} |
| `collapseOrder` | string | No | Deduplication order: OLDEST or LATEST. | {} |
| `collapseOrderAuthority` | array | No | Authority priority when collapseBy=AUTHORITY. | {} |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/patent-search.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh patent-search request.json
# Or: node examples/javascript/run.mjs patent-search request.json
# Or: python3 examples/python/run.py patent-search request.json
```

### Request example

```json
{
  "queryText": "TACD: virtual reality",
  "limit": 10,
  "offset": 0,
  "sort": [
    {
      "field": "SCORE",
      "order": "DESC"
    }
  ]
}
```

## Response

Check that the HTTP request succeeded and that the response envelope has `code: 0`. Read the operation result in `data`. Within the result, `total` counts records in the current response, `allRecordsCount` gives the full hit count, and `data[]` contains records with publication number `pn`.

### Published response example

```json
{
  "data": {
    "total": 1,
    "allRecordsCount": 1,
    "data": [
      {
        "patentId": "123456789",
        "pn": "CN123456789A",
        "title": "Virtual reality display",
        "apdt": 20200101,
        "pbdt": 20210101,
        "apno": "CN202010000001",
        "authority": "CN",
        "inventor": "A | B",
        "originalAssignee": "Company A",
        "currentAssignee": "Company B"
      }
    ],
    "columns": []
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

- [Request definition](../../schemas/patent-search.request.json) — field-descriptors
- [Response definition](../../schemas/patent-search.response.json) — json-schema
- [Editable request sample](../../payloads/patent-search.json)
- [Response fixture](../../examples/responses/patent-search.json)

Some source definitions use field descriptors rather than JSON Schema; these are preserved and labeled rather than presented as strict validation schemas.

## MCP

Tool name: `nexscope_patent_search`. See [MCP integration](../calling-apis.md#mcp).

Production contract verified: 2026-12-08. See [source and validation notes](../source-notes.md).
