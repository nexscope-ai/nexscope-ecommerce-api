# Amazon Product Discovery API

Amazon product discovery and potential bestseller mining via Nexscope data. Triggered when users mention product mining, potential bestsellers, high-conversion product selection, click growth analysis, market growth opportunities, keyword-based product selection, FBA profit screening, niche market product discovery, seller origin filtering, Nexscope data, FBA profitability screening, keyword-based product selection. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves keyword-driven Amazon product selection based on conversion rates, click volume, and profitability metrics.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-product-discovery-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_product_discovery_v2`

`POST https://api.nexscope.ai/amazon/productDiscoveryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-product-discovery-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword (required; translate the keyword to the language of the selected country) |  |
| `countryCode` | string | No | Country, use country abbreviation. Default US. Options: US, JP, DE |  |
| `priceMin` | number | No | Minimum product price |  |
| `priceMax` | number | No | Maximum product price |  |
| `totalReviewsMin` | integer | No | Minimum number of reviews |  |
| `totalReviewsMax` | integer | No | Maximum number of reviews |  |
| `customerRatingMin` | number | No | Minimum rating |  |
| `customerRatingMax` | number | No | Maximum rating |  |
| `clickConversionRateMin` | number | No | Minimum click-to-purchase conversion rate, value range 0-1, 0.1 means 10% |  |
| `clickConversionRateMax` | number | No | Maximum click-to-purchase conversion rate, value range 0-1, 0.1 means 10% |  |
| `clickConversionRateCompositeMin` | number | No | Minimum composite conversion rate, value range 0-1, 0.1 means 10% |  |
| `clickConversionRateCompositeMax` | number | No | Maximum composite conversion rate, value range 0-1, 0.1 means 10% |  |
| `clickCountT7Min` | integer | No | Minimum weekly click count |  |
| `clickCountT7Max` | integer | No | Maximum weekly click count |  |
| `clickCountT30Min` | integer | No | Minimum monthly click count |  |
| `clickCountT30Max` | integer | No | Maximum monthly click count |  |
| `clickCountGrowthT7Min` | number | No | Minimum weekly click growth rate, value range 0-1, 0.1 means 10% |  |
| `clickCountGrowthT7Max` | number | No | Maximum weekly click growth rate, value range 0-1, 0.1 means 10% |  |
| `clickCountGrowthT30Min` | number | No | Minimum monthly click growth rate, value range 0-1, 0.1 means 10% |  |
| `clickCountGrowthT30Max` | number | No | Maximum monthly click growth rate, value range 0-1, 0.1 means 10% |  |
| `salesVolumeT360Min` | integer | No | Minimum annual sales volume |  |
| `salesVolumeT360Max` | integer | No | Maximum annual sales volume |  |
| `grossProfitMarginMin` | number | No | Minimum gross profit margin |  |
| `grossProfitMarginMax` | number | No | Maximum gross profit margin |  |
| `fbaFeeMin` | number | No | Minimum FBA fee |  |
| `fbaFeeMax` | number | No | Maximum FBA fee |  |
| `launchDateMin` | string | No | Earliest listing time, format: yyyyMMdd000000 |  |
| `launchDateMax` | string | No | Latest listing time, format: yyyyMMdd000000 |  |
| `nicheCountMin` | integer | No | Minimum niche market count |  |
| `nicheCountMax` | integer | No | Maximum niche market count |  |
| `sellerCountry` | string | No | Seller country/region code, comma-separated for multiple selections, e.g.: CN,US |  |
| `sortField` | string | No | Sort field. Default purchasedClicksT360. Options: totalReviews (total reviews), price (price), launchDate (listing time), clickCountT7 (7-day click count), clickCountT30 (30-day click count), clickCountT90 (90-day click count), clickConversionRate (click-to-purchase conversion rate), clickConversionRateComposite (composite click-to-purchase conversion rate), customerRating (rating), purchasedClicksT360 (360-day purchase clicks), clickCountGrowthT7 (weekly click growth rate), clickCountGrowthT30 (monthly click growth rate), currentPrice (current price), fbaFee (FBA fee), shippingFee (FBA shipping), gpm (gross profit margin) |  |
| `sortType` | string | No | Sort direction. Default desc. Options: desc (descending), asc (ascending) |  |
| `page` | integer | No | Page number. Default 1 |  |
| `pageSize` | integer | No | Items per page (10-100). Default 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-product-discovery-v2.json request.json
python3 examples/python/run.py amazon-product-discovery-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-product-discovery-v2 request.json --dry-run
```

### Published request example

```json
{
  "countryCode": "US",
  "page": 1,
  "pageSize": 10,
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/amazon-product-discovery-v2.response.json) · [Response example](../../examples/responses/amazon-product-discovery-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "costToken": 1,
    "columns": [],
    "products": [
      {
        "asin": "B072MQ5BRX",
        "parentAsin": "B072MQ5BRX",
        "price": 1,
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "asinUrl": "B072MQ5BRX",
        "ratings": 1,
        "availableDate": "2026-01-01",
        "availableDateString": "2026-01-01",
        "categoryNames": [],
        "marketplaceId": "US",
        "clickCountT7": 1,
        "clickCountT30": 1,
        "clickCountT90": 1,
        "clickConversionRate": 1,
        "clickConversionRateComposite": 1,
        "grossProfitMargin": 1,
        "fbaFee": 1,
        "shippingFee": 1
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
