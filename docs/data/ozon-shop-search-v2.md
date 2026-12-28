# Ozon Shop Search API

Nexscope Ozon shop product search: fetches the product list of an Ozon shop (seller) by shop ID, returning each product's 30-day sales, price, rating, weight, fulfillment method (FBO/FBS), seller type (local/cross-border), return/cancellation rate, and the shop's total 30-day sales. Use for competitor shop product analysis, shop bestseller mining, seller product structure analysis. Trigger when the user mentions Ozon shop products, Ozon seller product list, competitor shop analysis, Ozon shop bestsellers, Ozon seller analysis, Nexscope Ozon shop search, Ozon shop search, Ozon seller products, competitor shop analysis, Ozon store products. Also trigger when the intent is to view an Ozon shop/seller's products and sales data, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-shop-search-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_shop_search_v2`

`POST https://api.nexscope.ai/ozon/shopSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-shop-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `id` | integer | Yes | Shop (seller) ID, i.e., the sellerId returned by other Nexscope Ozon tools; negative values are Ozon platform self-operated sellers (e.g., -2 Ozon Express, -4 Ozon Fresh), positive values are third-party sellers |  |
| `page` | object | Yes | Pagination & sorting: {page, pageSize, orders[]} |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20, maximum 20 (exceeding returns errcode 1002) |  |
| `page.orders` | array | No | Sort rules, elements {field, direction}; direction takes DESC (descending) / ASC (ascending). Common sort fields: sales, price, reviewRating, upTime |  |
| `uId` | string | No | User ID (max 1000) |  |
| `memberId` | string | No | Member ID (a unique member identifier; a user can belong to multiple teams; data is attributed to memberId, max 1000) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-shop-search-v2.json request.json
python3 examples/python/run.py ozon-shop-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-shop-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "id": 1581151,
  "page": {
    "page": 1,
    "pageSize": 10
  }
}
```

## Response

[Complete response definition](../../schemas/ozon-shop-search-v2.response.json) · [Response example](../../examples/responses/ozon-shop-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "totalSales": 1,
    "totalRevenue": 1,
    "dailySales": 1,
    "rating": 1,
    "productCount": 1,
    "fulfillment": {},
    "data": [
      {
        "productId": 1,
        "sku": 1,
        "rating": 1,
        "reviewRating": 1,
        "weight": 1,
        "sales": 1,
        "monthlySalesUnits": 1,
        "upTime": 1,
        "price": 1,
        "imageUrl": "https://example.com/image.jpg",
        "fulfillment": [],
        "sellerType": 1,
        "returnCancellationRate": 1
      }
    ],
    "products": [
      {
        "productId": 1,
        "sku": 1,
        "rating": 1,
        "reviewRating": 1,
        "weight": 1,
        "sales": 1,
        "monthlySalesUnits": 1,
        "upTime": 1,
        "price": 1,
        "imageUrl": "https://example.com/image.jpg",
        "fulfillment": [],
        "sellerType": 1,
        "returnCancellationRate": 1
      }
    ],
    "hasNextPage": false,
    "columns": [],
    "costTime": 1,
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
