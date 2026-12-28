# Amazon Keyword Expansion API

Nexscope keyword expansion tool that expands a seed keyword into a list of related keywords with search volume, trends, PPC bids, ranking difficulty, and other metrics, covering 10 Amazon marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword expansion, keyword mining, long-tail keyword mining, related keywords, keyword suggestions, keyword discovery, PPC bid research, keyword competition, keyword discovery, Nexscope keywords, keyword expansion, keyword discovery, keyword scout, related keywords, long-tail keywords, keyword suggestions, PPC bid research, keyword competition, seed keyword expansion, keyword mining. Even if the user does not explicitly mention "Nexscope", if their need involves finding more related keywords and their search volume, competition, and other metrics starting from a seed keyword, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-expansion-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_expansion_v2`

`POST https://api.nexscope.ai/amazon/keywordExpansionV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-expansion-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Target marketplace code. Options: us, uk, de, in, ca, fr, it, es, mx, jp. Default us |  |
| `searchTerms` | string | Yes | Seed keyword (single keyword string) |  |
| `needCount` | integer | No | Total number of results returned |  |
| `sort` | string | No | Sort field, default -monthly_search_volume_exact (exact search volume descending) |  |
| `minMonthlySearchVolumeExact` | integer | No | Minimum exact search volume |  |
| `maxMonthlySearchVolumeExact` | integer | No | Maximum exact search volume |  |
| `minMonthlySearchVolumeBroad` | integer | No | Minimum broad search volume |  |
| `maxMonthlySearchVolumeBroad` | integer | No | Maximum broad search volume |  |
| `minWordCount` | integer | No | Minimum word count for keywords (for filtering long-tail keywords) |  |
| `maxWordCount` | integer | No | Maximum word count for keywords |  |
| `minOrganicProductCount` | integer | No | Minimum organic product count |  |
| `maxOrganicProductCount` | integer | No | Maximum organic product count |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-expansion-v2.json request.json
python3 examples/python/run.py amazon-keyword-expansion-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-expansion-v2 request.json --dry-run
```

### Published request example

```json
{
  "searchTerms": "phone case",
  "needCount": 10,
  "marketplace": "us"
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-expansion-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-expansion-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "keywordInfoList": [
      {
        "monthlySearchVolumeExact": 1,
        "monthlySearchVolumeBroad": 1,
        "monthlyTrend": 1,
        "quarterlyTrend": 1,
        "relevancyScore": 1,
        "easeOfRankingScore": 1,
        "organicProductCount": 1,
        "sponsoredProductCount": 1,
        "ppcBidExact": 1,
        "ppcBidBroad": 1,
        "spBrandAdBid": 1,
        "recommendedPromotions": 1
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
