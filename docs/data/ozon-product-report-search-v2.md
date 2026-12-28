# Ozon Product Report Search API

Nexscope Ozon product report search: filters Ozon products by multi-dimensional metrics including sales, revenue, sales/revenue growth rate, cart conversion rate, order conversion rate, price, rating, review count, QA count, variant count, page views, gross margin, return/cancellation rate, ad spend share, weight/volume, listing time, brand, seller, fulfillment method, and labels. Returns each product's SKU, title, price (RUB), sales, revenue, lost revenue, conversion rate, rating, reviews, brand, seller, fulfillment method, listing days/months, and complete product report fields. Use for Ozon product selection, competitor product analysis, best-seller mining, price/conversion band filtering. Trigger when the user mentions Ozon product report, Ozon product selection, Ozon product filtering, Ozon product analysis, Ozon best-selling products, Ozon competitor product analysis, Ozon product report, Ozon product screener, filter Ozon products by sales, Ozon best-seller mining, Nexscope Ozon product report. Also trigger when the intent is to filter Ozon products by multiple metrics and view product-level reports, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-product-report-search-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_product_report_search_v2`

`POST https://api.nexscope.ai/ozon/productReportSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-product-report-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `page` | object | Yes | Nonempty pagination and sorting object: {page, pageSize, orders[]}. Omitted nested defaults are not inserted. Ranges accept optional finite bounds and require min <= max; numeric strings and optional null remain backend compatibility extensions. |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20 |  |
| `page.orders` | array | No | Sort rules, elements {field, direction}; direction takes DESC (descending) / ASC (ascending). field is a metric field in the response (e.g., sales, revenue, price, reviewRating, reviewCount, salesRate) |  |
| `skus` | array | No | SKU array (max 10), for precise lookup of specified products |  |
| `keywords` | array | No | Keyword array, filters by product title |  |
| `categoryIds` | array | No | Category ID array (Nexscope category IDs, not category names) |  |
| `sellerName` | array | No | Seller name array |  |
| `brand` | object | No | Brand filter: {brandName: array<string>, type: integer}; type takes 0 include brand, 1 exclude brand, 2 unbranded |  |
| `fulfillment` | array | No | Fulfillment method array, fixed options: OZON, FBO, FBS, RFBS, FBP |  |
| `labels` | array | No | Label array, fixed options: 0 new product, 1 genuine product, 2 best seller |  |
| `creationDate` | integer | No | Listing time filter (months), fixed options: 1 last 30 days, 3 last 90 days, 6 last 180 days, 12 last year, 24 last two years; no filtering if omitted |  |
| `variationsMerge` | integer | No | Whether to merge variants: 0 do not merge, 1 merge |  |
| `searchDate` | string | No | Query date yyyy-MM-dd. Omit for a rolling last-30-days period; provide a date to query the preceding complete historical month (2026-04-01 selects March 2026), not month-to-date. |  |
| `tag` | string | No | Tag word |  |
| `uId` | string | No | User ID |  |
| `memberId` | string | No | Member ID (a unique member identifier; data is attributed to memberId) |  |
| `monthlySales` | object | No | Monthly sales range: {min, max}; either bound may be omitted |  |
| `monthlySalesRate` | object | No | Sales growth-rate range: {min, max}; either bound may be omitted |  |
| `monthlyRevenue` | object | No | Monthly revenue range in RUB: {min, max}; either bound may be omitted |  |
| `price` | object | No | Price range in RUB: {min, max}; either bound may be omitted |  |
| `convToCartPdp` | object | No | Cart conversion-rate range: {min, max}; either bound may be omitted |  |
| `reviewRating` | object | No | Rating range from 0 to 5: {min, max}; either bound may be omitted |  |
| `reviewCount` | object | No | Review-count range: {min, max}; either bound may be omitted |  |
| `questionsAndAnswers` | object | No | Question-and-answer count range: {min, max}; either bound may be omitted |  |
| `variants` | object | No | Variant-count range: {min, max}; either bound may be omitted |  |
| `drr` | object | No | Advertising cost-share range: {min, max}; either bound may be omitted |  |
| `grossMargin` | object | No | Gross-margin range: {min, max}; either bound may be omitted |  |
| `returnCancellationRate` | object | No | Return and cancellation-rate range: {min, max}; either bound may be omitted |  |
| `weight` | object | No | Weight range in grams: {min, max}; either bound may be omitted. The supplier does not specify whether packaging is included. |  |
| `volume` | object | No | Volume range in liters: {min, max}; either bound may be omitted. The supplier does not specify whether this measures the item or parcel. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-product-report-search-v2.json request.json
python3 examples/python/run.py ozon-product-report-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-product-report-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "skus": [
    1664362124
  ],
  "page": {
    "page": 1,
    "pageSize": 20
  }
}
```

## Response

[Complete response definition](../../schemas/ozon-product-report-search-v2.response.json) · [Response example](../../examples/responses/ozon-product-report-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "sku": 1,
        "productId": 1,
        "imageUrl": "https://example.com/image.jpg",
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "sales": 1,
        "monthlySalesUnits": 1,
        "revenue": 1,
        "monthlySalesRevenue": 1,
        "missedRevenue": 1,
        "price": 1,
        "convToCartPdp": 1,
        "orderConversionRate": 1,
        "salesRate": 1,
        "revenueRate": 1,
        "drr": 1,
        "grossMargin": 1,
        "returnCancellationRate": 1,
        "views": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "questionsAndAnswers": 1,
        "variants": 1,
        "fulfillment": [],
        "weight": 1,
        "volume": 1,
        "upTime": 1,
        "upDays": 1,
        "upMonths": 1,
        "brandId": 1,
        "brandUrl": "https://example.com/image.jpg",
        "sellerId": 1,
        "categoryInfo": {
          "fullCategoryId": [],
          "category": {}
        }
      }
    ],
    "products": [
      {
        "sku": 1,
        "productId": 1,
        "imageUrl": "https://example.com/image.jpg",
        "productUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "sales": 1,
        "monthlySalesUnits": 1,
        "revenue": 1,
        "monthlySalesRevenue": 1,
        "missedRevenue": 1,
        "price": 1,
        "convToCartPdp": 1,
        "orderConversionRate": 1,
        "salesRate": 1,
        "revenueRate": 1,
        "drr": 1,
        "grossMargin": 1,
        "returnCancellationRate": 1,
        "views": 1,
        "reviewRating": 1,
        "rating": 1,
        "reviewCount": 1,
        "questionsAndAnswers": 1,
        "variants": 1,
        "fulfillment": [],
        "weight": 1,
        "volume": 1,
        "upTime": 1,
        "upDays": 1,
        "upMonths": 1,
        "brandId": 1,
        "brandUrl": "https://example.com/image.jpg",
        "sellerId": 1,
        "categoryInfo": {
          "fullCategoryId": [],
          "category": {}
        }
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
