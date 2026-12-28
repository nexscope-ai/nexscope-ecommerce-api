# Temu Store Source Query API

Filter Temu stores by multiple dimensions (store name/ID, country site, backend category, fully-managed/semi-managed, total/weekly/monthly sales and revenue, rating, reviews, followers, product count, store opening time, etc.). Trigger when users mention Temu store, Temu store analysis, Temu seller, Temu store ranking, Temu semi-managed store, Temu revenue, temu stores, Temu store query. Even if the user does not mention the tool name, trigger this skill whenever they are looking for stores on Temu, filtering store data, or analyzing store performance.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-store-source-query-v2?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_store_source_query_v2`

`POST https://api.nexscope.ai/temu/storeSourceQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-store-source-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKey` | string | No | Store name or ID keyword |  |
| `siteId` | string | No | Nexscope Temu country site ID, multiple separated by commas (e.g., 100; omit to query all sites) |  |
| `category` | string | No | Backend category ID, multiple separated by commas |  |
| `isLocal` | string | No | Whether semi-managed: 0=fully managed, 1=semi-managed |  |
| `orderTotalMin` | integer | No | Total sales range (start) |  |
| `orderTotalMax` | integer | No | Total sales range (end) |  |
| `orderWeekMin` | integer | No | Weekly sales range (start) |  |
| `orderWeekMax` | integer | No | Weekly sales range (end) |  |
| `orderMonthMin` | integer | No | Monthly sales range (start) |  |
| `orderMonthMax` | integer | No | Monthly sales range (end) |  |
| `totalRevenueMin` | number | No | Total revenue range (USD, start) |  |
| `totalRevenueMax` | number | No | Total revenue range (USD, end) |  |
| `weekRevenueMin` | number | No | Weekly revenue range (USD, start) |  |
| `weekRevenueMax` | number | No | Weekly revenue range (USD, end) |  |
| `monthRevenueMin` | number | No | Monthly revenue range (USD, start) |  |
| `monthRevenueMax` | number | No | Monthly revenue range (USD, end) |  |
| `ratingMin` | number | No | Rating range (start) |  |
| `ratingMax` | number | No | Rating range (end) |  |
| `reviewNumMin` | integer | No | Review count range (start) |  |
| `reviewNumMax` | integer | No | Review count range (end) |  |
| `followerNumMin` | integer | No | Follower count range (start) |  |
| `followerNumMax` | integer | No | Follower count range (end) |  |
| `productNumMin` | integer | No | Product count range (start) |  |
| `productNumMax` | integer | No | Product count range (end) |  |
| `listedTimeBegin` | string | No | Store opening date range (start) |  |
| `listedTimeEnd` | string | No | Store opening date range (end) |  |
| `sortBy` | string | No | Sort field+direction: order_week_count-0 (weekly sales descending, default), order_count-0, total_revenue-0, rating-0 |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Items per page, max 100 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-store-source-query-v2.json request.json
python3 examples/python/run.py temu-store-source-query-v2 request.json --dry-run
node examples/javascript/run.mjs temu-store-source-query-v2 request.json --dry-run
```

### Published request example

```json
{
  "page": 1,
  "searchKey": "phone case",
  "pageSize": 20
}
```

## Response

[Complete response definition](../../schemas/temu-store-source-query-v2.response.json) · [Response example](../../examples/responses/temu-store-source-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "storeNum": 1,
    "stores": [
      {
        "storeId": "example-id",
        "siteId": "100",
        "logoUrl": "https://example.com/image.jpg",
        "orderTotal": 1,
        "orderWeek": 1,
        "orderMonth": 1,
        "totalRevenue": 1,
        "weekRevenue": 1,
        "monthRevenue": 1,
        "rating": 4.8,
        "reviewNum": 1,
        "followerNum": 1,
        "productNum": 1,
        "categoriesCn": [],
        "categories": [],
        "isLocal": 0
      }
    ],
    "columns": []
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
