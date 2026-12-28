# Amazon Keyword Overview API

Nexscope overview analysis of Amazon keyword market competition. Trigger when the user mentions keyword competition, supply-demand ratio, competitor count, keyword search volume estimation, market competitiveness assessment, keyword popularity ranking, ad competition analysis, number of products under a keyword, keyword competition, supply-demand ratio, competitor count, search popularity, market competition analysis, Nexscope, keyword overview. Even if the user does not explicitly say "Nexscope", if their need involves assessing keyword-level competition intensity, supply-demand balance, or search result product count on Amazon, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-overview-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_overview_v2`

`POST https://api.nexscope.ai/amazon/keywordOverviewV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-overview-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword, translate to the corresponding country's language whenever possible. Max length: 1000 characters |  |
| `country` | string | No | Country site, default US. Options (13 total): US, UK, DE, CA, JP, FR, ES, IT, MX, AU, AE, BR, SA |  |
| `last7d` | boolean | No | Whether to get last 7 days data, default true. When false, use startDate/endDate range |  |
| `startDate` | string | No | Start date yyyy-MM-dd (effective when last7d=false) |  |
| `endDate` | string | No | End date yyyy-MM-dd (paired with startDate) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-overview-v2.json request.json
python3 examples/python/run.py amazon-keyword-overview-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-overview-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case",
  "last7d": true,
  "country": "US"
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-overview-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-overview-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "keyword": "phone case",
        "keywordPopularityRank": 1,
        "estimatedWeeklySearchVolume": 1,
        "supplyDemandRatio": 1,
        "totalSearchResultProductCount": 1,
        "naturalSearchProductCount": 1,
        "sponsoredProductsCount": 1,
        "brandAdProductCount": 1,
        "videoAdProductCount": 1,
        "paidAdvertisingProductCount": 1,
        "amazonChoiceProductCount": 1,
        "topRatedProductCount": 1,
        "searchRecommendationProductCount": 1,
        "editorialRecommendationsProductCount": 1,
        "recNonadProductCount": 1,
        "recAdProductCount": 1,
        "trackedAsinTotalCount": 1,
        "totalMarketplaceKeywordCount": 1,
        "dataPeriodStartDate": "2026-01-01",
        "dataPeriodEndDate": "2026-01-01",
        "keywordDataUpdateTime": "phone case"
      }
    ],
    "costTime": 1,
    "costToken": 1,
    "columns": []
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
