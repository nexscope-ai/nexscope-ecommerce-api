# Amazon Product Database Search API

Advanced Amazon product search and filtering powered by Nexscope data, supporting multi-dimensional criteria including category, price, monthly sales, keywords, BSR rank, review count, rating, package dimensions, weight, fulfillment type, and more. Trigger when users mention Nexscope product selection, Amazon product search, advanced product selection, BSR filtering, sales rank filtering, keyword-based product discovery, category search, competitor screening, niche product discovery, historical rank filtering, or similar terms. Even if the user does not explicitly mention "Nexscope," trigger this skill whenever the request involves multi-criteria Amazon product search, sales-metric-based filtering, or advanced product selection beyond simple keyword search.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-product-database-search-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_product_database_search_v2`

`POST https://api.nexscope.ai/amazon/productDatabaseSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-product-database-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `domain` | string | Yes | Amazon domain ID: 1=United States, 2=United Kingdom, 3=Germany, 4=France, 5=Japan, 6=Canada, 8=Italy, 9=Spain, 10=India, 11=Mexico |  |
| `keyword` | string | No | Title keyword (case-insensitive; spaces mean AND tokenization; wrap keywords containing spaces in double quotes; prefix - for exclusion; & symbol is replaced with space; up to 50 keywords, max 1000 characters) |  |
| `rootCategory` | array | No | Root category IDs (up to 50), only include products in these root categories |  |
| `rootCategoryNames` | array | No | Root category names (up to 50), used when rootCategory is empty; the system automatically looks up corresponding category IDs |  |
| `categoriesInclude` | array | No | Subcategory IDs to include only (up to 50), only include products directly listed in these subcategories |  |
| `categoriesIncludeNames` | array | No | Subcategory names to include (up to 50), used when categoriesInclude is empty; the system automatically looks up corresponding category IDs. Supports full category paths (separated by : or >) for more accurate results |  |
| `categoriesExclude` | array | No | Subcategory IDs to exclude (up to 50) |  |
| `categoriesExcludeNames` | array | No | Subcategory names to exclude (up to 50), used when categoriesExclude is empty; the system automatically looks up corresponding category IDs. Supports full category paths for more accurate results |  |
| `currentSalesGte` | integer | No | Current sales rank range (lower value = better ranking) (lower bound) |  |
| `currentSalesLte` | integer | No | Current sales rank range (lower value = better ranking) (upper bound) |  |
| `avg90SalesGte` | integer | No | 90-day average sales rank range (lower bound) |  |
| `avg90SalesLte` | integer | No | 90-day average sales rank range (upper bound) |  |
| `deltaPercent90SalesGte` | integer | No | 90-day sales rank change percentage range (lower bound) |  |
| `deltaPercent90SalesLte` | integer | No | 90-day sales rank change percentage range (upper bound) |  |
| `monthlySoldGte` | integer | No | Units sold / monthly sales range (lower bound) |  |
| `monthlySoldLte` | integer | No | Units sold / monthly sales range (upper bound) |  |
| `srAvgGte` | integer | No | Historical sales rank range (positive integer, lower value = better ranking, used for the month specified by srAvgMonth) (lower bound) |  |
| `srAvgLte` | integer | No | Historical sales rank range (positive integer, lower value = better ranking, used for the month specified by srAvgMonth) (upper bound) |  |
| `srAvgMonth` | string | No | Historical sales rank - selected month (format: YYYYMM, e.g., 202511 for November 2025, within the last 36 months) |  |
| `currentNewGte` | integer | No | Current new price range (in minor currency unit) (lower bound) |  |
| `currentNewLte` | integer | No | Current new price range (in minor currency unit) (upper bound) |  |
| `currentBuyBoxShippingGte` | integer | No | Current Buy Box price with shipping range (in minor currency unit) (lower bound) |  |
| `currentBuyBoxShippingLte` | integer | No | Current Buy Box price with shipping range (in minor currency unit) (upper bound) |  |
| `currentCountReviewsGte` | integer | No | Current review count range (lower bound) |  |
| `currentCountReviewsLte` | integer | No | Current review count range (upper bound) |  |
| `currentRatingGte` | number | No | Current rating range (0.0-5.0) (lower bound) |  |
| `currentRatingLte` | number | No | Current rating range (0.0-5.0) (upper bound) |  |
| `packageLengthGte` | integer | No | Package length range (mm) (lower bound) |  |
| `packageLengthLte` | integer | No | Package length range (mm) (upper bound) |  |
| `packageWidthGte` | integer | No | Package width range (mm) (lower bound) |  |
| `packageWidthLte` | integer | No | Package width range (mm) (upper bound) |  |
| `packageHeightGte` | integer | No | Package height range (mm) (lower bound) |  |
| `packageHeightLte` | integer | No | Package height range (mm) (upper bound) |  |
| `packageWeightGte` | integer | No | Package weight range (grams) (lower bound) |  |
| `packageWeightLte` | integer | No | Package weight range (grams) (upper bound) |  |
| `brand` | array | No | Brand (OR match) |  |
| `color` | array | No | Color (OR match), filter products with specified colors |  |
| `size` | array | No | Size (OR match), filter products with specified sizes |  |
| `availableDateGte` | string | No | Product listing time range (date format: yyyy-MM-dd) (lower bound) |  |
| `availableDateLte` | string | No | Product listing time range (date format: yyyy-MM-dd) (upper bound) |  |
| `buyBoxIsAmazon` | boolean | No | Whether the Buy Box seller is Amazon |  |
| `buyBoxIsFBA` | boolean | No | Whether the Buy Box is FBA |  |
| `isHazMat` | boolean | No | Whether it is hazardous material |  |
| `variationCountGte` | integer | No | Variation count range (lower bound) |  |
| `variationCountLte` | integer | No | Variation count range (upper bound) |  |
| `currentCountNewGte` | integer | No | Current new offer count range (lower bound) |  |
| `currentCountNewLte` | integer | No | Current new offer count range (upper bound) |  |
| `outOfStockPercentage90Gte` | integer | No | 90-day out-of-stock percentage range (lower bound) |  |
| `outOfStockPercentage90Lte` | integer | No | 90-day out-of-stock percentage range (upper bound) |  |
| `singleVariation` | boolean | No | Return only one variation; when set to true, multi-variation products will only return one variation |  |
| `productType` | array | No | Product type filter (default [0,1,2]): 0=standard product, 1=downloadable product, 2=eBook, 5=variant parent ASIN |  |
| `history` | integer | No | Whether to include historical data / historical sales in the response (1=include, 0=exclude, default 0) |  |
| `rating` | integer | No | Whether to fetch rating info (1=fetch, 0=do not fetch, default 1) |  |
| `page` | integer | No | Page number (starting from 1, default 1) |  |
| `perPage` | integer | No | Maximum results per page (min 50, max 100, default 50) |  |
| `sort` | array | No | Up to 3 sort rules, each with fieldName and sortDirection (asc or desc); supported fields: availableDate, currentSales, monthlySold, currentRating, currentCountReviews, currentBuyBoxShipping, currentNew |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-product-database-search-v2.json request.json
python3 examples/python/run.py amazon-product-database-search-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-product-database-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "domain": "1",
  "perPage": 50,
  "page": 1,
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/amazon-product-database-search-v2.response.json) · [Response example](../../examples/responses/amazon-product-database-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "perPage": 1,
    "currentPage": 1,
    "totalCount": 1,
    "columns": [],
    "costToken": 1,
    "products": [
      {
        "asin": "B072MQ5BRX",
        "price": 1,
        "primePrice": 1,
        "salesRank": 1,
        "salesRank30": 1,
        "salesRank90": 1,
        "salesRank180": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "monthlySalesUnits1MonthAgo": 1,
        "monthlySalesUnits2MonthsAgo": 1,
        "monthlySalesUnits3MonthsAgo": 1,
        "monthlySalesUnits4MonthsAgo": 1,
        "monthlySalesUnits5MonthsAgo": 1,
        "monthlySalesUnits6MonthsAgo": 1,
        "monthlySalesUnits7MonthsAgo": 1,
        "monthlySalesUnits8MonthsAgo": 1,
        "monthlySalesUnits9MonthsAgo": 1,
        "monthlySalesUnits10MonthsAgo": 1,
        "monthlySalesUnits11MonthsAgo": 1,
        "monthlySalesUnits12MonthsAgo": 1,
        "rating": 1,
        "ratings": 1,
        "reviewCount": 1,
        "availableDate": "2026-01-01 00:00:00",
        "lastUpdate": "2026-01-01 00:00:00",
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "asinUrl": "https://www.amazon.com/dp/B072MQ5BRX",
        "categoryTreeId": "example-id",
        "rootCategory": 1,
        "subcategories": [],
        "buyBoxSellerId": "example-id",
        "sellerNum": 1,
        "parentAsin": "B072MQ5BRX",
        "variationNum": 1,
        "packageLength": 1,
        "packageWidth": 1,
        "packageHeight": 1,
        "packageQuantity": 1,
        "itemLength": 1,
        "itemWidth": 1,
        "itemHeight": 1,
        "isAdultProduct": false,
        "isHazmat": false,
        "referralFeePercentage": 1,
        "fbaFees": 1,
        "profit": 1,
        "urlSlug": "example-product"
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
