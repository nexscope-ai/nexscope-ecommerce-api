# Google Trends By Time API

Query and analyze Google Trends real-time hot topics and trending searches for a specified time range and country/region. Triggered by: Google Trends, hot topics, real-time trending, popular trends, current hot searches, recent trending, viral topics, trending searches, trend discovery, market trends, what's popular, trending now, breakout topics.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/google-trends-by-time-v2?view=api&co-from=github-ecommerce-api)

Category: Search & Trend Intelligence · Data API

## Endpoint

MCP tool: `nexscope_google_trends_by_time_v2`

`POST https://api.nexscope.ai/google/trendsByTimeV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/google-trends-by-time-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `days` | integer | No | Time range, query trend data for the last N days, default 7. Common values: 1, 2, 7 |  |
| `region` | string | No | Country/region code, default US. Options: US, GB, JP, CA, MX, DE, FR, IT, ES, NL, AU, SG, AE, BR, IN, TR, PL, SE |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/google-trends-by-time-v2.json request.json
python3 examples/python/run.py google-trends-by-time-v2 request.json --dry-run
node examples/javascript/run.mjs google-trends-by-time-v2 request.json --dry-run
```

### Published request example

```json
{
  "days": 7,
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/google-trends-by-time-v2.response.json) · [Response example](../../examples/responses/google-trends-by-time-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "chartOption": {
      "data": [],
      "fieldY": []
    },
    "trendValues": [
      {
        "query": "phone case",
        "searchVolume": 1,
        "increasePercentage": 1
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
