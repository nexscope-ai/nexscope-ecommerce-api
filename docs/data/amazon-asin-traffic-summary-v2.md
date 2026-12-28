# Amazon Asin Traffic Summary API

Use Nexscope (Search Intelligence Framework) data to analyze ASIN traffic source composition and exposure distribution, covering current period/previous period/newly entered/exited period comparisons. Trigger when the user mentions ASIN traffic sources, traffic structure analysis, organic traffic vs paid traffic share, exposure score breakdown, period comparison, new/exited traffic keywords, competitor traffic analysis, SP ad keyword count, brand ad exposure, Amazon's Choice exposure, editorial recommendation exposure, Top Rated exposure, video ad exposure, organic search exposure ratio, PPC traffic sources, promotional deal traffic sources, recommendation slot structure breakdown, ASIN traffic analysis, traffic sources, organic traffic share, ad traffic share, exposure analysis, traffic structure, period-over-period comparison, keyword churn, Nexscope. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing an ASIN's traffic sources, exposure channel distribution, cross-period comparison, or competitor traffic structure comparison, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-asin-traffic-summary-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_asin_traffic_summary_v2`

`POST https://api.nexscope.ai/amazon/asinTrafficSummaryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-asin-traffic-summary-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchValue` | string | Yes | Search value, ASIN codes, comma-separated, max 10 ASINs, max length 1000 characters |  |
| `country` | string | No | Country site, default US. Options (13 total): US, UK, DE, CA, JP, FR, ES, IT, MX, AU, AE, BR, SA |  |
| `last7d` | boolean | No | Whether to get last 7 days data, default true. When false, use startDate/endDate range |  |
| `startDate` | string | No | Start date yyyy-MM-dd (effective when last7d=false; if omitted, the latest system week is used) |  |
| `endDate` | string | No | End date yyyy-MM-dd (paired with startDate) |  |
| `conditions` | string | No | Condition filters, comma-separated. Options: nf (natural traffic), sp (SP ads), sb (SB regular), sbv (video ads), ad (ad traffic), acAd (SP recommendation), totalPeriod.in (new incoming traffic keywords) |  |
| `sortBy` | string | No | Sort field. Options: totalKeywordNum (all traffic keywords), naturalKeywordNum (natural traffic keywords), brandKeywordNum (brand ad keywords), vedioKeywordNum (video ad keywords), acKeywordNum (AC recommended keywords), erKeywordNum (ER recommended keywords), trKeywordNum (TR recommended keywords), sumScore (total keyword exposure score), totalNfScore (total natural rank exposure score), totalSpSocre (total SP ad exposure score, note spelling), totalBrandScore (total brand ad exposure score), totalVedioScore (total video ad exposure score), totalAcScore (total AC recommendation exposure score), totalTrScore (total TR recommendation exposure score), totalErScore (total ER recommendation exposure score) |  |
| `pageNum` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Results per page, min 10, max 10000, default 10000 |  |
| `desc` | boolean | No | Whether to sort descending, default true |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-asin-traffic-summary-v2.json request.json
python3 examples/python/run.py amazon-asin-traffic-summary-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-asin-traffic-summary-v2 request.json --dry-run
```

### Published request example

```json
{
  "pageSize": 10,
  "last7d": true,
  "searchValue": "B072MQ5BRX",
  "country": "US",
  "pageNum": 1,
  "desc": true
}
```

## Response

[Complete response definition](../../schemas/amazon-asin-traffic-summary-v2.response.json) · [Response example](../../examples/responses/amazon-asin-traffic-summary-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "asin": "B072MQ5BRX",
        "productPrice": 1,
        "productImageUrl": "https://example.com/image.jpg",
        "productFeatures": [],
        "customerRatingCount": 1,
        "productStarRating": 1,
        "productRatingScore": 1,
        "isVariantProduct": false,
        "isMonitored": false,
        "dataPeriodStartDate": "2026-01-01",
        "totalExposureScore": 1,
        "totalExposureScorePrev": 1,
        "totalTrafficKeywordCount": 1,
        "totalTrafficKeywordCountIn": 1,
        "totalTrafficKeywordCountOut": 1,
        "totalTrafficKeywordCountPrev": 1,
        "naturalSearchExposureScore": 1,
        "naturalSearchExposureRatio": 1,
        "naturalSearchExposureScorePrev": 1,
        "naturalSearchKeywordCount": 1,
        "naturalSearchKeywordCountIn": 1,
        "naturalSearchKeywordCountOut": 1,
        "naturalSearchKeywordCountPrev": 1,
        "sponsoredProductsExposureScore": 1,
        "sponsoredProductsExposureRatio": 1,
        "sponsoredProductsExposureScorePrev": 1,
        "sponsoredProductsKeywordCount": 1,
        "brandAdExposureScore": 1,
        "brandAdExposureRatio": 1,
        "brandAdExposureScorePrev": 1,
        "brandAdKeywordCount": 1,
        "topBrandAdKeywordCount": 1,
        "bottomBrandAdKeywordCount": 1,
        "videoAdExposureScore": 1,
        "videoAdExposureRatio": 1,
        "videoAdExposureScorePrev": 1,
        "videoAdKeywordCount": 1,
        "amazonsChoiceExposureScore": 1,
        "amazonsChoiceExposureRatio": 1,
        "amazonsChoiceExposureScorePrev": 1,
        "amazonsChoiceKeywordCount": 1,
        "amazonsChoiceKeywordCountIn": 1,
        "amazonsChoiceKeywordCountOut": 1,
        "editorialRecommendationsExposureScore": 1,
        "editorialRecommendationsExposureRatio": 1,
        "editorialRecommendationsKeywordCount": 1,
        "topRatedExposureScore": 1,
        "topRatedExposureRatio": 1,
        "topRatedKeywordCount": 1,
        "frequentlyBoughtKeywordCount": 1,
        "recommendPositionExposureScore": 1,
        "recommendAdExposureScore": 1,
        "recommendNonadExposureScore": 1,
        "nonAcRecommendExposureScore": 1,
        "recommendKeywordCount": 1,
        "recommendAdKeywordCount": 1,
        "recommendNonadKeywordCount": 1,
        "ppcTrafficSources": [],
        "naturalSearchTrafficSources": [],
        "amazonRecommendationSources": [],
        "promotionalDealSources": []
      }
    ],
    "columns": [],
    "isParentAsin": false,
    "variantsNum": 1,
    "noKeywordVariantsNum": 1,
    "costTime": 1,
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
