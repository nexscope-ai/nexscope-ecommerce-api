# Amazon Opportunity Report By Keyword API

Query Amazon business insight reports by keyword, covering six dimensions: market potential, product characteristics, user reviews, customer profiles, search trends, and pricing analysis with AI-powered comprehensive analysis. Trigger when users mention Amazon business insights, market opportunity reports, product selection reports, competitive landscape, consumer profiles, pricing analysis, niche market research, or similar terms. Even if the user does not explicitly say "business insights," trigger this skill whenever their request involves a comprehensive market opportunity assessment or report generation for an Amazon keyword.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-opportunity-report-by-keyword-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_amazon_opportunity_report_by_keyword_v2`

`POST https://api.nexscope.ai/amazon/opportunityReportByKeywordV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-opportunity-report-by-keyword-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `site` | string | Yes | Amazon site code, currently only supports US |  |
| `keyword` | string | Yes | Search keyword for the insight report |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-opportunity-report-by-keyword-v2.json request.json
python3 examples/python/run.py amazon-opportunity-report-by-keyword-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-opportunity-report-by-keyword-v2 request.json --dry-run
```

### Published request example

```json
{
  "site": "US",
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/amazon-opportunity-report-by-keyword-v2.response.json) · [Response example](../../examples/responses/amazon-opportunity-report-by-keyword-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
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
