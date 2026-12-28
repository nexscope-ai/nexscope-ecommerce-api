# Amazon Ads SP Insights Report Status API

Amazon Ads SP Insights Report Status using an owned Amazon Ads connection.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-ads-sp-insights-report-status?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_ads_sp_insights_report_status`

`POST https://api.nexscope.ai/amazon/adsSpInsightsReportStatus`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-ads-sp-insights-report-status.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `connectionId` | integer | Yes | Owned Amazon Ads connection ID; profile and region are resolved by the backend. |  |
| `reportId` | string | Yes | Existing report ID; polling never creates another report. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-ads-sp-insights-report-status.json request.json
python3 examples/python/run.py amazon-ads-sp-insights-report-status request.json --dry-run
node examples/javascript/run.mjs amazon-ads-sp-insights-report-status request.json --dry-run
```

### Published request example

```json
{
  "connectionId": 123,
  "reportId": "report-id"
}
```

## Response

[Complete response definition](../../schemas/amazon-ads-sp-insights-report-status.response.json) · [Response example](../../examples/responses/amazon-ads-sp-insights-report-status.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "status": "PENDING",
    "reportId": "report-id"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
