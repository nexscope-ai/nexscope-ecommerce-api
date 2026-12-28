# Utility Patent Detector API

Detect and search for similar utility/invention patents based on product information. Trigger when users mention utility patent detection, patent infringement risk, patent similarity search, patent screening, invention patent search, patent risk assessment, TRO (Temporary Restraining Order) risk analysis, utility patent, invention patent detection, patent infringement risk, patent search, TRO risk, Nexscope. Even if the user does not explicitly say "utility patent", trigger this skill whenever their need involves checking whether a product may infringe existing utility/invention patents before selling in a target market.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/utility-patent-detector-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_utility_patent_detector_v2`

`POST https://api.nexscope.ai/tools/utilityPatentDetectorV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/utility-patent-detector-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productTitle` | string | Yes | Product title, maximum 1000 characters | {"maxLength": 1000, "minLength": 1} |
| `productDescription` | string | Yes | Product description, max 1000 characters | {"maxLength": 1000, "minLength": 1} |
| `region` | string | Yes | Target market. Currently only US is supported. | {"minLength": 1, "maxLength": 1000, "allowedValues": ["US"]} |
| `topNumber` | integer | Yes | Recall quantity, range 10-200 | {"minimum": 10, "maximum": 200} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/utility-patent-detector-v2.json request.json
python3 examples/python/run.py utility-patent-detector-v2 request.json --dry-run
node examples/javascript/run.mjs utility-patent-detector-v2 request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "productDescription": "A protective smartphone case with a magnetic ring stand and shockproof corners.",
  "topNumber": 10,
  "productTitle": "Magnetic phone case with ring stand"
}
```

## Response

[Complete response definition](../../schemas/utility-patent-detector-v2.response.json) · [Response example](../../examples/responses/utility-patent-detector-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "detectId": "example-id",
    "costToken": 1,
    "columns": [],
    "data": [
      {
        "globalUtilityId": "example-id",
        "similarity": 1,
        "applicationDate": "2026-01-01",
        "publicationDate": "2026-01-01",
        "estimatedDueDate": "2026-01-01",
        "region": "US",
        "inventors": [],
        "inventorAddresses": [],
        "applicants": [],
        "applicantAddresses": [],
        "priorityNumber": [],
        "relatedPublicationDate": [],
        "patentImageUrl": "https://example.com/image.jpg",
        "images": [],
        "classNumList": [],
        "cpcKindRaw": [],
        "troCase": false,
        "troHolder": false
      }
    ]
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
