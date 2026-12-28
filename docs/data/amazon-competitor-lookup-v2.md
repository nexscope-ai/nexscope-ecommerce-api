# Amazon Competitor Lookup API

Use Nexscope data to find and analyze competitors on Amazon, covering 12 marketplaces, with product metrics including sales, BSR, pricing, ratings, and growth trends. Trigger when the user mentions competitor lookup, competitor analysis, ASIN reverse lookup, competitive product research, finding similar products, market competitor discovery, product benchmarking, competitor sales estimation, analyzing competitor listings, competitor analysis, ASIN reverse lookup, competitor sales, competitor research, Nexscope, market competitor discovery, competitor trends. Even if the user does not explicitly mention "Nexscope" or "competitor lookup", if their need involves discovering and analyzing Amazon competitors by ASIN, keyword, seller name, brand, or category, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-competitor-lookup-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_competitor_lookup_v2`

`POST https://api.nexscope.ai/amazon/competitorLookupV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-competitor-lookup-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | No | Amazon site code, default US. Options: US, UK, DE, FR, JP, CA, IT, ES, MX, AU, TR, IN |  |
| `keyword` | string | No | Search keyword. Translate to the corresponding country's language whenever possible, e.g. use English keywords for the US, German keywords for Germany, etc. |  |
| `asinList` | string | No | ASINs, multiple ASINs comma-separated, max 40. Format: ^[A-Z0-9]+(,[A-Z0-9]+){0,39}$ |  |
| `sellerName` | string | No | Seller name filter |  |
| `brand` | string | No | Brand name filter |  |
| `nodeLabel` | string | No | Amazon category name, supports multi-level category names, levels separated by colon :, e.g. Electronics:Headphones |  |
| `nodeIdPath` | string | No | Amazon category ID path |  |
| `matchType` | integer | No | Match type. 1 = phrase match (default), 2 = fuzzy match, 3 = exact match |  |
| `showVariation` | string | No | Whether to query variants. Y = yes, N = no (default) |  |
| `dataSnapshotMonth` | string | No | Amazon product data snapshot month. Default nearly (queries last 30 days real-time data). Use yyyyMM format to query historical snapshots (e.g. 202412 for December 2024). Only supports existing historical snapshots, future dates are not supported. Recommended for seasonal analysis to query the same period last year's snapshot for comparison |  |
| `page` | integer | No | Page number, starting from 1 (default 1) |  |
| `size` | integer | No | Results per page, returns 10-100 records (default 50) |  |
| `order` | object | No | Sort configuration (see below) |  |
| `order.field` | string | No | Sort field; required when order is supplied |  |
| `order.desc` | string | No | Sort direction true/false; required when order is supplied |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-competitor-lookup-v2.json request.json
python3 examples/python/run.py amazon-competitor-lookup-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-competitor-lookup-v2 request.json --dry-run
```

### Published request example

```json
{
  "size": 50,
  "marketplace": "US",
  "keyword": "phone case",
  "page": 1,
  "asinList": "B072MQ5BRX",
  "matchType": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-competitor-lookup-v2.response.json) · [Response example](../../examples/responses/amazon-competitor-lookup-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "columns": [],
    "products": [
      {
        "asin": "B072MQ5BRX",
        "price": 1,
        "primePrice": 1,
        "averagePrice": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "monthlySalesUnitsGrowthRate": 1,
        "bsr": 1,
        "bsrGrowthRate": 1,
        "bsrGrowthCount": 1,
        "rating": 1,
        "ratings": 1,
        "ratingsGrowth": 1,
        "ratingsRate": 1,
        "brandUrl": "https://example.com/image.jpg",
        "sellerId": "example-id",
        "sellerNum": 1,
        "availableDate": "2026-01-01",
        "availableDateString": "2026-01-01",
        "profit": 1,
        "fba": 1,
        "deliveryPrice": 1,
        "imageUrl": "https://example.com/image.jpg",
        "variationNum": 1,
        "variant30DayUnits": 1,
        "variant30DayRevenue": 1,
        "variant30DayUpdatedAt": "2026-01-01",
        "amzUnitDateString": "2026-01-01",
        "listingQualityScore": 1,
        "nodeId": 1,
        "keyword": "phone case",
        "badge": {},
        "subcategories": []
      }
    ],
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
