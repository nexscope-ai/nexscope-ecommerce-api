# Amazon Keyword Search History API

Nexscope keyword historical search volume query, returning Amazon keyword exact search volume trends in 7-day periods, covering 10 marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword search volume trends, historical search volume, search popularity changes, keyword seasonality, search volume fluctuations, Nexscope search volume, keyword search volume history, keyword trend, search volume over time, seasonal search volume, keyword popularity trend. Even if the user does not explicitly mention "Nexscope", if their need involves viewing the search volume trend of an Amazon keyword over time, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-search-history-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_search_history_v2`

`POST https://api.nexscope.ai/amazon/keywordSearchHistoryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-search-history-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Target marketplace code. Options: us, uk, de, in, ca, fr, it, es, mx, jp |  |
| `keyword` | string | Yes | Keyword to query |  |
| `startDate` | string | Yes | Start date (format: YYYY-MM-DD) |  |
| `endDate` | string | Yes | End date (format: YYYY-MM-DD); max interval from startDate is 366 days |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-search-history-v2.json request.json
python3 examples/python/run.py amazon-keyword-search-history-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-search-history-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "us",
  "startDate": "2026-01-01",
  "keyword": "phone case",
  "endDate": "2026-01-31"
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-search-history-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-search-history-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "historicalSearchVolumeList": [
      {
        "id": "example-id",
        "estimateStartDate": "2026-01-01",
        "estimateEndDate": "2026-01-01",
        "estimatedExactSearchVolume": 1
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
