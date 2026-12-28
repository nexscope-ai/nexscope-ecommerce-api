# Patent Claims API

Retrieves patent claims data from Nexscope (Nexscope). Trigger when the user mentions patent claims, claim text, independent claims, dependent claims, claim count, claims tree, claims analysis, claim scope, claim language, viewing the claims section of a specific patent, patent claims, independent claims, dependent claims, claims text, Nexscope. Also trigger when the user requests patent claims information by patent ID or publication number, even without explicitly mentioning Nexscope or Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-claims-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_claims_v2`

`POST https://api.nexscope.ai/patent/claimsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-claims-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Nexscope internal patent ID. Up to 100 English comma-separated values are supported. Max length 60000 characters |  |
| `patentNumber` | string | No | Publication/announcement number. Up to 100 English comma-separated values are supported. Max length 60000 characters |  |
| `replaceByRelated` | string | No | Whether to substitute with a family patent's claims when the current patent's claims are unavailable: 1 yes, 0 no. Max length 1000 characters |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-claims-v2.json request.json
python3 examples/python/run.py patent-claims-v2 request.json --dry-run
node examples/javascript/run.mjs patent-claims-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

[Complete response definition](../../schemas/patent-claims-v2.response.json) · [Response example](../../examples/responses/patent-claims-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id",
        "claims": [],
        "claimCount": 1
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
