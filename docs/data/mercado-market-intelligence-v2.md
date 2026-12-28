# Mercado Market Intelligence API

Mercado Market Intelligence public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/mercado-market-intelligence-v2?view=api&co-from=github-ecommerce-api)

Category: Product & Market Research · Data API

## Endpoint

MCP tool: `nexscope_mercado_market_intelligence_v2`

`POST https://api.nexscope.ai/mercado/marketIntelligenceV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/mercado-market-intelligence-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `toolName` | string | Yes | Free category search or a usage-billed industry, snapshot, sales trend, image, or review query. |  |
| `arguments` | object | Yes | Arguments for the selected operation |  |
| `arguments.market_code` | string | No | Mercado market code: MLM, MLB, MLA, MLC, or MCO |  |
| `arguments.query` | string | No | Category search query |  |
| `arguments.category_id` | string | No | Mercado category ID |  |
| `arguments.keyword` | string | No | Product search keyword |  |
| `arguments.sku_id` | string | No | Mercado product SKU ID |  |
| `arguments.product_url` | string | No | Mercado product URL |  |
| `arguments.shop_id` | string | No | Mercado shop ID |  |
| `arguments.shop_query` | string | No | Shop search query |  |
| `arguments.image_url` | string | No | Public image URL for image search |  |
| `arguments.image_base64` | string | No | Base64 image input for image search |  |
| `arguments.days` | integer | No | Sales-trend lookback days |  |
| `arguments.page` | integer | No | Page number, starting at 1 |  |
| `arguments.limit` | integer | No | Maximum number of records |  |
| `arguments.sort_by` | string | No | Snapshot result sort field |  |
| `arguments.sort_order` | string | No | Sort direction: asc or desc |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/mercado-market-intelligence-v2.json request.json
python3 examples/python/run.py mercado-market-intelligence-v2 request.json --dry-run
node examples/javascript/run.mjs mercado-market-intelligence-v2 request.json --dry-run
```

### Published request example

```json
{
  "arguments": {
    "query": "celulares",
    "limit": 10,
    "market_code": "MLM"
  },
  "toolName": "search_categories"
}
```

## Response

[Complete response definition](../../schemas/mercado-market-intelligence-v2.response.json) · [Response example](../../examples/responses/mercado-market-intelligence-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "operation": "search_categories",
    "total": 1,
    "data": {
      "records": [
        {
          "taxonomy_code": "MLM1055",
          "taxonomy_name": "Cell Phones"
        }
      ],
      "record_count": 1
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
