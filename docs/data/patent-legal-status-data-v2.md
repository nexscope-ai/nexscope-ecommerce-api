# Patent Legal Status Data API

Query patent legal status information from the Nexscope (Nexscope) database. Triggered when users mention patent legal status, patent validity check, patent status query, patent event history, simple legal status, legal events such as transfer, license, pledge, opposition, litigation, re-examination, patent legal status, patent validity, patent events, transfer/license/pledge, Nexscope, or patent status lookup. Also triggered when users ask whether a patent is active, inactive, pending, expired, granted, withdrawn, or revoked, or want to look up legal status by patent ID or publication number.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-legal-status-data-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_legal_status_data_v2`

`POST https://api.nexscope.ai/patent/legalStatusDataV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-legal-status-data-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Up to 100 English comma-separated values are supported. Max length: 60000 characters. |  |
| `patentNumber` | string | No | Publication (grant) number. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Up to 100 English comma-separated values are supported. Max length: 60000 characters. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-legal-status-data-v2.json request.json
python3 examples/python/run.py patent-legal-status-data-v2 request.json --dry-run
node examples/javascript/run.mjs patent-legal-status-data-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

[Complete response definition](../../schemas/patent-legal-status-data-v2.response.json) · [Response example](../../examples/responses/patent-legal-status-data-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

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
