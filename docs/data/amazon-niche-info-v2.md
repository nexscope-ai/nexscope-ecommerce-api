# Amazon Niche Info API

Query and analyze Nexscope data for Amazon niche market insights, including market metrics, buyer reviews, competitive landscape, price trends, and growth trends. Trigger when the user mentions niche market analysis, market insights, niche market data, market competition analysis, brand concentration, new product launch success rate, out-of-stock rate, price trends, review insights, market demand score, niche market insights, market metrics, competition analysis, price trends, growth trends, Nexscope data, market intelligence, out-of-stock rate. Even if the user does not explicitly mention "Nexscope" or "niche market", if their need involves querying market-level intelligence for a specific Amazon niche market by market ID, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-niche-info-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_niche_info_v2`

`POST https://api.nexscope.ai/amazon/nicheInfoV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-niche-info-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `nicheId` | string | Yes | Niche market ID, max length 1000 characters, only supports single ID query |  |
| `countryCode` | string | No | Country code, only supports US, JP, DE, default US |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-niche-info-v2.json request.json
python3 examples/python/run.py amazon-niche-info-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-niche-info-v2 request.json --dry-run
```

### Published request example

```json
{
  "countryCode": "US",
  "nicheId": "dfecfecfa9701de73a08867d7bcd3bc0"
}
```

## Response

[Complete response definition](../../schemas/amazon-niche-info-v2.response.json) · [Response example](../../examples/responses/amazon-niche-info-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "nicheId": "dfecfecfa9701de73a08867d7bcd3bc0",
        "referenceAsinImageUrl": "B072MQ5BRX",
        "marketplaceId": "US",
        "demand": 1,
        "categorieList": [],
        "productCount": 1,
        "productCountNow": 1,
        "productCountT90Before": 1,
        "productCountT360Before": 1,
        "brandCount": 1,
        "brandCountNow": 1,
        "brandCountT90Before": 1,
        "brandCountT360Before": 1,
        "brandCountT360Now": 1,
        "brandCountT360T90Before": 1,
        "brandCountT360T360Before": 1,
        "sellingPartnerCountNow": 1,
        "sellingPartnerCountT90Before": 1,
        "sellingPartnerCountT360Before": 1,
        "sellingPartnerCountT360Now": 1,
        "sellingPartnerCountT360T90Before": 1,
        "sellingPartnerCountT360T360Before": 1,
        "avgPrice": 1,
        "avgProductPriceNow": 1,
        "avgProductPriceT90Before": 1,
        "avgProductPriceT360Before": 1,
        "minimumPrice": 1,
        "maximumPrice": 1,
        "searchVolumeWeekly": 1,
        "searchVolumeQuarterly": 1,
        "searchVolumeGrowthWeekly": 1,
        "searchVolumeGrowthQuarterly": 1,
        "searchConversionRateWeekly": 1,
        "searchConversionRateQuarterly": 1,
        "clickCountWeekly": 1,
        "clickCountQuarterly": 1,
        "clickConversionRateQuarterly": 1,
        "clickToSaleConversionWeekly": 1,
        "unitsSoldWeekly": 1,
        "unitsSoldQuarterly": 1,
        "top5ProductsClickShare": 1,
        "top5ProductsClickShareNow": 1,
        "top5ProductsClickShareT90Before": 1,
        "top5ProductsClickShareT360Before": 1,
        "top5ProductsClickShareT360Now": 1,
        "top5ProductsClickShareT360T90Before": 1,
        "top5ProductsClickShareT360T360Before": 1,
        "top20ProductsClickShareNow": 1,
        "top20ProductsClickShareT90Before": 1,
        "top20ProductsClickShareT360Before": 1,
        "top20ProductsClickShareT360Now": 1,
        "top20ProductsClickShareT360T90Before": 1,
        "top20ProductsClickShareT360T360Before": 1,
        "top5BrandsClickShare": 1,
        "top5BrandsClickShareNow": 1,
        "top5BrandsClickShareT90Before": 1,
        "top5BrandsClickShareT360Before": 1,
        "top5BrandsClickShareT360Now": 1,
        "top5BrandsClickShareT360T90Before": 1,
        "top5BrandsClickShareT360T360Before": 1,
        "top20BrandsClickShareNow": 1,
        "top20BrandsClickShareT90Before": 1,
        "top20BrandsClickShareT360Before": 1,
        "top20BrandsClickShareT360Now": 1,
        "top20BrandsClickShareT360T90Before": 1,
        "top20BrandsClickShareT360T360Before": 1,
        "newProductsLaunchedSemiannual": 1,
        "newProductsLaunchedT180Now": 1,
        "newProductsLaunchedT180T90Before": 1,
        "newProductsLaunchedT180T360Before": 1,
        "newProductsLaunchedT360Now": 1,
        "newProductsLaunchedT360T90Before": 1,
        "newProductsLaunchedT360T360Before": 1,
        "successfulLaunchedSemiannual": 1,
        "launchRateSemiannual": 1,
        "successfulLaunchesT90Now": 1,
        "successfulLaunchesT90T90Before": 1,
        "successfulLaunchesT90T360Before": 1,
        "successfulLaunchesT180Now": 1,
        "successfulLaunchesT180T90Before": 1,
        "successfulLaunchesT180T360Before": 1,
        "successfulLaunchesT360Now": 1,
        "successfulLaunchesT360T90Before": 1,
        "successfulLaunchesT360T360Before": 1,
        "avgOOSRateNow": 1,
        "avgOOSRateT90Before": 1,
        "avgOOSRateT360Before": 1,
        "avgOOSRateT360Now": 1,
        "avgOOSRateT360T90Before": 1,
        "avgOOSRateT360T360Before": 1,
        "primeProductsPercentageNow": 1,
        "primeProductsPercentageT90Before": 1,
        "primeProductsPercentageT360Before": 1,
        "primeProductsPercentageT360Now": 1,
        "primeProductsPercentageT360T90Before": 1,
        "primeProductsPercentageT360T360Before": 1,
        "avgReviewRatingNow": 1,
        "avgReviewRatingT90Before": 1,
        "avgReviewRatingT360Before": 1,
        "avgReviewCountNow": 1,
        "avgReviewCountT90Before": 1,
        "avgReviewCountT360Before": 1,
        "positiveCustomerReviewInsights": [],
        "negativeCustomerReviewInsights": [],
        "productStarRatingImpact": [],
        "avgBrandAgeNow": 1,
        "avgBrandAgeT90Before": 1,
        "avgBrandAgeT360Before": 1,
        "avgBrandAgeQuarterly": 1,
        "avgBrandAgeT360Now": 1,
        "avgBrandAgeT360T90Before": 1,
        "avgBrandAgeT360T360Before": 1,
        "avgSellingPartnerAgeNow": 1,
        "avgSellingPartnerAgeT90Before": 1,
        "avgSellingPartnerAgeT360Before": 1,
        "avgBestSellerRankNow": 1,
        "avgBestSellerRankT90Before": 1,
        "avgBestSellerRankT360Before": 1,
        "acos": 1,
        "sponsoredProductsPercentageNow": 1,
        "sponsoredProductsPercentageT90Before": 1,
        "sponsoredProductsPercentageT360Before": 1,
        "sponsoredProductsPercentageT360Now": 1,
        "sponsoredProductsPercentageT360T90Before": 1,
        "sponsoredProductsPercentageT360T360Before": 1,
        "profitMarginGt50PctSkuRatio": 1,
        "breakEvenRatio": 1,
        "returnRateAnnual": 1,
        "cpc": {}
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
