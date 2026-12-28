# Amazon Ads SP Insights Report Download API

Amazon Ads SP Insights Report Download using an owned Amazon Ads connection.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-ads-sp-insights-report-download?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_ads_sp_insights_report_download`

`POST https://api.nexscope.ai/amazon/adsSpInsightsReportDownload`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-ads-sp-insights-report-download.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `connectionId` | integer | Yes | Owned Amazon Ads connection ID; profile and region are resolved by the backend. |  |
| `documentToken` | string | Yes | Backend-issued token from a completed report part, consumed by the existing download workflow. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-ads-sp-insights-report-download.json request.json
python3 examples/python/run.py amazon-ads-sp-insights-report-download request.json --dry-run
node examples/javascript/run.mjs amazon-ads-sp-insights-report-download request.json --dry-run
```

### Published request example

```json
{
  "connectionId": 123,
  "documentToken": "opaque-document-token"
}
```

## Response

[Complete response definition](../../schemas/amazon-ads-sp-insights-report-download.response.json) · [Response example](../../examples/responses/amazon-ads-sp-insights-report-download.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "contentType": "text/csv",
    "content": "date.value,metric.impressions\n2026-08-01,10\n"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
