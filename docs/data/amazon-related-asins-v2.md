# Amazon Related Asins API

Find Amazon same-niche competitors by ASIN, with multi-dimensional filtering by click conversion rate, composite conversion rate, click volume, sales volume, reviews, ratings, price, and gross margin to identify potential competitors. Triggered when users mention same-niche competitors, ASIN competitor mining, niche competitor analysis, similar product benchmarking, ASIN benchmarking, niche market competitor list, high-conversion competitor screening, Nexscope product mining, niche competitor by ASIN, ASIN competitor analysis, same niche products, similar products discovery, conversion rate comparison, potential competitor screening, Nexscope ASIN mining. Even if users do not explicitly mention "niche" or "same niche", this skill should be triggered whenever the task involves discovering competitor lists or screening potential competitors based on a specific ASIN within the same market segment.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-related-asins-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_related_asins_v2`

`POST https://api.nexscope.ai/amazon/relatedAsinsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-related-asins-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `asin` | string | Yes | Reference ASIN, used to query competitor listings that belong to the same niche as this ASIN, max length 1000 characters |  |
| `countryCode` | string | No | Country code, options: US (United States), JP (Japan), DE (Germany) |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Items returned per page (10-100) |  |
| `sortField` | string | No | Sort field (see sort options below) |  |
| `sortType` | string | No | Sort direction: desc (descending) or asc (ascending) |  |
| `priceMin` | number | No | Minimum product price |  |
| `priceMax` | number | No | Maximum product price |  |
| `fbaFeeMin` | number | No | Minimum FBA fee |  |
| `fbaFeeMax` | number | No | Maximum FBA fee |  |
| `grossProfitMarginMin` | number | No | Minimum gross profit margin |  |
| `grossProfitMarginMax` | number | No | Maximum gross profit margin |  |
| `totalReviewsMin` | integer | No | Minimum review count |  |
| `totalReviewsMax` | integer | No | Maximum review count |  |
| `customerRatingMin` | number | No | Minimum rating, range 0.0-5.0 |  |
| `customerRatingMax` | number | No | Maximum rating, range 0.0-5.0 |  |
| `clickCountT7Min` | integer | No | Minimum weekly click count |  |
| `clickCountT7Max` | integer | No | Maximum weekly click count |  |
| `clickCountGrowthT7Min` | number | No | Minimum weekly click growth rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickCountGrowthT7Max` | number | No | Maximum weekly click growth rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickConversionRateMin` | number | No | Minimum click conversion rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickConversionRateMax` | number | No | Maximum click conversion rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickCountT30Min` | integer | No | Minimum monthly click count |  |
| `clickCountT30Max` | integer | No | Maximum monthly click count |  |
| `clickCountGrowthT30Min` | number | No | Minimum monthly click growth rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickCountGrowthT30Max` | number | No | Maximum monthly click growth rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickConversionRateCompositeMin` | number | No | Minimum composite click conversion rate, range 0-1, e.g., 0.1 means 10% |  |
| `clickConversionRateCompositeMax` | number | No | Maximum composite click conversion rate, range 0-1, e.g., 0.1 means 10% |  |
| `salesVolumeT360Min` | integer | No | Minimum annual sales volume |  |
| `salesVolumeT360Max` | integer | No | Maximum annual sales volume |  |
| `launchDateMin` | string | No | Earliest listing time, format yyyyMMdd000000 |  |
| `launchDateMax` | string | No | Latest listing time, format yyyyMMdd000000 |  |
| `nicheCountMin` | integer | No | Minimum number of niche markets |  |
| `nicheCountMax` | integer | No | Maximum number of niche markets |  |
| `sellerCountry` | string | No | Seller country code, comma-separated for multiple countries, e.g.: CN,US |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-related-asins-v2.json request.json
python3 examples/python/run.py amazon-related-asins-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-related-asins-v2 request.json --dry-run
```

### Published request example

```json
{
  "countryCode": "US",
  "asin": "B072MQ5BRX",
  "page": 1,
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/amazon-related-asins-v2.response.json) · [Response example](../../examples/responses/amazon-related-asins-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "pages": 1,
    "page": 1,
    "pageSize": 10,
    "data": [
      {
        "asin": "B072MQ5BRX",
        "parentAsin": "B072MQ5BRX",
        "price": 1,
        "currentPrice": 1,
        "customerRating": 1,
        "totalReviews": 1,
        "launchDate": "2026-01-01",
        "imagesUrl": "https://example.com/image.jpg",
        "sellerId": "example-id",
        "fbaFee": 1,
        "shippingFee": 1,
        "gpm": 1,
        "clickConversionRate": 1,
        "clickConversionRateComposite": 1,
        "clickCountT7": 1,
        "clickCountT30": 1,
        "clickCountT90": 1,
        "clickCountGrowthT7": 1,
        "clickCountGrowthT30": 1,
        "purchasedClicksT360": 1,
        "salesVolumeT360": 1,
        "nicheCount": 1,
        "involvedNum": 1,
        "involvedFrequency": 1,
        "categoryNames": [],
        "hasMetric": false,
        "niches": [],
        "bestSellersRanking": [],
        "trends": [],
        "lastUpdateTime": "2026-01-01"
      }
    ],
    "columns": [],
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
