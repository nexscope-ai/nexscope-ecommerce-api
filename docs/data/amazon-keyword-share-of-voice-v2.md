# Amazon Keyword Share Of Voice API

Nexscope keyword Share of Voice analysis, returning brand visibility share across the first 3 pages of Amazon search results (organic/ad/combined), 30-day exact search volume, median PPC bid, and TOP3 ASIN click and conversion data, covering 10 marketplaces. Trigger when the user mentions brand market share, brand voice share, search result brand distribution, Share of Voice, SOV analysis, brand competitive landscape, ad slot share, organic ranking brand share, PPC bid analysis, brand monopoly analysis, keyword share of voice, brand visibility, organic vs sponsored share, brand dominance, PPC bid analysis, search result brand distribution, competitive landscape, weighted SOV, top ASIN clicks conversions. Even if the user does not explicitly mention "Share of Voice" or "SOV", if their need involves analyzing brand market share or competitive landscape in Amazon keyword search results, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-share-of-voice-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_share_of_voice_v2`

`POST https://api.nexscope.ai/amazon/keywordShareOfVoiceV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-share-of-voice-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Target marketplace code. Options: us, uk, de, in, ca, fr, it, es, mx, jp |  |
| `keyword` | string | Yes | Keyword to query |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-share-of-voice-v2.json request.json
python3 examples/python/run.py amazon-keyword-share-of-voice-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-share-of-voice-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "us",
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-share-of-voice-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-share-of-voice-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "shareOfVoice": {
      "id": "example-id",
      "estimated30DaySearchVolume": 1,
      "exactSuggestedBidMedian": 1,
      "productCount": 1,
      "updatedAt": "2026-01-01",
      "topAsinsModelStartDate": "B072MQ5BRX",
      "topAsinsModelEndDate": "B072MQ5BRX",
      "brands": [
        {
          "organicProducts": 1,
          "sponsoredProducts": 1,
          "combinedProducts": 1,
          "organicBasicSov": 1,
          "organicWeightedSov": 1,
          "sponsoredBasicSov": 1,
          "sponsoredWeightedSov": 1,
          "combinedBasicSov": 1,
          "combinedWeightedSov": 1,
          "organicAveragePosition": 1,
          "sponsoredAveragePosition": 1,
          "combinedAveragePosition": 1,
          "organicAveragePrice": 1,
          "sponsoredAveragePrice": 1,
          "combinedAveragePrice": 1
        }
      ],
      "topAsins": [
        {
          "asin": "B072MQ5BRX",
          "clicks": 1,
          "conversions": 1,
          "conversionRate": 1
        }
      ]
    }
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
