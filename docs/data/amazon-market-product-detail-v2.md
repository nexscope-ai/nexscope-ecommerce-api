# Amazon Market Product Detail API

Query Amazon product detail and historical trends by ASIN using Nexscope data, covering 14 marketplaces. Trigger when the user mentions Nexscope product detail, ASIN detail query, sales trends, price curves, price history, BSR ranking history, BSR trends, profit analysis, FBA fee analysis, gross margin, product trend analysis, daily/monthly sales, revenue trends, Deal promotion history, product detail, sales trend, price history, BSR ranking, profit analysis, FBA fees. Even if the user does not explicitly mention "Nexscope", if their need involves querying Amazon product detail or historical trend data by ASIN, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-market-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_market_product_detail_v2`

`POST https://api.nexscope.ai/amazon/marketProductDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-market-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `asin` | string | Yes | Amazon Standard Identification Number (ASIN), supports multiple (max 10), comma-separated. Example: B0088PUEPK or B0088PUEPK,B00U26V4VQ |  |
| `marketplace` | string | Yes | Amazon site code: us, gb, de, fr, in, ca, jp, es, it, mx, ae, au, br, sa |  |
| `includeTrend` | integer | No | Whether to include trend data. 1: include (default); 2: exclude |  |
| `queryTrendStartDate` | string | No | Trend start date, format yyyy-MM-dd. Default returns only the last 15 days; querying more than 15 days doubles the cost |  |
| `queryTrendEndDate` | string | No | Trend end date, format yyyy-MM-dd |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-market-product-detail-v2.json request.json
python3 examples/python/run.py amazon-market-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-market-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "includeTrend": 1,
  "asin": "B072MQ5BRX",
  "marketplace": "us",
  "queryTrendEndDate": "2026-01-15",
  "queryTrendStartDate": "2026-01-01"
}
```

## Response

[Complete response definition](../../schemas/amazon-market-product-detail-v2.response.json) · [Response example](../../examples/responses/amazon-market-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "costTime": 1,
    "costToken": 1,
    "requestConsumed": 1,
    "columns": [],
    "products": [
      {
        "asin": "B072MQ5BRX",
        "asinUrl": "B072MQ5BRX",
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "ebcPhoto": [],
        "productBadge": [],
        "lastUpdate": "2026-01-01",
        "offSale": false,
        "size": [],
        "parentAsin": "B072MQ5BRX",
        "variationNum": 1,
        "variationASIN": [],
        "attribute": [],
        "price": 1,
        "coupon": 1,
        "platformFee": 1,
        "fbaFees": 1,
        "fbaDetail": [],
        "shipCost": 1,
        "profitAmount": 1,
        "profitRate": 1,
        "monthlySalesUnits": 1,
        "salesRank": 1,
        "category": [],
        "bsrCategory": [],
        "availableDate": "2026-01-01",
        "onlineDays": 1,
        "rating": 1,
        "ratings": 1,
        "fiveStarRatings": 1,
        "fourStarRatings": 1,
        "threeStarRatings": 1,
        "twoStarRatings": 1,
        "oneStarRatings": 1,
        "buyBoxSellerId": "example-id",
        "isFBA": false,
        "sellerNum": 1,
        "aPlus": false,
        "hasVideo": false,
        "hasBrandStore": false,
        "feature": {},
        "productInfo": {},
        "property": {},
        "extraSavings": [],
        "rankTrend": [],
        "bsrRankTrend": [],
        "listingSalesVolumeOfDailyTrend": [],
        "listingSalesOfDailyTrend": [],
        "listingSalesVolumeOfMonthTrend": [],
        "listingSalesOfMonthTrend": [],
        "priceTrend": [],
        "listPriceTrend": [],
        "dealTrend": []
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
