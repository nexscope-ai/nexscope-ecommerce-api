# Amazon Keyword Intelligence API

Query and analyze Amazon ABA (Brand Analytics) search term data, covering 15 marketplaces with nearly 3 years of weekly data. Trigger when the user mentions ABA data, Amazon search term analysis, keyword mining, search ranking trends, market opportunity analysis, seasonal keywords, high-click low-conversion analysis, blue ocean keyword discovery, competitor keyword analysis, ABA data, search term report, keyword mining, search ranking trends, blue ocean keywords, click share, conversion share, seasonal keywords, market opportunity analysis, competitor keywords. Even if the user does not explicitly mention "ABA", if their need involves Amazon search term data and ranking analysis, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-keyword-intelligence-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_keyword_intelligence_v2`

`POST https://api.nexscope.ai/amazon/keywordIntelligenceV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-keyword-intelligence-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `analysisDescription` | string | Yes | Natural language description that precisely expresses the query intent |  |
| `region` | string | No | Site code, default US. Options: US, DE, BR, CA, AU, JP, AE, ES, FR, IT, SA, TR, MX, SE, NL |  |
| `createDownloadUrl` | boolean | No | Whether to generate a CSV download link, default false |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-keyword-intelligence-v2.json request.json
python3 examples/python/run.py amazon-keyword-intelligence-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-keyword-intelligence-v2 request.json --dry-run
```

### Published request example

```json
{
  "createDownloadUrl": false,
  "region": "US",
  "analysisDescription": "Find Amazon Brand Analytics search demand for phone case in the US marketplace"
}
```

## Response

[Complete response definition](../../schemas/amazon-keyword-intelligence-v2.response.json) · [Response example](../../examples/responses/amazon-keyword-intelligence-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "success": false,
    "tables": [
      {
        "data": [],
        "columns": []
      }
    ],
    "total": 1,
    "downloadUrl": "https://example.com/image.jpg",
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
