# Amazon Keyword Summary API

Break down all competitor ASIN traffic sources under a given keyword -- organic search, SP ads, SB brand ads, SBV video ads, SP recommendations, AC/ER/TR recommendation slots, with support for ASIN filtering, custom date ranges, and new traffic keyword filters. Trigger when the user mentions keyword traffic sources, which competitors are grabbing traffic under this keyword, organic traffic vs paid traffic share, SP ad exposure, brand ad share, SP recommendation slots, recommendation ad/non-ad split, search display analysis, Amazon's Choice or editorial recommendation exposure, keyword competitive landscape, ASIN traffic composition, keyword traffic, traffic structure analysis, search share, ad share, traffic source distribution, Nexscope, traffic analysis, SP recommendation, recommend position breakdown. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing competitor ASIN traffic source distribution under a keyword, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-summary-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_summary_v2`

`POST https://api.nexscope.ai/amazon/keywordSummaryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-summary-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKeyword` | string | Yes | Search keyword, translate to the corresponding country's language whenever possible. Max length 1000 characters |  |
| `country` | string | No | Country site, default US. Options (13 total): US, UK, DE, CA, JP, FR, ES, IT, MX, AU, AE, BR, SA |  |
| `asins` | string | No | ASIN filter list, comma-separated; if not provided, returns all ASINs for this keyword. Max length 1000 characters |  |
| `condition` | string | No | Condition filter, only one at a time.<br>Flag type: nfPosition (natural traffic keyword), isSpAd (SP ad keyword), isVedioAd (video ad keyword), isBrandAd (brand ad keyword), isPPCAd (PPC ad keyword), isSearchRecommend (search recommendation keyword), acAd (SP recommendation)<br>Period count type: totalPeriod.in (new incoming traffic keywords), nfKeywordCnt.total / .in, adKeywordCnt.total / .in, allSpKeywordCnt.total / .in, spKeywordCnt.total / .in, recSpKeywordCnt.total / .in, allSbKeywordCnt.total / .in, sbKeywordCnt.total / .in, sbvKeywordCnt.total / .in |  |
| `last7d` | boolean | No | Whether to get last 7 days data, default true. When false, use startDate/endDate range |  |
| `startDate` | string | No | Start date yyyy-MM-dd (effective when last7d=false; if omitted, the latest system full week is used) |  |
| `endDate` | string | No | End date yyyy-MM-dd (paired with startDate) |  |
| `sortBy` | string | No | Sort field. Options: totalKeywordNum (all traffic keywords), naturalKeywordNum (natural traffic keywords), brandKeywordNum (brand ad keywords), vedioKeywordNum (video ad keywords), acKeywordNum (AC recommended keywords), erKeywordNum (ER recommended keywords), trKeywordNum (TR recommended keywords), sumScore (total keyword exposure score), totalNfScore, totalSpSocre (note spelling), totalBrandScore, totalVedioScore, totalAcScore, totalTrScore, totalErScore |  |
| `pageNum` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Results per page, min 10, max 100, default 100 |  |
| `desc` | boolean | No | Whether to sort descending, default true |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-summary-v2.json request.json
python3 examples/python/run.py amazon-keyword-summary-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-summary-v2 request.json --dry-run
```

### Published request example

```json
{
  "last7d": true,
  "pageSize": 10,
  "searchKeyword": "phone case",
  "country": "US",
  "pageNum": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-summary-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-summary-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "asin": "B072MQ5BRX",
        "productImageUrl": "https://example.com/image.jpg",
        "productPrice": 1,
        "customerRatingCount": 1,
        "productStarRating": 1,
        "productRatingScore": 1,
        "productUpdateTime": "2026-01-01",
        "dataPeriodStartDate": "2026-01-01",
        "totalExposureScore": 1,
        "totalExposureRatio": 1,
        "naturalSearchExposureScore": 1,
        "naturalSearchExposureRatio": 1,
        "sponsoredProductsExposureScore": 1,
        "sponsoredProductsExposureRatio": 1,
        "brandAdExposureScore": 1,
        "brandAdExposureRatio": 1,
        "videoAdExposureScore": 1,
        "videoAdExposureRatio": 1,
        "amazonsChoiceExposureScore": 1,
        "amazonsChoiceExposureRatio": 1,
        "editorialRecommendationsExposureScore": 1,
        "editorialRecommendationsExposureRatio": 1,
        "topRatedExposureScore": 1,
        "topRatedExposureRatio": 1,
        "recommendPositionExposureScore": 1,
        "recommendAdExposureScore": 1,
        "recommendAdExposureRatio": 1,
        "recommendNonadExposureScore": 1,
        "recommendNonadExposureRatio": 1,
        "comprehensiveNaturalExposureScore": 1,
        "comprehensiveNaturalExposureRatio": 1,
        "keywordTotalExposureScore": 1,
        "keywordNaturalExposureScore": 1,
        "keywordSponsoredProductsExposureScore": 1,
        "keywordBrandAdExposureScore": 1,
        "keywordVideoAdExposureScore": 1,
        "keywordAmazonsChoiceExposureScore": 1,
        "keywordRecommendExposureScore": 1,
        "keywordRecommendAdExposureScore": 1,
        "keywordRecommendNonadExposureScore": 1,
        "keywordComprehensiveNaturalExposureScore": 1,
        "ppcTrafficSources": [],
        "naturalSearchTrafficSources": [],
        "amazonRecommendationSources": [],
        "promotionalDealSources": []
      }
    ],
    "columns": [],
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
