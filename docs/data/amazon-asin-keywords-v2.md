# Amazon Asin Keywords API

Use Nexscope data to reverse-lookup traffic keywords for any Amazon ASIN, including organic ranking, ad ranking, search volume, traffic share, organic/paid scores, ABA TOP3 click concentration, click conversion rate, year-over-year search volume changes, and weekly/monthly time windows. Trigger when the user mentions ASIN keyword analysis, ASIN reverse lookup, traffic keyword research, organic ranking query, ad ranking query, keyword position tracking, Nexscope keyword data, competitor keyword peeking, viewing which keywords drive traffic to a product, analyzing keyword performance for a specific ASIN, time windows by week/month/recent N days, ASIN reverse keyword lookup, traffic keywords, organic ranking, ad ranking, search volume, Nexscope keywords, competitor keyword reverse lookup, click concentration, click-to-purchase conversion, week-over-week search volume. Even if the user does not explicitly mention "Nexscope", if their need involves finding keywords associated with a specific Amazon product (ASIN), this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-asin-keywords-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_asin_keywords_v2`

`POST https://api.nexscope.ai/amazon/asinKeywordsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-asin-keywords-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `asin` | string | Yes | ASIN code, max length 1000 characters. This tool can only query one ASIN at a time |  |
| `country` | string | No | Country site, default US. Options (13 total): US, UK, DE, CA, JP, FR, ES, IT, MX, AU, AE, BR, SA |  |
| `keyword` | string | No | Keyword, max length 1000. Translate to the corresponding country's language whenever possible |  |
| `timePieceType` | string | No | Time slice type, default latelyDay. Options: latelyDay (last N days), month (a specific month), week (a specific week) |  |
| `timePieceValue` | string | No | Time slice value, default 7, max length 1000. For latelyDay only 7 or 30; for month format YYYY-MM (e.g. 2026-04); for week format week start date YYYY-MM-DD (e.g. 2026-04-13) |  |
| `conditions` | string | No | Condition filters, comma-separated. Options:<br>Flag type: nfPosition (natural traffic keyword), isSpAd (SP ad keyword), isBrandAd (brand ad keyword), isVedioAd (video ad keyword), isAC (AC recommended keyword), isAccurateKw (precise traffic keyword), isAccurateTailKw (precise long-tail keyword), isPurchaseKw (converting keyword), isQualityKw (high-quality conversion keyword), isStableKw (stable conversion keyword), isLossKw (lost conversion keyword), isInvalidKw (invalid impression keyword), isMultiVariantKw (multi-variant natural rank keyword), isSearchVolUpKw (search volume YoY growth keyword), isSearchVolDownKw (search volume YoY decline keyword)<br>Period count type (.total all / .in new): totalPeriod.in, nfKeywordCnt.total, nfKeywordCnt.in, adKeywordCnt.total, adKeywordCnt.in, allSpKeywordCnt.total, allSpKeywordCnt.in, spKeywordCnt.total, spKeywordCnt.in, recSpKeywordCnt.total, recSpKeywordCnt.in, allSbKeywordCnt.total, allSbKeywordCnt.in, sbKeywordCnt.total, sbKeywordCnt.in, sbvKeywordCnt.total, sbvKeywordCnt.in |  |
| `sortBy` | string | No | Sort field. Options: lastRank (natural rank), adLastRank (ad rank), updateTime (keyword crawl time), searchesRank (search rank), estSearchesNum (monthly search volume). Empty string means default system sort |  |
| `desc` | boolean | No | Whether to sort descending, default true |  |
| `pageNum` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Results per page, min 10, max 100, default 100 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-asin-keywords-v2.json request.json
python3 examples/python/run.py amazon-asin-keywords-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-asin-keywords-v2 request.json --dry-run
```

### Published request example

```json
{
  "desc": true,
  "pageSize": 10,
  "asin": "B072MQ5BRX",
  "country": "US",
  "pageNum": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-asin-keywords-v2.response.json) · [Response example](../../examples/responses/amazon-asin-keywords-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "keyword": "phone case",
        "translateKeyword": "phone case",
        "asin": "B072MQ5BRX",
        "productNaturalRank": 1,
        "productAdRank": 1,
        "weeklySearchVolume": 1,
        "keywordPopularityRank": 1,
        "totalSearchResultProductCount": 1,
        "trafficShare": 1,
        "naturalTrafficShare": 1,
        "paidTrafficShare": 1,
        "naturalTrafficScore": 1,
        "sponsoredProductsScore": 1,
        "brandAdScore": 1,
        "videoAdScore": 1,
        "sponsoredRecommendationScore": 1,
        "sponsoredRecommendationBreakdown": [],
        "clickConcentrationShare": 1,
        "clickToPurchaseConversionRate": 1,
        "displayPositionTypes": [],
        "trafficCharacteristicMarkers": [],
        "conversionPerformanceMarkers": [],
        "periodEndDate": "2026-01-01",
        "updateTime": "2026-01-01"
      }
    ],
    "columns": [],
    "isParentAsin": false,
    "hasVaiants": false,
    "abaCreateDateWeek": "2026-01-01",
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
