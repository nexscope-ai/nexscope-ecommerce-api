# Amazon Niche Info By Keyword API

Deep analysis of Amazon niche markets by keyword, covering monopoly level, brand concentration, new product success rate, and market opportunity score. Trigger when the user mentions niche market analysis, keyword market research, monopoly assessment, brand concentration analysis, new product success rate, market demand score, competitive landscape, Amazon sub-market exploration, niche market analysis, keyword market, monopoly level, brand concentration, new product success rate, market opportunity score, competitive landscape, Nexscope data. Even if the user does not explicitly mention "niche market", if their need involves evaluating the competitive landscape, brand density, or opportunity potential of the Amazon market at the keyword dimension level, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-niche-info-by-keyword-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_niche_info_by_keyword_v2`

`POST https://api.nexscope.ai/amazon/nicheInfoByKeywordV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-niche-info-by-keyword-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword (required, translate the keyword to the corresponding country's language based on the selected country), max length 1000 characters |  |
| `countryCode` | string | No | Country code, options: US (United States), JP (Japan), DE (Germany) |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Results per page (10-100) |  |
| `sortField` | string | No | Sort field (see sort options below) |  |
| `sortType` | string | No | Sort direction: desc (descending) or asc (ascending) |  |
| `productCountMin` | integer | No | Minimum product count (current) |  |
| `productCountMax` | integer | No | Maximum product count (current) |  |
| `avgPriceMin` | number | No | Minimum average price (current) |  |
| `avgPriceMax` | number | No | Maximum average price (current) |  |
| `searchVolumeT7Min` | integer | No | Minimum search volume (7-day stats) |  |
| `searchVolumeT7Max` | integer | No | Maximum search volume (7-day stats) |  |
| `unitsSoldT7Min` | integer | No | Minimum sales volume (7-day stats) |  |
| `unitsSoldT7Max` | integer | No | Maximum sales volume (7-day stats) |  |
| `clickCountT7Min` | integer | No | Minimum click volume (7-day stats) |  |
| `clickCountT7Max` | integer | No | Maximum click volume (7-day stats) |  |
| `clickConversionRateT7Min` | number | No | Minimum click conversion rate (7-day stats), range 0-1, representing 0%-100% |  |
| `clickConversionRateT7Max` | number | No | Maximum click conversion rate (7-day stats), range 0-1, representing 0%-100% |  |
| `brandCountMin` | integer | No | Minimum brand count |  |
| `brandCountMax` | integer | No | Maximum brand count |  |
| `top5BrandsClickShareMin` | number | No | Minimum top 5 brands' click share in the niche market, range 0-1, representing 0%-100% |  |
| `top5BrandsClickShareMax` | number | No | Maximum top 5 brands' click share in the niche market, range 0-1, representing 0%-100% |  |
| `avgBrandAgeMin` | number | No | Minimum average brand age (current) |  |
| `avgBrandAgeMax` | number | No | Maximum average brand age (current) |  |
| `avgBrandAgeQoqMin` | number | No | Minimum average brand age (90-day stats) |  |
| `avgBrandAgeQoqMax` | number | No | Maximum average brand age (90-day stats) |  |
| `avgBrandAgeYoyMin` | number | No | Minimum average brand age (360-day stats) |  |
| `avgBrandAgeYoyMax` | number | No | Maximum average brand age (360-day stats) |  |
| `avgSellingPartnerAgeMin` | number | No | Minimum average selling partner age |  |
| `avgSellingPartnerAgeMax` | number | No | Maximum average selling partner age |  |
| `avgSellingPartnerAgeQoqMin` | number | No | Minimum average selling partner age (90-day stats) |  |
| `avgSellingPartnerAgeQoqMax` | number | No | Maximum average selling partner age (90-day stats) |  |
| `avgSellingPartnerAgeYoyMin` | number | No | Minimum average selling partner age (360-day stats) |  |
| `avgSellingPartnerAgeYoyMax` | number | No | Maximum average selling partner age (360-day stats) |  |
| `top5ProductsClickShareMin` | number | No | Minimum top 5 products click share (current), range 0-1, representing 0%-100% |  |
| `top5ProductsClickShareMax` | number | No | Maximum top 5 products click share (current), range 0-1, representing 0%-100% |  |
| `sponsoredProductsPercentageMin` | number | No | Minimum SP ad share, range 0-1, representing 0%-100% |  |
| `sponsoredProductsPercentageMax` | number | No | Maximum SP ad share, range 0-1, representing 0%-100% |  |
| `cpcMediumMin` | number | No | Minimum CPC (current) |  |
| `cpcMediumMax` | number | No | Maximum CPC (current) |  |
| `launchRateT180Min` | number | No | Minimum product launch success rate (180-day stats), range 0-1, representing 0%-100% |  |
| `launchRateT180Max` | number | No | Maximum product launch success rate (180-day stats), range 0-1, representing 0%-100% |  |
| `newProductRateT180` | number | No | Minimum new product share (180-day stats), range 0-1, representing 0%-100% |  |
| `returnRateT360Min` | number | No | Minimum return rate (360-day stats), range 0-1, representing 0%-100% |  |
| `returnRateT360Max` | number | No | Maximum return rate (360-day stats), range 0-1, representing 0%-100% |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-niche-info-by-keyword-v2.json request.json
python3 examples/python/run.py amazon-niche-info-by-keyword-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-niche-info-by-keyword-v2 request.json --dry-run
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

[Complete response definition](../../schemas/amazon-niche-info-by-keyword-v2.response.json) · [Response example](../../examples/responses/amazon-niche-info-by-keyword-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "nicheId": "example-id",
        "demand": 1,
        "productCount": 1,
        "avgPrice": 1,
        "minimumPrice": 1,
        "maximumPrice": 1,
        "searchVolumeWeekly": 1,
        "searchVolumeQuarterly": 1,
        "searchVolumeGrowthWeekly": 1,
        "searchVolumeGrowthQuarterly": 1,
        "unitsSoldWeekly": 1,
        "unitsSoldQuarterly": 1,
        "clickCountWeekly": 1,
        "clickCountQuarterly": 1,
        "clickToSaleConversionWeekly": 1,
        "clickConversionRateQuarterly": 1,
        "searchConversionRateWeekly": 1,
        "searchConversionRateQuarterly": 1,
        "brandCount": 1,
        "top5BrandsClickShare": 1,
        "top5ProductsClickShare": 1,
        "avgBrandAgeNow": 1,
        "avgBrandAgeQuarterly": 1,
        "newProductsLaunchedSemiannual": 1,
        "successfulLaunchedSemiannual": 1,
        "launchRateSemiannual": 1,
        "returnRateAnnual": 1,
        "acos": 1,
        "profitMarginGt50PctSkuRatio": 1,
        "breakEvenRatio": 1,
        "cpc": {},
        "categorieList": [],
        "referenceAsinImageUrl": "B072MQ5BRX"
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
