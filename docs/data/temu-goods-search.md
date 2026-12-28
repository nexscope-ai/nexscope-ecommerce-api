# Nexscope Temu Product Search API

Product Search using Nexscope Temu data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-goods-search?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_goods_search`

`POST https://api.nexscope.ai/temu/goodsSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-goods-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `regionId` | integer | No | Temu region from sites[].regionId; never siteId. | {"description": "Temu region from sites[].regionId; never siteId.", "minimum": 1, "default": 211, "type": "integer"} |
| `page` | integer | No | Page number. | {"description": "Page number.", "minimum": 1, "default": 1, "type": "integer"} |
| `size` | integer | No | Items per page; page times size must not exceed 10000. | {"default": 20, "minimum": 1, "description": "Items per page; page times size must not exceed 10000.", "maximum": 200, "type": "integer"} |
| `keyword` | string | No | User keyword; preserve the supplied language. | {"maxLength": 300, "type": "string", "description": "User keyword; preserve the supplied language."} |
| `sort` | string | No | Confirmed provider sort field; omit when unnecessary. | {"maxLength": 100, "type": "string", "description": "Confirmed provider sort field; omit when unnecessary."} |
| `order` | string | No | Sort direction, case-insensitive. | {"pattern": "^([aA][sS][cC]\|[dD][eE][sS][cC])$", "type": "string", "description": "Sort direction, case-insensitive."} |
| `catIds` | array | No | Category identifiers obtained from category lookup. | {"type": "array", "description": "Category identifiers obtained from category lookup.", "items": {"type": "integer", "minimum": 0}} |
| `matchMode` | integer | No | 1 strict matching, 2 fuzzy matching. | {"enum": [1, 2], "description": "1 strict matching, 2 fuzzy matching.", "default": 2, "type": "integer"} |
| `status` | array | No | 1 normal, 2 out of stock, 3 delisted. | {"type": "array", "description": "1 normal, 2 out of stock, 3 delisted.", "items": {"type": "integer", "enum": [1, 2, 3]}} |
| `hostingMode` | integer | No | 1 fully managed, 2 semi-managed. | {"enum": [1, 2], "type": "integer", "description": "1 fully managed, 2 semi-managed."} |
| `soldMin` | integer | No | Lower bound for sold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for sold; minimum must not exceed maximum.", "minimum": 0} |
| `soldMax` | integer | No | Upper bound for sold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for sold; minimum must not exceed maximum.", "minimum": 0} |
| `daySoldMin` | integer | No | Lower bound for daySold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for daySold; minimum must not exceed maximum.", "minimum": 0} |
| `daySoldMax` | integer | No | Upper bound for daySold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for daySold; minimum must not exceed maximum.", "minimum": 0} |
| `weekSoldMin` | integer | No | Lower bound for weekSold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for weekSold; minimum must not exceed maximum.", "minimum": 0} |
| `weekSoldMax` | integer | No | Upper bound for weekSold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for weekSold; minimum must not exceed maximum.", "minimum": 0} |
| `monthSoldMin` | integer | No | Lower bound for monthSold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for monthSold; minimum must not exceed maximum.", "minimum": 0} |
| `monthSoldMax` | integer | No | Upper bound for monthSold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for monthSold; minimum must not exceed maximum.", "minimum": 0} |
| `quantityMin` | integer | No | Lower bound for quantity; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for quantity; minimum must not exceed maximum.", "minimum": 0} |
| `quantityMax` | integer | No | Upper bound for quantity; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for quantity; minimum must not exceed maximum.", "minimum": 0} |
| `mallSoldMin` | integer | No | Lower bound for mallSold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for mallSold; minimum must not exceed maximum.", "minimum": 0} |
| `mallSoldMax` | integer | No | Upper bound for mallSold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for mallSold; minimum must not exceed maximum.", "minimum": 0} |
| `reviewNumMin` | integer | No | Lower bound for reviewNum; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for reviewNum; minimum must not exceed maximum.", "minimum": 0} |
| `reviewNumMax` | integer | No | Upper bound for reviewNum; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for reviewNum; minimum must not exceed maximum.", "minimum": 0} |
| `salesMin` | number | No | Lower bound for sales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for sales; minimum must not exceed maximum.", "minimum": 0} |
| `salesMax` | number | No | Upper bound for sales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for sales; minimum must not exceed maximum.", "minimum": 0} |
| `daySalesMin` | number | No | Lower bound for daySales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for daySales; minimum must not exceed maximum.", "minimum": 0} |
| `daySalesMax` | number | No | Upper bound for daySales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for daySales; minimum must not exceed maximum.", "minimum": 0} |
| `weekSalesMin` | number | No | Lower bound for weekSales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for weekSales; minimum must not exceed maximum.", "minimum": 0} |
| `weekSalesMax` | number | No | Upper bound for weekSales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for weekSales; minimum must not exceed maximum.", "minimum": 0} |
| `monthSalesMin` | number | No | Lower bound for monthSales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for monthSales; minimum must not exceed maximum.", "minimum": 0} |
| `monthSalesMax` | number | No | Upper bound for monthSales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for monthSales; minimum must not exceed maximum.", "minimum": 0} |
| `priceMin` | number | No | Lower bound for price; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for price; minimum must not exceed maximum.", "minimum": 0} |
| `priceMax` | number | No | Upper bound for price; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for price; minimum must not exceed maximum.", "minimum": 0} |
| `supplyPriceMin` | number | No | Lower bound for supplyPrice; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for supplyPrice; minimum must not exceed maximum.", "minimum": 0} |
| `supplyPriceMax` | number | No | Upper bound for supplyPrice; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for supplyPrice; minimum must not exceed maximum.", "minimum": 0} |
| `daySoldRateMin` | number | No | Lower bound for daySoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for daySoldRate; minimum must not exceed maximum."} |
| `daySoldRateMax` | number | No | Upper bound for daySoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for daySoldRate; minimum must not exceed maximum."} |
| `weekSoldRateMin` | number | No | Lower bound for weekSoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for weekSoldRate; minimum must not exceed maximum."} |
| `weekSoldRateMax` | number | No | Upper bound for weekSoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for weekSoldRate; minimum must not exceed maximum."} |
| `monthSoldRateMin` | number | No | Lower bound for monthSoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for monthSoldRate; minimum must not exceed maximum."} |
| `monthSoldRateMax` | number | No | Upper bound for monthSoldRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for monthSoldRate; minimum must not exceed maximum."} |
| `daySalesRateMin` | number | No | Lower bound for daySalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for daySalesRate; minimum must not exceed maximum."} |
| `daySalesRateMax` | number | No | Upper bound for daySalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for daySalesRate; minimum must not exceed maximum."} |
| `weekSalesRateMin` | number | No | Lower bound for weekSalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for weekSalesRate; minimum must not exceed maximum."} |
| `weekSalesRateMax` | number | No | Upper bound for weekSalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for weekSalesRate; minimum must not exceed maximum."} |
| `monthSalesRateMin` | number | No | Lower bound for monthSalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for monthSalesRate; minimum must not exceed maximum."} |
| `monthSalesRateMax` | number | No | Upper bound for monthSalesRate; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for monthSalesRate; minimum must not exceed maximum."} |
| `goodsScoreMin` | number | No | Lower bound for goodsScore; minimum must not exceed maximum. | {"description": "Lower bound for goodsScore; minimum must not exceed maximum.", "minimum": 0, "maximum": 5, "type": "number"} |
| `goodsScoreMax` | number | No | Upper bound for goodsScore; minimum must not exceed maximum. | {"description": "Upper bound for goodsScore; minimum must not exceed maximum.", "minimum": 0, "maximum": 5, "type": "number"} |
| `onSaleTimeMin` | string | No | Earliest onSaleTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Earliest onSaleTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |
| `onSaleTimeMax` | string | No | Latest onSaleTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Latest onSaleTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |
| `mallOpenTimeMin` | string | No | Earliest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Earliest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |
| `mallOpenTimeMax` | string | No | Latest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Latest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-goods-search.json request.json
python3 examples/python/run.py temu-goods-search request.json --dry-run
node examples/javascript/run.mjs temu-goods-search request.json --dry-run
```

### Published request example

```json
{
  "regionId": 211,
  "page": 1,
  "size": 3,
  "keyword": "dress"
}
```

## Response

[Complete response definition](../../schemas/temu-goods-search.response.json) · [Response example](../../examples/responses/temu-goods-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "columns": [],
    "items": [],
    "total": 0,
    "regionId": 211,
    "page": 1,
    "size": 3
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
