# Amazon Product Price Series API

Query Amazon product historical time-series data, including price trends, BSR (Best Sellers Rank) trends, rating changes, seller counts, and monthly sales, supporting any ASIN across multiple Amazon marketplaces. Triggered when users mention price history, price tracking, BSR history, BSR trends, historical pricing, price fluctuations, Nexscope data, rank history, price drop alerts, lightning deal historical prices, Buy Box price trends, coupon prices, FBA/FBM price comparison, seller count changes, rating trends, sales history. Even if users do not explicitly mention "Nexscope" or "time-series data", this skill should be triggered whenever the task involves analyzing Amazon product-level historical data (such as price, rank, or sales trends over time).

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-product-price-series-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_product_price_series_v2`

`POST https://api.nexscope.ai/amazon/productPriceSeriesV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-product-price-series-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `asin` | string | Yes | Amazon Standard Identification Number (ASIN), single ASIN only, max length 1000 |  |
| `domain` | string | Yes | Amazon domain ID. Options: 1 (United States), 2 (United Kingdom), 3 (Germany), 4 (France), 5 (Japan), 6 (Canada), 8 (Italy), 9 (Spain), 10 (India), 11 (Mexico), 12 (Brazil) |  |
| `days` | integer | No | Limit historical data to this many days, default 90, max 365 |  |
| `showPrice` | integer | No | Set to 1 to return the lowest new price curve in the market |  |
| `showPriceList` | integer | No | Set to 1 to return the list/strikethrough price curve |  |
| `showPriceDeal` | integer | No | Set to 1 to return the deal/flash sale price curve |  |
| `showPricePrime` | integer | No | Set to 1 to return the Prime-exclusive new price curve |  |
| `showPriceFba` | integer | No | Set to 1 to return the third-party FBA new price curve |  |
| `showPriceFbm` | integer | No | Set to 1 to return the third-party FBM new price curve |  |
| `showPriceCoupon` | integer | No | Set to 1 to return the coupon-applied Buy Box price curve |  |
| `showBsrMain` | integer | No | Set to 1 to return the main category BSR curve |  |
| `showSellerCount` | integer | No | Set to 1 to return the seller count curve |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-product-price-series-v2.json request.json
python3 examples/python/run.py amazon-product-price-series-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-product-price-series-v2 request.json --dry-run
```

### Published request example

```json
{
  "asin": "B072MQ5BRX",
  "days": 90,
  "showPriceDeal": 1,
  "domain": "1",
  "showPriceList": 1,
  "showPricePrime": 1,
  "showPrice": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-product-price-series-v2.response.json) · [Response example](../../examples/responses/amazon-product-price-series-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "asin": "B072MQ5BRX",
    "buyboxPrice": [],
    "price": [],
    "priceList": [],
    "priceDeal": [],
    "pricePrime": [],
    "priceFba": [],
    "priceFbm": [],
    "priceCoupon": [],
    "bsrMain": [],
    "bsrSub": [],
    "sellerCount": [],
    "rating": [],
    "ratingCount": [],
    "monthlySold": [],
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
