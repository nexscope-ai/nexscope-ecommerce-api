# Etsy Product Query API

Query Etsy products with multi-dimensional filters (keyword/URL, price, sales, favorites, reviews, listing date, category, handmade/vintage types, Pick/Bestseller/Raving tags). Trigger when user mentions Etsy products, Etsy listings, Etsy product sourcing, Etsy bestsellers, Etsy handmade, Etsy vintage, Etsy items, or Etsy product query — even if the tool name is not mentioned, as long as the need is to search products, view sales/price/tags, or filter items on Etsy.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/etsy-product-query-v2?view=api&co-from=github-ecommerce-api)

Category: Etsy Marketplace · Data API

## Endpoint

MCP tool: `nexscope_etsy_product_query_v2`

`POST https://api.nexscope.ai/etsy/productQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/etsy-product-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `beginFavorites` | integer | No | Favorite count (start), combined with end value to form the upstream favorites range |  |
| `beginFavoritesWeekly` | integer | No | Weekly new favorites (start), combined with end value to form the upstream favorites_weekly range |  |
| `beginPrice` | number | No | Price (start), combined with end price to form the upstream price range (e.g., 20~100). When only one side is provided, the upstream returns start~ or ~end |  |
| `beginReviews` | integer | No | Review count (start), combined with end value to form the upstream reviews range |  |
| `beginReviewsWeekly` | integer | No | Weekly new reviews (start), combined with end value to form the upstream reviews_weekly range |  |
| `beginSales` | integer | No | Total sales (start), combined with end value to form the upstream sales range |  |
| `beginSalesWeekly` | integer | No | Weekly sales (start), combined with end value to form the upstream sales_weekly range (e.g., 1~100) |  |
| `category` | string | No | Product category ID (single category), see the Category Query API |  |
| `country` | string | No | Shipping country |  |
| `currencyCode` | string | No | Currency code, default USD |  |
| `endFavorites` | integer | No | Favorite count (end) |  |
| `endFavoritesWeekly` | integer | No | Weekly new favorites (end) |  |
| `endPrice` | number | No | Price (end), combined with start price to form the upstream price range |  |
| `endReviews` | integer | No | Review count (end) |  |
| `endReviewsWeekly` | integer | No | Weekly new reviews (end) |  |
| `endSales` | integer | No | Total sales (end) |  |
| `endSalesWeekly` | integer | No | Weekly sales (end) |  |
| `isBestsell` | integer | No | Whether the product is a bestseller |  |
| `isPick` | integer | No | Whether the product is a Pick item |  |
| `isRaving` | integer | No | Whether the product is a Raving item |  |
| `listedTime` | string | No | Listing time no earlier than this date (YYYY-MM-DD) |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Items per page, default 20, max 100, recommended not to exceed 50 |  |
| `productType` | string | No | Product type, comma-separated for multiple: 1=Handmade 2=Vintage 3=Digital 4=Custom 9=Other |  |
| `searchKey` | string | No | Search keyword or Etsy product URL |  |
| `sortBy` | integer | No | Sort field (corresponds to upstream sort_by, values 1~6) |  |
| `sortDesc` | integer | No | Sort direction (corresponds to upstream desc). Schema example: descending 1, ascending 2 (encoding differs from store query's sortDesc) |  |
| `status` | integer | No | Product status (example: 1=active, 0=inactive) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/etsy-product-query-v2.json request.json
python3 examples/python/run.py etsy-product-query-v2 request.json --dry-run
node examples/javascript/run.mjs etsy-product-query-v2 request.json --dry-run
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

[Complete response definition](../../schemas/etsy-product-query-v2.response.json) · [Response example](../../examples/responses/etsy-product-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "columns": [],
    "costToken": 1,
    "productNum": 1,
    "products": [
      {
        "favorites": 1,
        "favoritesWeekly": 1,
        "imageUrl": "https://example.com/image.jpg",
        "isBestsell": 1,
        "isPick": 1,
        "isRaving": 1,
        "price": 1,
        "productUrl": "https://example.com/image.jpg",
        "reviews": 1,
        "reviewsWeekly": 1,
        "salesTotal": 1,
        "salesWeekly": 1,
        "status": 1
      }
    ]
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
