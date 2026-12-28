# Etsy Store Query API

Search Etsy stores using keyword, category, country, status, performance, and date filters.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/etsy-store-query-v2?view=api&co-from=github-ecommerce-api)

Category: Etsy Marketplace · Data API

## Endpoint

MCP tool: `nexscope_etsy_store_query_v2`

`POST https://api.nexscope.ai/etsy/storeQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/etsy-store-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKey` | string | No | Store name, keyword, or Etsy store URL. |  |
| `category` | string | No | Primary store category. |  |
| `country` | string | No | Store country or region. |  |
| `status` | integer | No | Store status: 1 active, 0 inactive. |  |
| `isRaving` | integer | No | Raving store flag: 1 yes. |  |
| `isStar` | integer | No | Star store flag: 1 yes. |  |
| `beginFavorites` | integer | No | Minimum total favorites. |  |
| `endFavorites` | integer | No | Maximum total favorites. |  |
| `beginFavoritesWeekly` | integer | No | Minimum weekly favorites. |  |
| `endFavoritesWeekly` | integer | No | Maximum weekly favorites. |  |
| `beginReviews` | integer | No | Minimum total reviews. |  |
| `endReviews` | integer | No | Maximum total reviews. |  |
| `beginReviewsWeekly` | integer | No | Minimum weekly reviews. |  |
| `endReviewsWeekly` | integer | No | Maximum weekly reviews. |  |
| `beginSales` | integer | No | Minimum total sales. |  |
| `endSales` | integer | No | Maximum total sales. |  |
| `beginSalesWeekly` | integer | No | Minimum weekly sales. |  |
| `endSalesWeekly` | integer | No | Maximum weekly sales. |  |
| `beginStoreOpenedAt` | string | No | Opening date range start in YYYY-MM-DD format. |  |
| `endStoreOpenedAt` | string | No | Opening date range end in YYYY-MM-DD format. |  |
| `sortBy` | integer | No | Sort field: 8 total sales, 9 weekly sales, 10 reviews, 11 favorites. |  |
| `sortDesc` | integer | No | Sort direction: 1 descending, 0 ascending. |  |
| `page` | integer | No | Page number starting from 1. |  |
| `pageSize` | integer | No | Items per page from 1 to 100. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/etsy-store-query-v2.json request.json
python3 examples/python/run.py etsy-store-query-v2 request.json --dry-run
node examples/javascript/run.mjs etsy-store-query-v2 request.json --dry-run
```

### Published request example

```json
{
  "page": 1,
  "searchKey": "Lewshop1",
  "pageSize": 20
}
```

## Response

[Complete response definition](../../schemas/etsy-store-query-v2.response.json) · [Response example](../../examples/responses/etsy-store-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "storeNum": 1,
    "stores": [
      {
        "storeId": "123456",
        "storeName": "Lewshop1",
        "storeUrl": "https://www.etsy.com/shop/Lewshop1",
        "country": [],
        "category": [],
        "salesTotal": 1,
        "salesWeekly": 1,
        "reviews": 1,
        "favorites": 1,
        "rating": 4.8,
        "status": 1
      }
    ],
    "columns": [],
    "costToken": 3600
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
