# Amazon Market Statistics API

Use Nexscope market statistics capability to output a market statistics dashboard by category node, including top listing average rating, average price, BSR, sales, seller count, and new product related metrics, suitable for quickly assessing the market quality and competitive landscape of a category. Trigger when the user mentions category market statistics, market selection dashboard, market fundamentals assessment, node market quality, top product statistics, Nexscope market statistics, category statistics. Even if the user does not explicitly mention "Nexscope", if the need is to view aggregated statistical results by category node, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-market-statistics-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_market_statistics_v2`

`POST https://api.nexscope.ai/amazon/marketStatisticsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-market-statistics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Site code, see [marketplace](#marketplace-options) |  |
| `nodeIdPath` | string | Yes | Node ID path string, e.g. 1064954:1069242:1069784:1069820:1069838:1069828 |  |
| `month` | string | No | Filter date: nearly or yyyyMM |  |
| `topN` | integer | No | Top Listing count (used for top-related metric definitions) |  |
| `newProduct` | integer | No | New product definition (months) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-market-statistics-v2.json request.json
python3 examples/python/run.py amazon-market-statistics-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-market-statistics-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "US",
  "newProduct": 6,
  "topN": 10,
  "nodeIdPath": "1064954:1069242"
}
```

## Response

[Complete response definition](../../schemas/amazon-market-statistics-v2.response.json) · [Response example](../../examples/responses/amazon-market-statistics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "marketplace": "US",
    "data": [
      {
        "marketplace": "US",
        "totalProducts": 1,
        "products": 1,
        "sellers": 1,
        "brands": 1,
        "avgSellers": 1,
        "hlProducts": 1,
        "avgUnits": 1,
        "avgRevenue": 1,
        "avgPrice": 1,
        "avgRating": 1,
        "avgRatings": 1,
        "avgRatingsCv": 1,
        "avgBsr": 1,
        "avgProfit": 1,
        "avgWeight": 1,
        "baseAvgWeight": 1,
        "avgVolume": 1,
        "baseAvgVolume": 1,
        "hlAvgUnits": 1,
        "hlAvgRevenue": 1,
        "hlAvgPrice": 1,
        "hlAvgRating": 1,
        "hlAvgRatings": 1,
        "hlAvgRatingsCv": 1,
        "hlAvgBsr": 1,
        "newProducts": 1,
        "newProductProportion": 1,
        "newAvgUnits": 1,
        "newAvgRevenue": 1,
        "newAvgPrice": 1,
        "newAvgRating": 1,
        "newAvgRatings": 1,
        "minNewRatings": 1,
        "maxNewRatings": 1,
        "firstShelfDate": "2026-01-01",
        "lastShelfDate": "2026-01-01"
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
