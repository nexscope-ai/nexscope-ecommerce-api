# Amazon Broad Product Search API

Use Nexscope data to search and filter Amazon products, supporting multi-dimensional criteria including price, monthly sales, BSR ranking, gross margin, ratings, fulfillment method, badges, seller origin, and more across multiple Amazon marketplaces. Trigger when the user mentions Amazon product selection research, product filtering, sales filtering, product discovery, BSR analysis, niche product discovery, competitor analysis, market opportunity assessment, product-level market size estimation, gross margin screening, Nexscope product selection, Amazon product selection, sales filtering, BSR analysis, profit screening, market analysis, product selection tool. Even if the user does not explicitly mention "Nexscope", if their need involves filtering and analyzing Amazon product-level data for product selection, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-broad-product-search-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_broad_product_search_v2`

`POST https://api.nexscope.ai/amazon/broadProductSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-broad-product-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `chatId` | string | No | Chat ID, maxLength 1000 |  |
| `uid` | string | No | User ID, maxLength 1000 |  |
| `requestId` | string | No | Push ID, maxLength 1000 |  |
| `teamId` | string | No | Team ID, maxLength 1000 |  |
| `keyword` | string | No | Search keyword; translate to the corresponding country's language whenever possible, e.g. use English keywords for the US, German keywords for Germany, etc.; maxLength 10240 |  |
| `matchType` | integer | No | Match type: 1 = phrase match (default), 2 = fuzzy match, 3 = exact match |  |
| `excludeKeywords` | string | No | Exclude keywords; maxLength 10240 |  |
| `marketplace` | string | No | Marketplace site code, default US. Only US, UK, DE, FR, JP, CA, IT, ES, MX, IN are allowed (must match this enum; AU, TR, and other unlisted sites are not supported) |  |
| `nodeLabel` | string | No | Amazon category name; maxLength 1000 |  |
| `nodeIdPath` | string | No | Amazon category node ID; maxLength 1000 |  |
| `filterSubNode` | boolean | No | Whether to filter subcategory nodes; only effective when nodeLabel or nodeIdPath has a value; pass JSON boolean true / false |  |
| `dataSnapshotMonth` | string | No | Product data snapshot month, format yyyyMM (e.g. 202412 for December 2024 data snapshot), or nearly for last 30 days real-time data. Default: nearly. Used for historical analysis and period comparison; only supports existing historical snapshots, future dates are not supported; maxLength 1000 |  |
| `minPrice` | number | No | Minimum price (>= 0) |  |
| `maxPrice` | number | No | Maximum price (>= 0) |  |
| `minProfit` | number | No | Minimum gross margin, unit % (1-100) |  |
| `maxProfit` | number | No | Maximum gross margin, unit % (1-100) |  |
| `minRevenue` | number | No | Minimum monthly sales revenue (>= 0) |  |
| `maxRevenue` | number | No | Maximum monthly sales revenue (>= 0) |  |
| `minFba` | number | No | Minimum FBA shipping fee (>= 0) |  |
| `maxFba` | number | No | Maximum FBA shipping fee (>= 0) |  |
| `minUnits` | integer | No | Minimum monthly sales volume (>= 0) |  |
| `maxUnits` | integer | No | Maximum monthly sales volume (>= 0) |  |
| `minAmzUnit` | integer | No | Minimum variant last-30-day sales volume (only supported when dataSnapshotMonth is a "last 30 days" type query); minimum 0 |  |
| `maxAmzUnit` | integer | No | Maximum variant last-30-day sales volume (only supported for last 30 days queries); minimum 0 |  |
| `minUnitsGrowthRate` | number | No | Minimum monthly sales volume growth rate, unit % |  |
| `maxUnitsGrowthRate` | number | No | Maximum monthly sales volume growth rate, unit % |  |
| `minBsr` | integer | No | Lowest main category BSR rank |  |
| `maxBsr` | integer | No | Highest main category BSR rank |  |
| `minBsrGrowthRate` | number | No | Minimum BSR growth rate, unit % |  |
| `maxBsrGrowthRate` | number | No | Maximum BSR growth rate, unit % |  |
| `minBsrGrowthCount` | integer | No | Minimum BSR growth count |  |
| `maxBsrGrowthCount` | integer | No | Maximum main category BSR growth count |  |
| `minSubNodeBsrRank` | integer | No | Lowest subcategory BSR rank (requires filterSubNode = true) |  |
| `maxSubNodeBsrRank` | integer | No | Highest subcategory BSR rank (requires filterSubNode = true) |  |
| `minRating` | number | No | Minimum rating value (0-5) |  |
| `maxRating` | number | No | Maximum rating value (0-5), 3.8-4.3 is the product improvement opportunity range |  |
| `minRatings` | integer | No | Minimum review count (0-10000) |  |
| `maxRatings` | integer | No | Maximum review count (0-10000) |  |
| `minRatingsGrowthCount` | integer | No | Minimum monthly new review count (>= 0) |  |
| `maxRatingsGrowthCount` | integer | No | Maximum monthly new review count (>= 0) |  |
| `minListingQualityScore` | number | No | Minimum Listing page quality score (>= 0) |  |
| `maxListingQualityScore` | number | No | Maximum Listing page quality score (>= 0) |  |
| `minVariations` | integer | No | Minimum number of variations |  |
| `maxVariations` | integer | No | Maximum number of variations |  |
| `minWeights` | number | No | Minimum weight (>= 0) |  |
| `maxWeights` | number | No | Maximum weight (>= 0) |  |
| `weightUnit` | string | No | Weight unit: g, kg, oz, lb. This field must be specified if the parameters include weight filtering |  |
| `dimensionType` | string | No | Package dimension type (codes vary by site, see below) |  |
| `minSellers` | integer | No | Minimum number of sellers |  |
| `maxSellers` | integer | No | Maximum number of sellers |  |
| `badgeBestSeller` | string | No | Best Seller badge filter: Y, N, or empty (all) |  |
| `badgeAmazonsChoice` | string | No | Amazon's Choice badge filter: Y, N, or empty (all) |  |
| `badgeNewRelease` | string | No | New Release badge filter: Y, N, or empty (all) |  |
| `fulfillment` | string | No | Fulfillment method: single select AMZ / FBA / FBM, or multi-select such as AMZ,FBA, FBA,FBM, AMZ,FBA,FBM, etc.; multiple conditions use comma separation; empty means no limit |  |
| `showVariation` | string | No | Whether to query variants: Y or N, default N |  |
| `hideUnlistedProduct` | boolean | No | Whether to hide delisted products, default true |  |
| `listedWithinLastMonths` | integer | No | Time since listing (months), only allowed: 1, 3, 6, 12, 24 (must match these enum values; do not pass other integers) |  |
| `sellerNation` | string | No | Seller location code (e.g. US, CN, HK), multiple conditions comma-separated, default no limit |  |
| `includeSellers` | string | No | Include sellers; maxLength 10240 |  |
| `excludeSellers` | string | No | Exclude sellers; maxLength 10240 |  |
| `includeBrands` | string | No | Include brands; maxLength 10240 |  |
| `excludeBrands` | string | No | Exclude brands; maxLength 10240 |  |
| `order` | object | No | Optional sort configuration. When supplied, both field and desc are required. Omit to sort by total_units descending. |  |
| `order.field` | string | No | Required with order. Sort field: total_units, total_amount, bsr_rank, price, rating, reviews, profit, reviews_rate, available_date, questions, total_units_growth, total_amount_growth, reviews_increasement, bsr_rank_cv, bsr_rank_cr, amz_unit. An empty string disables business-field sorting. |  |
| `order.desc` | string | No | Required with order. Use the string "true" for descending or "false" for ascending. |  |
| `page` | integer | No | Page number, starting from 1, default 1 |  |
| `size` | integer | No | Results per page (10-100), default 20. page * size must not exceed 2000. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-broad-product-search-v2.json request.json
python3 examples/python/run.py amazon-broad-product-search-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-broad-product-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "size": 20,
  "keyword": "phone case",
  "matchType": 1,
  "marketplace": "US",
  "page": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-broad-product-search-v2.response.json) · [Response example](../../examples/responses/amazon-broad-product-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "asin": "B072MQ5BRX",
        "asinUrl": "B072MQ5BRX",
        "imageUrl": "https://example.com/image.jpg",
        "price": 1,
        "averagePrice": 1,
        "primePrice": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "monthlySalesUnitsGrowthRate": 1,
        "bsr": 1,
        "bsrGrowthRate": 1,
        "rating": 1,
        "ratings": 1,
        "ratingsRate": 1,
        "profit": 1,
        "fba": 1,
        "sellerNum": 1,
        "sellerId": "example-id",
        "brandUrl": "https://example.com/image.jpg",
        "availableDate": "2026-01-01",
        "availableDateString": "2026-01-01",
        "variationNum": 1,
        "variant30DayUnits": 1,
        "variant30DayRevenue": 1,
        "variant30DayUpdatedAt": "2026-01-01",
        "listingQualityScore": 1,
        "deliveryPrice": 1,
        "nodeId": 1,
        "badge": {},
        "subcategories": [],
        "keyword": "phone case"
      }
    ],
    "columns": [],
    "keyword": "phone case",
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
