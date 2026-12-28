# Patent Search API

Search patent publications with a required Analytics query expression.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-search-v2?view=api&co-from=github-ecommerce-api)

Category: Patent Intelligence · Data API

## Endpoint

MCP tool: `nexscope_patent_search_v2`

`POST https://api.nexscope.ai/patent/searchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `queryText` | string | Yes | Analytics query expression, at most 12,000 characters; supports TACD:, TAC:, TA: and AND/OR/NOT. |  |
| `limit` | integer | No | Number of records, 1–1000; default 10. |  |
| `offset` | integer | No | Offset, 0–19,999; limit + offset must not exceed 20,000; default 0. |  |
| `sort` | array | No | Optional sort rules. Each item requires a field and an order. | {"items": {"required": ["field", "order"], "type": "object", "properties": {"field": {"type": "string", "enum": ["PBDT_YEARMONTHDAY", "APD_YEARMONTHDAY", "ISD", "SCORE"]}, "order": {"type": "string", "enum": ["DESC", "ASC"]}}}} |
| `stemming` | integer | No | Stemming: 1 enabled, 0 disabled (default). |  |
| `collapseType` | string | No | Deduplication: ALL (default), APNO, DOCDB, INPADOC or EXTEND. |  |
| `collapseBy` | string | No | Deduplication sort field: APD, PBD, AUTHORITY or SCORE. |  |
| `collapseOrder` | string | No | Deduplication order: OLDEST or LATEST. |  |
| `collapseOrderAuthority` | array | No | Authority priority when collapseBy=AUTHORITY. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-search-v2.json request.json
python3 examples/python/run.py patent-search-v2 request.json --dry-run
node examples/javascript/run.mjs patent-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "queryText": "TACD: virtual reality",
  "limit": 10,
  "offset": 0
}
```

## Response

[Complete response definition](../../schemas/patent-search-v2.response.json) · [Response example](../../examples/responses/patent-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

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
