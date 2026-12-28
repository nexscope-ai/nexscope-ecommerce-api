# Mercado Product Selection API

Run one of 23 documented Mercado Libre product, category, trend, seller, review, or exchange rate tools.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/mercado-product-selection-v2?view=api&co-from=github-ecommerce-api)

Category: Product & Market Research · Data API

## Endpoint

MCP tool: `nexscope_mercado_product_selection_v2`

`POST https://api.nexscope.ai/mercado/productSelectionV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/mercado-product-selection-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `toolName` | string | Yes | Exact Mercado tool name. | {"allowedValues": ["catalogHistory", "catalogInfo", "catalogSearch", "categorySearch", "categorySmallSearch", "itemHistory", "itemInfo", "itemSearch", "keywordDateSearch", "keywordMonthSearch", "keywordReverse", "rateInfo", "reviewSearch", "sellerSearch", "trendBrandTopBrand", "trendBrandTopItem", "trendBrandTopSeller", "trendNewItems", "trendPrice", "trendSale", "trendSoldHis", "trendStatistical", "trendStoreInventoryType"]} |
| `arguments` | object | Yes | Arguments for the selected tool. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/mercado-product-selection-v2.json request.json
python3 examples/python/run.py mercado-product-selection-v2 request.json --dry-run
node examples/javascript/run.mjs mercado-product-selection-v2 request.json --dry-run
```

### Published request example

```json
{
  "arguments": {
    "siteId": "MLM",
    "searchText": "Auriculares"
  },
  "toolName": "categorySearch"
}
```

## Response

[Complete response definition](../../schemas/mercado-product-selection-v2.response.json) · [Response example](../../examples/responses/mercado-product-selection-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "type": "rawMcpToolResult",
    "toolName": "categorySearch",
    "charged": false,
    "data": {},
    "contentText": "Category results...",
    "textParsedAsJson": true,
    "total": 1,
    "costToken": 0,
    "costTime": 308
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
