# Patent Description Data API

Retrieve patent description (specification) data from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent specification, patent full text, patent technical description, patent embodiment details, Nexscope specification data, patent specification, patent full text, technical description, embodiment details, Nexscope, or patent detailed description. Even if the user does not explicitly say "Nexscope," this skill should be triggered whenever they need to view the complete specification/description content of one or more patents.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-description-data-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_description_data_v2`

`POST https://api.nexscope.ai/patent/descriptionDataV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-description-data-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID (at least one of patentId and patentNumber must be provided; if both are present, patentId takes priority). Up to 100 English comma-separated values are supported. Max length: 60000 characters. |  |
| `patentNumber` | string | No | Publication/grant number (at least one of patentId and patentNumber must be provided; if both are present, patentId takes priority). Up to 100 English comma-separated values are supported. Max length: 60000 characters. |  |
| `replaceByRelated` | string | No | Whether to substitute with a family patent's description when the current patent's description is unavailable: 1 Yes, 0 No. Max length: 1000 characters. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-description-data-v2.json request.json
python3 examples/python/run.py patent-description-data-v2 request.json --dry-run
node examples/javascript/run.mjs patent-description-data-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

[Complete response definition](../../schemas/patent-description-data-v2.response.json) · [Response example](../../examples/responses/patent-description-data-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id",
        "description": []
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
