# Walmart Keyword Research API

Walmart Keyword Research public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/walmart-keyword-research-v2?view=api&co-from=github-ecommerce-api)

Category: Walmart Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_walmart_keyword_research_v2`

`POST https://api.nexscope.ai/walmart/keywordResearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/walmart-keyword-research-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | Yes | Walmart keyword research operation |  |
| `name` | string | No | Keyword name required by searchByName |  |
| `keyword` | string | No | Keyword required by searchProducts, detail, or relatedKeywords |  |
| `productId` | string | No | Product ID required by productKeywords |  |
| `command` | string | No | Read-only favoriteList command: all, dict, or dict=<value> |  |
| `pattern` | object | No | Optional marketQuery filter object |  |
| `pattern.keyword` | string | No | Keyword filter inside pattern |  |
| `pattern.rankCondition` | array | No | One- or two-value rank range |  |
| `pattern.searchVolumeCondition` | array | No | One- or two-value search-volume range |  |
| `pageIndex` | integer | No | Page number, starting at 1 |  |
| `pageSize` | integer | No | Page size from 20 to 200 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/walmart-keyword-research-v2.json request.json
python3 examples/python/run.py walmart-keyword-research-v2 request.json --dry-run
node examples/javascript/run.mjs walmart-keyword-research-v2 request.json --dry-run
```

### Published request example

```json
{
  "operation": "searchByName",
  "name": "wireless earbuds",
  "pageIndex": 1
}
```

## Response

[Complete response definition](../../schemas/walmart-keyword-research-v2.response.json) · [Response example](../../examples/responses/walmart-keyword-research-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "operation": "searchByName",
    "requestConsumed": 1,
    "value": [
      {
        "Keyword": "wireless earbuds",
        "Rank": 1,
        "SearchVolume": 1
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
