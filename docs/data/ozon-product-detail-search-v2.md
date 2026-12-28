# Ozon Product Detail Search API

Nexscope Ozon product detail query: fetches the complete detail of a single Ozon product by SKU, returning title, price (RUB), rating, review count, QA count, total and daily average sales within the stats window, revenue, stock, category ranking, daily sales trend, brand, seller, fulfillment method (FBO/FBS/OZON), weight, and listing time/days/months. Use for single product deep analysis, competitor product teardown, Ozon product selection assessment, listing diagnosis, sales trend and category ranking tracking. Trigger when the user mentions Ozon product detail, Ozon single product analysis, Ozon SKU query, competitor product data, Ozon sales trend, Ozon category ranking, Ozon stock, Ozon listing time, Nexscope Ozon product search, Ozon product detail, Ozon SKU lookup, single product analysis, competitor product teardown, Ozon sales trend, category rank. Also trigger when the intent is to view detailed data of an Ozon product, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-product-detail-search-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_product_detail_search_v2`

`POST https://api.nexscope.ai/ozon/productDetailSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-product-detail-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `sku` | string | Yes | Product SKU (Ozon SKU, e.g., 175924376). This is the sku returned by other Nexscope Ozon tools |  |
| `dateRange` | string | No | Sales/metrics statistics window, default past_30_days. Options: past_7_days / past_30_days / past_60_days / past_90_days / past_180_days / past_365_days |  |
| `uId` | string | No | User ID (max 1000) |  |
| `memberId` | string | No | Member ID (a unique member identifier; a user can belong to multiple teams; data is attributed to memberId, max 1000) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-product-detail-search-v2.json request.json
python3 examples/python/run.py ozon-product-detail-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-product-detail-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "dateRange": "past_30_days",
  "sku": "1664362124"
}
```

## Response

[Complete response definition](../../schemas/ozon-product-detail-search-v2.response.json) · [Response example](../../examples/responses/ozon-product-detail-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "totalSales": 1,
    "dailySales": 1,
    "totalRevenue": 1,
    "stock": 1,
    "startDate": "2026-01-01",
    "endDate": "2026-01-01",
    "salesTrendVOList": [
      {
        "date": "2026-01-01",
        "sales": 1,
        "revenue": 1,
        "price": 1,
        "stock": 1,
        "reviewCount": 1,
        "reviewRating": 1
      }
    ],
    "categoryRanks": [
      {
        "date": "2026-01-01",
        "rank": 1,
        "count": 1
      }
    ],
    "products": [
      {
        "sku": 1,
        "productId": 1,
        "price": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "questionsAndAnswers": 1,
        "brandId": 1,
        "brandUrl": "https://example.com/image.jpg",
        "sellerId": 1,
        "fulfillment": [],
        "upTime": 1,
        "upDays": 1,
        "upMonths": 1,
        "imageUrl": "https://example.com/image.jpg",
        "imageUrls": [],
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "categoryInfo": {
          "category": {
            "level": 1,
            "id": "example-id",
            "pid": "example-id",
            "crossBorderSellable": false,
            "disabled": false
          },
          "fullCategoryId": []
        },
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "weight": 1,
        "grossMargin": 1
      }
    ],
    "data": [
      {
        "sku": 1,
        "productId": 1,
        "price": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "questionsAndAnswers": 1,
        "brandId": 1,
        "brandUrl": "https://example.com/image.jpg",
        "sellerId": 1,
        "fulfillment": [],
        "upTime": 1,
        "upDays": 1,
        "upMonths": 1,
        "imageUrl": "https://example.com/image.jpg",
        "imageUrls": [],
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "categoryInfo": {
          "category": {
            "level": 1,
            "id": "example-id",
            "pid": "example-id",
            "crossBorderSellable": false,
            "disabled": false
          },
          "fullCategoryId": []
        },
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "weight": 1,
        "grossMargin": 1
      }
    ],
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
