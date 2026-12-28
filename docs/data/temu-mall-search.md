# Nexscope Temu Shop Search API

Shop Search using Nexscope Temu data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-mall-search?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_mall_search`

`POST https://api.nexscope.ai/temu/mallSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-mall-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `regionId` | integer | No | Temu region from sites[].regionId; never siteId. | {"description": "Temu region from sites[].regionId; never siteId.", "minimum": 1, "default": 211, "type": "integer"} |
| `page` | integer | No | Page number. | {"description": "Page number.", "minimum": 1, "default": 1, "type": "integer"} |
| `size` | integer | No | Items per page; page times size must not exceed 10000. | {"default": 20, "minimum": 1, "description": "Items per page; page times size must not exceed 10000.", "maximum": 200, "type": "integer"} |
| `keyword` | string | No | User keyword; preserve the supplied language. | {"maxLength": 300, "type": "string", "description": "User keyword; preserve the supplied language."} |
| `sort` | string | No | Confirmed provider sort field; omit when unnecessary. | {"maxLength": 100, "type": "string", "description": "Confirmed provider sort field; omit when unnecessary."} |
| `order` | string | No | Sort direction, case-insensitive. | {"pattern": "^([aA][sS][cC]\|[dD][eE][sS][cC])$", "type": "string", "description": "Sort direction, case-insensitive."} |
| `catIds` | array | No | Category identifiers obtained from category lookup. | {"type": "array", "description": "Category identifiers obtained from category lookup.", "items": {"type": "integer", "minimum": 0}} |
| `hostingMode` | integer | No | 1 fully managed, 2 semi-managed. | {"enum": [1, 2], "type": "integer", "description": "1 fully managed, 2 semi-managed."} |
| `mallSoldMin` | integer | No | Lower bound for mallSold; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for mallSold; minimum must not exceed maximum.", "minimum": 0} |
| `mallSoldMax` | integer | No | Upper bound for mallSold; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for mallSold; minimum must not exceed maximum.", "minimum": 0} |
| `reviewNumMin` | integer | No | Lower bound for reviewNum; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for reviewNum; minimum must not exceed maximum.", "minimum": 0} |
| `reviewNumMax` | integer | No | Upper bound for reviewNum; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for reviewNum; minimum must not exceed maximum.", "minimum": 0} |
| `goodsNumMin` | integer | No | Lower bound for goodsNum; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for goodsNum; minimum must not exceed maximum.", "minimum": 0} |
| `goodsNumMax` | integer | No | Upper bound for goodsNum; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for goodsNum; minimum must not exceed maximum.", "minimum": 0} |
| `followerNumMin` | integer | No | Lower bound for followerNum; minimum must not exceed maximum. | {"type": "integer", "description": "Lower bound for followerNum; minimum must not exceed maximum.", "minimum": 0} |
| `followerNumMax` | integer | No | Upper bound for followerNum; minimum must not exceed maximum. | {"type": "integer", "description": "Upper bound for followerNum; minimum must not exceed maximum.", "minimum": 0} |
| `mallSalesMin` | number | No | Lower bound for mallSales; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for mallSales; minimum must not exceed maximum.", "minimum": 0} |
| `mallSalesMax` | number | No | Upper bound for mallSales; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for mallSales; minimum must not exceed maximum.", "minimum": 0} |
| `avgPriceMin` | number | No | Lower bound for avgPrice; minimum must not exceed maximum. | {"type": "number", "description": "Lower bound for avgPrice; minimum must not exceed maximum.", "minimum": 0} |
| `avgPriceMax` | number | No | Upper bound for avgPrice; minimum must not exceed maximum. | {"type": "number", "description": "Upper bound for avgPrice; minimum must not exceed maximum.", "minimum": 0} |
| `mallStarMin` | number | No | Lower bound for mallStar; minimum must not exceed maximum. | {"description": "Lower bound for mallStar; minimum must not exceed maximum.", "minimum": 0, "maximum": 5, "type": "number"} |
| `mallStarMax` | number | No | Upper bound for mallStar; minimum must not exceed maximum. | {"description": "Upper bound for mallStar; minimum must not exceed maximum.", "minimum": 0, "maximum": 5, "type": "number"} |
| `mallOpenTimeMin` | string | No | Earliest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Earliest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |
| `mallOpenTimeMax` | string | No | Latest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum. | {"maxLength": 40, "description": "Latest mallOpenTime in ISO-8601 date-time; minimum must not exceed maximum.", "format": "date-time", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-mall-search.json request.json
python3 examples/python/run.py temu-mall-search request.json --dry-run
node examples/javascript/run.mjs temu-mall-search request.json --dry-run
```

### Published request example

```json
{
  "regionId": 211,
  "page": 1,
  "size": 3,
  "mallStarMin": 4
}
```

## Response

[Complete response definition](../../schemas/temu-mall-search.response.json) · [Response example](../../examples/responses/temu-mall-search.json)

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
