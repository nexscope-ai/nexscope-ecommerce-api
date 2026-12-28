# Patent Core Bibliography API

Retrieve core bibliographic records for one or more patents.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-core-bibliography-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_core_bibliography_v2`

`POST https://api.nexscope.ai/patent/coreBibliographyV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-core-bibliography-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | One or up to 100 Nexscope patent IDs separated by English commas; maximum 60,000 characters. Takes precedence when both identifiers are provided. |  |
| `patentNumber` | string | No | One or up to 100 publication or grant numbers separated by English commas; maximum 60,000 characters. |  |

### Required alternatives

```json
[
  {
    "fields": [
      "patentId",
      "patentNumber"
    ],
    "message": "Provide patentId or patentNumber."
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-core-bibliography-v2.json request.json
python3 examples/python/run.py patent-core-bibliography-v2 request.json --dry-run
node examples/javascript/run.mjs patent-core-bibliography-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US10123456B2"
}
```

## Response

[Complete response definition](../../schemas/patent-core-bibliography-v2.response.json) · [Response example](../../examples/responses/patent-core-bibliography-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "allRecordsCount": 1,
    "data": [
      {
        "patentId": "patent-id",
        "title": "Wireless speaker system",
        "abstractContent": "A wireless speaker system...",
        "publicationNumber": "US10123456B2",
        "applicationNo": "US15/123456",
        "applicants": [],
        "inventors": [],
        "assignees": [],
        "assigneeAddresses": [],
        "ipcFurther": [],
        "cpcFurther": [],
        "loc": [],
        "gbc": [],
        "priorityClaims": [],
        "citedPatents": [],
        "citedNonPatents": []
      }
    ],
    "columns": [],
    "costToken": 6000
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
