# Amazon Product Database API

Nexscope Product Database multi-condition filtering. Filter Amazon products by category, price, sales volume, revenue, reviews, rating, weight, BSR rank, LQS, seller type, and more across 10 marketplaces. Trigger when users mention Amazon product selection, product database filtering, BSR rank filtering, category-based product discovery, high-rating low-competition products, FBA product search, Amazon product discovery, or similar terms. Even if the user does not explicitly mention "Nexscope" or "product database," trigger this skill whenever the request involves filtering Amazon products by multiple criteria or discovering potential products.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-product-database-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_product_database_v2`

`POST https://api.nexscope.ai/amazon/productDatabaseV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-product-database-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Target marketplace code. Options: us, uk, de, in, ca, fr, it, es, mx, jp |  |
| `includeKeywords` | string | No | Keywords to include in title/ASIN, comma-separated, up to 100 items, max 50 chars each |  |
| `excludeKeywords` | string | No | Keywords to exclude from title/ASIN, comma-separated, up to 100 items, max 50 chars each |  |
| `categories` | string | No | Primary category names, comma-separated, must match the standard category names for the corresponding site. US site examples: Appliances, Arts Crafts & Sewing, Automotive, Baby, Beauty & Personal Care, Books, CDs & Vinyl, Cell Phones & Accessories, Clothing Shoes & Jewelry, Collectibles & Fine Art, Computers, Digital Music, Electronics, Garden & Outdoor, Grocery & Gourmet Food, Handmade, Health Household & Baby Care, Home & Kitchen, Industrial & Scientific, Kindle Store, Kitchen & Dining, Movies & TV, Musical Instruments, Office Products, Pet Supplies, Sports & Outdoors, Tools & Home Improvement, Toys & Games, Video Games, etc. Other sites (uk, de, fr, it, es, mx, jp, ca, in) have their own localized category names |  |
| `minPrice` | number | No | Minimum price |  |
| `maxPrice` | number | No | Maximum price |  |
| `minSales` | integer | No | Minimum monthly sales |  |
| `maxSales` | integer | No | Maximum monthly sales |  |
| `minRevenue` | number | No | Minimum monthly revenue |  |
| `maxRevenue` | number | No | Maximum monthly revenue |  |
| `minReviews` | integer | No | Minimum number of reviews |  |
| `maxReviews` | integer | No | Maximum number of reviews |  |
| `minRating` | number | No | Minimum rating (1.0-5.0) |  |
| `maxRating` | number | No | Maximum rating (1.0-5.0) |  |
| `minWeight` | number | No | Minimum weight (lbs) |  |
| `maxWeight` | number | No | Maximum weight (lbs) |  |
| `minRank` | integer | No | Minimum BSR ranking |  |
| `maxRank` | integer | No | Maximum BSR ranking |  |
| `minLqs` | integer | No | Minimum LQS score (1-10) |  |
| `maxLqs` | integer | No | Maximum LQS score (1-10) |  |
| `minSellers` | integer | No | Minimum number of sellers |  |
| `maxSellers` | integer | No | Maximum number of sellers |  |
| `minNet` | number | No | Minimum net profit |  |
| `maxNet` | number | No | Maximum net profit |  |
| `sellerTypes` | string | No | Seller types, comma-separated. Options: amz (Amazon self-operated), fba, fbm |  |
| `productTiers` | string | No | Product size tiers, comma-separated. Options: oversize, standard |  |
| `excludeTopBrands` | boolean | No | Whether to exclude top brands |  |
| `excludeUnavailableProducts` | boolean | No | Whether to exclude unavailable products |  |
| `minUpdatedAt` | string | No | Data update start date (YYYY-MM-DD) |  |
| `maxUpdatedAt` | string | No | Data update end date (YYYY-MM-DD) |  |
| `needCount` | integer | No | Total number of results to return, API auto-paginates internally |  |
| `sort` | string | No | Sort field. Options: name, -name, category, -category, revenue, -revenue, sales, -sales, price, -price, rank, -rank, reviews, -reviews, lqs, -lqs, sellers, -sellers. Prefix - indicates descending. Default: name |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-product-database-v2.json request.json
python3 examples/python/run.py amazon-product-database-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-product-database-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "us",
  "sort": "-sales",
  "needCount": 10,
  "includeKeywords": "phone case"
}
```

## Response

[Complete response definition](../../schemas/amazon-product-database-v2.response.json) · [Response example](../../examples/responses/amazon-product-database-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "productDatabaseList": [
      {
        "id": "example-id",
        "price": 1,
        "approximate30DayUnitsSold": 1,
        "approximate30DayRevenue": 1,
        "productRank": 1,
        "reviews": 1,
        "rating": 1,
        "listingQualityScore": 1,
        "numberOfSellers": 1,
        "imageUrl": "https://example.com/image.jpg",
        "dateFirstAvailable": "2026-01-01",
        "weightValue": 1,
        "lengthValue": 1,
        "widthValue": 1,
        "heightValue": 1,
        "parentAsin": "B072MQ5BRX",
        "isParent": false,
        "isVariant": false,
        "isStandalone": false,
        "isAvailable": false,
        "buyBoxOwnerSellerId": "example-id",
        "updatedAt": "2026-01-01",
        "feeBreakdown": {},
        "subcategoryRanks": [],
        "variants": [],
        "upcList": [],
        "eanList": [],
        "isbnList": [],
        "gtinList": [],
        "dateFirstAvailableIsEstimated": false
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
