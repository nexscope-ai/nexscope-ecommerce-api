# Walmart Product Analysis API

Walmart Product Analysis public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/walmart-product-analysis-v2?view=api&co-from=github-ecommerce-api)

Category: Walmart Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_walmart_product_analysis_v2`

`POST https://api.nexscope.ai/walmart/productAnalysisV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/walmart-product-analysis-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | Yes | Operation: searchByName, detail, trend, or salesVolume |  |
| `name` | string | No | Product name required by searchByName |  |
| `productId` | string | No | Walmart product ID required by detail, trend, and salesVolume |  |
| `queryDate` | string | No | Sales-volume start date in YYYY-MM-DD format |  |
| `queryEndDate` | string | No | Sales-volume end date in YYYY-MM-DD format |  |
| `pageIndex` | integer | No | Page number, starting at 1 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/walmart-product-analysis-v2.json request.json
python3 examples/python/run.py walmart-product-analysis-v2 request.json --dry-run
node examples/javascript/run.mjs walmart-product-analysis-v2 request.json --dry-run
```

### Published request example

```json
{
  "productId": "5169493923",
  "operation": "detail"
}
```

## Response

[Complete response definition](../../schemas/walmart-product-analysis-v2.response.json) · [Response example](../../examples/responses/walmart-product-analysis-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "operation": "detail",
    "requestConsumed": 1,
    "value": {
      "Title": "Example Walmart product",
      "Price": 1,
      "ProductId": "5169493923"
    }
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
