# Amazon Traffic Keywords API

Query traffic keyword lists for an Amazon ASIN via Nexscope, including traffic source type, conversion type, organic rank, and ad rank with historical month and multi-dimensional sorting. Trigger when user mentions ASIN reverse traffic keywords, traffic keyword list, keyword traffic structure, organic/ad keyword analysis, keyword conversion type, Nexscope traffic keyword, Amazon traffic keywords, reverse ASIN keywords — even if "Nexscope" is not explicitly mentioned, as long as the need involves viewing keyword traffic sources and keyword lists for a specific ASIN.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-traffic-keywords-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_traffic_keywords_v2`

`POST https://api.nexscope.ai/amazon/trafficKeywordsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-traffic-keywords-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Marketplace site, default US: US, JP, UK, DE, FR, IT, ES, CA, IN |  |
| `asin` | string | Yes | Product ASIN to reverse lookup; max length 1000 |  |
| `month` | string | No | Historical month in yyyyMM format; omit for the latest 30 days |  |
| `page` | integer | No | Current page |  |
| `size` | integer | No | Items per page, default 50, from 1 to 100; at most 2000 records can be queried |  |
| `keyword` | string | No | Keyword filter; max length 1000 |  |
| `badges` | string | No | Traffic keyword type (impression position), see [Badges Enum](#badges-enum) |  |
| `trafficKeywordTypes` | string | No | Traffic share type, see [trafficKeywordTypes Enum](#traffickeywordtypes-enum) |  |
| `conversionKeywordTypes` | string | No | Comma-separated conversion types: excellent, stable, lost, invalid |  |
| `orderField` | string | No | Sort field, default rankPosition; see documented orderField options |  |
| `orderDesc` | boolean | No | Whether to sort in descending order |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-traffic-keywords-v2.json request.json
python3 examples/python/run.py amazon-traffic-keywords-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-traffic-keywords-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "US",
  "asin": "B072MQ5BRX",
  "page": 1,
  "size": 50
}
```

## Response

[Complete response definition](../../schemas/amazon-traffic-keywords-v2.response.json) · [Response example](../../examples/responses/amazon-traffic-keywords-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "marketplace": "US",
    "asin": "B072MQ5BRX",
    "data": [
      {
        "keyword": "phone case",
        "keywordCn": "phone case",
        "trafficKeywordType": "phone case",
        "conversionKeywordType": "phone case",
        "badges": [],
        "rankPosition": {
          "updatedTime": 1,
          "pageSize": 1,
          "index": 1,
          "page": 1,
          "position": 1
        },
        "adPosition": {
          "updatedTime": 1,
          "pageSize": 1,
          "index": 1,
          "page": 1,
          "position": 1
        },
        "searches": 1,
        "searchesRank": 1,
        "searchesRankTimeFrom": 1,
        "searchesRankTimeTo": 1,
        "purchases": 1,
        "purchaseRate": 1,
        "products": 1,
        "supplyDemandRatio": 1,
        "trafficPercentage": 1,
        "naturalRatio": 1,
        "adRatio": 1,
        "calculatedWeeklySearches": 1,
        "impressions": 1,
        "clicks": 1,
        "bid": 1,
        "bidMin": 1,
        "bidMax": 1,
        "latest1daysAds": 1,
        "latest7daysAds": 1,
        "latest30daysAds": 1,
        "sprt": 1,
        "monopolyClickRate": 1,
        "top3ClickingRate": 1,
        "top3ConversionRate": 1,
        "titleDensity": 1,
        "stats": [
          {
            "keywords": "phone case",
            "total": 1,
            "rankPosition": {
              "updatedTime": 1,
              "pageSize": 1,
              "index": 1,
              "page": 1,
              "position": 1
            },
            "adPosition": {
              "updatedTime": 1,
              "pageSize": 1,
              "index": 1,
              "page": 1,
              "position": 1
            }
          }
        ],
        "updatedTime": 1
      }
    ],
    "summaryList": [
      {
        "total": 1,
        "keywords": "phone case"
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
