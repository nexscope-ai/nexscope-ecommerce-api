# Patent Detailed Bibliography API

Query patent bibliographic (catalog) information from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent bibliographic info queries, patent catalog information, patent applicant queries, patent inventor queries, patent classification codes, patent abstract retrieval, patent citation analysis, patent priority claims, patent application citations, patent examiner information, patent bibliographic data, inventor lookup, applicant lookup, patent classification, patent metadata, Nexscope, or patent citations. Even if the user does not explicitly mention "bibliographic info," this skill should be triggered whenever their need involves querying detailed metadata for a specific patent by patent ID or publication number.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-detailed-bibliography-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_detailed_bibliography_v2`

`POST https://api.nexscope.ai/patent/detailedBibliographyV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-detailed-bibliography-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent IDs, up to 100 English comma-separated values and 60,000 characters; takes priority over patentNumber |  |
| `patentNumber` | string | No | Publication numbers, up to 100 English comma-separated values and 60,000 characters |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-detailed-bibliography-v2.json request.json
python3 examples/python/run.py patent-detailed-bibliography-v2 request.json --dry-run
node examples/javascript/run.mjs patent-detailed-bibliography-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

[Complete response definition](../../schemas/patent-detailed-bibliography-v2.response.json) · [Response example](../../examples/responses/patent-detailed-bibliography-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id",
        "inventionTitle": [],
        "abstracts": [],
        "applicants": [],
        "assignees": [],
        "inventors": [],
        "agents": [],
        "agency": [],
        "examiners": [],
        "priorityClaims": [],
        "applicationReference": {},
        "publicationReference": {},
        "datesOfPublicAvailability": {},
        "classificationIpcr": {},
        "classificationCpc": {},
        "classificationUpc": {},
        "classificationLoc": [],
        "classificationFi": [],
        "classificationFterm": [],
        "classificationGbc": {},
        "referenceCitedPatents": [],
        "referenceCitedOthers": [],
        "relatedDocuments": [],
        "pctOrRegionalFilingData": {},
        "pctOrRegionalPublishingData": {},
        "exdt": 1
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
