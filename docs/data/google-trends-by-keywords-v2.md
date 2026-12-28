# Google Trends By Keywords API

Google Trends keyword search popularity comparison and trend analysis, supporting global regions and custom time ranges. Triggered by: Google Trends, keyword popularity over time, search interest comparison, keyword trend analysis, seasonal trend detection, regional search popularity, keyword heatmap, multi-keyword comparison on Google, keyword research, market trend analysis, search trends, seasonal analysis, regional popularity.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/google-trends-by-keywords-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_google_trends_by_keywords_v2`

`POST https://api.nexscope.ai/google/trendsByKeywordsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/google-trends-by-keywords-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword in the target country's language, at most 100 characters. | {"maxLength": 100} |
| `region` | string | No | Country/region, default US. Options: US, GB, JP, CA, MX, DE, FR, IT, ES, NL, AU, SG, AE, BR, IN, TR, PL, SE |  |
| `dayRangeStart` | string | No | Time range start (use when you want to freely specify the time range; custom time range takes priority), format YYYY-MM-DD, starting from 2004 |  |
| `dayRangeEnd` | string | No | Time range end (use when you want to freely specify the time range; custom time range takes priority), format YYYY-MM-DD, starting from 2004 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/google-trends-by-keywords-v2.json request.json
python3 examples/python/run.py google-trends-by-keywords-v2 request.json --dry-run
node examples/javascript/run.mjs google-trends-by-keywords-v2 request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/google-trends-by-keywords-v2.response.json) · [Response example](../../examples/responses/google-trends-by-keywords-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "trendInfoForKeys": [
      {
        "keyword": "phone case",
        "trendValues": []
      }
    ],
    "chartOption": {
      "fieldY": [],
      "data": []
    },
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
