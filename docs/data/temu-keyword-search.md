# Nexscope Temu Keyword Research API

Keyword Research using Nexscope Temu data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-keyword-search?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_keyword_search`

`POST https://api.nexscope.ai/temu/keywordSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-keyword-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `regionId` | integer | No | Temu region from sites[].regionId; never siteId. | {"description": "Temu region from sites[].regionId; never siteId.", "minimum": 1, "default": 211, "type": "integer"} |
| `page` | integer | No | Page number. | {"description": "Page number.", "minimum": 1, "default": 1, "type": "integer"} |
| `size` | integer | No | Items per page; page times size must not exceed 10000. | {"default": 20, "minimum": 1, "description": "Items per page; page times size must not exceed 10000.", "maximum": 200, "type": "integer"} |
| `keyword` | string | No | User keyword; preserve the supplied language. | {"maxLength": 300, "type": "string", "description": "User keyword; preserve the supplied language."} |
| `sort` | string | No | Confirmed provider sort field; omit when unnecessary. | {"maxLength": 100, "type": "string", "description": "Confirmed provider sort field; omit when unnecessary."} |
| `order` | string | No | Sort direction, case-insensitive. | {"pattern": "^([aA][sS][cC]\|[dD][eE][sS][cC])$", "type": "string", "description": "Sort direction, case-insensitive."} |
| `dsrMin` | number | No | Lower bound for dsr; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for dsr; minimum must not exceed maximum."} |
| `dsrMax` | number | No | Upper bound for dsr; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for dsr; minimum must not exceed maximum."} |
| `totalSoldMin` | integer | No | Lower bound for totalSold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for totalSold; minimum must not exceed maximum.", "minimum": 0} |
| `totalSoldMax` | integer | No | Upper bound for totalSold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for totalSold; minimum must not exceed maximum.", "minimum": 0} |
| `itemCountMin` | integer | No | Lower bound for itemCount; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for itemCount; minimum must not exceed maximum.", "minimum": 0} |
| `itemCountMax` | integer | No | Upper bound for itemCount; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for itemCount; minimum must not exceed maximum.", "minimum": 0} |
| `mallCountMin` | integer | No | Lower bound for mallCount; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for mallCount; minimum must not exceed maximum.", "minimum": 0} |
| `mallCountMax` | integer | No | Upper bound for mallCount; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for mallCount; minimum must not exceed maximum.", "minimum": 0} |
| `avgPriceMin` | number | No | Lower bound for avgPrice; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for avgPrice; minimum must not exceed maximum.", "minimum": 0} |
| `avgPriceMax` | number | No | Upper bound for avgPrice; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for avgPrice; minimum must not exceed maximum.", "minimum": 0} |
| `totalSalesMin` | number | No | Lower bound for totalSales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for totalSales; minimum must not exceed maximum.", "minimum": 0} |
| `totalSalesMax` | number | No | Upper bound for totalSales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for totalSales; minimum must not exceed maximum.", "minimum": 0} |
| `catIds` | array | No | Category identifiers obtained from category lookup. | {"type": "array", "description": "Category identifiers obtained from category lookup.", "items": {"type": "integer", "minimum": 0}} |
| `firstOnSaleTimeMin` | string | No | Earliest firstOnSaleTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Earliest firstOnSaleTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |
| `firstOnSaleTimeMax` | string | No | Latest firstOnSaleTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Latest firstOnSaleTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-keyword-search.json request.json
python3 examples/python/run.py temu-keyword-search request.json --dry-run
node examples/javascript/run.mjs temu-keyword-search request.json --dry-run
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

[Complete response definition](../../schemas/temu-keyword-search.response.json) · [Response example](../../examples/responses/temu-keyword-search.json)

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
