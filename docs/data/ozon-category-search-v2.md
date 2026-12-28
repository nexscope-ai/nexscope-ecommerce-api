# Ozon Category Search API

Nexscope Ozon category product search: fetches the product list for a given Ozon category ID, returning category-level aggregates (total sales, total revenue, average price, average rating, seasonality) and per-product sales, price, rating, review count, brand, seller, and fulfillment method. Use for category selection analysis, category bestseller mining, category capacity and price band analysis, seasonality assessment. Trigger when the user mentions Ozon category products, Ozon category analysis, Ozon category selection, Ozon category bestsellers, Ozon category total sales, Ozon category average price, Ozon category search, Ozon category products, category best-sellers, category analysis. Also trigger when the intent is to view products and category-level summary data within an Ozon category, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-category-search-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_category_search_v2`

`POST https://api.nexscope.ai/ozon/categorySearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-category-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `categoryId` | string | Yes | Ozon category ID, obtained from Ozon category documentation or other Nexscope Ozon tools. Format like 15621032_15621049_115951147 (multi-level categories joined by _) |  |
| `page` | object | Yes | Pagination & sorting: {page, pageSize, orders[]} |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20, maximum 20 (exceeding returns errcode 1002) |  |
| `page.orders` | array | No | Sort rules, elements {field, direction} (both required); direction takes DESC (descending) / ASC (ascending). Common sort fields: sales, price, revenue, reviewRating |  |
| `date` | string | No | Query historical month, format yyyy-MM (e.g., 2026-02); defaults to last 30 days if omitted |  |
| `fulfillment` | string | No | Fulfillment method filter, fixed options: FBO, FBS, RFBS, FBP, OZON; queries all if omitted. Note: single string, not an array |  |
| `uId` | string | No | User ID (max 1000) |  |
| `memberId` | string | No | Member ID (a unique member identifier; a user can belong to multiple teams; data is attributed to memberId, max 1000) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-category-search-v2.json request.json
python3 examples/python/run.py ozon-category-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-category-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "categoryId": "15621042_17028650_97011",
  "page": {
    "page": 1,
    "pageSize": 10
  },
  "date": "2026-01"
}
```

## Response

[Complete response definition](../../schemas/ozon-category-search-v2.response.json) · [Response example](../../examples/responses/ozon-category-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "id": "example-id",
    "total": 1,
    "totalSales": 1,
    "totalRevenue": 1,
    "avgPrice": 1,
    "rating": 1,
    "startDate": "2026-01-01",
    "endDate": "2026-01-01",
    "sellerType": {},
    "categoryInfo": {
      "fullCategoryId": [],
      "category": {}
    },
    "data": [
      {
        "sku": 1,
        "productId": 1,
        "price": 1,
        "sales": 1,
        "monthlySalesUnits": 1,
        "revenue": 1,
        "monthlySalesRevenue": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "fulfillment": [],
        "imageUrl": "https://example.com/image.jpg",
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "categoryInfo": {}
      }
    ],
    "products": [
      {
        "sku": 1,
        "productId": 1,
        "price": 1,
        "sales": 1,
        "monthlySalesUnits": 1,
        "revenue": 1,
        "monthlySalesRevenue": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "fulfillment": [],
        "imageUrl": "https://example.com/image.jpg",
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "categoryInfo": {}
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
