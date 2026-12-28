# Walmart Category Market API

Walmart Category Market public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/walmart-category-market-v2?view=api&co-from=github-ecommerce-api)

Category: Walmart Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_walmart_category_market_v2`

`POST https://api.nexscope.ai/walmart/categoryMarketV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/walmart-category-market-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | Yes | Operation: searchByName or marketReport |  |
| `name` | string | No | Category name required by searchByName |  |
| `nodePath` | string | No | Underscore-separated category node path required by marketReport |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/walmart-category-market-v2.json request.json
python3 examples/python/run.py walmart-category-market-v2 request.json --dry-run
node examples/javascript/run.mjs walmart-category-market-v2 request.json --dry-run
```

### Published request example

```json
{
  "operation": "searchByName",
  "name": "Personal Care"
}
```

## Response

[Complete response definition](../../schemas/walmart-category-market-v2.response.json) · [Response example](../../examples/responses/walmart-category-market-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "operation": "searchByName",
    "requestConsumed": 1,
    "value": [
      {
        "CategoryName": "Personal Care",
        "NodeId": "100_1005862"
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
