# Amazon Ads Reporting API

Create, poll, and download governed Amazon Ads reports.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-ads-reporting?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_ads_reporting`

`POST https://api.nexscope.ai/amazon/adsReporting`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-ads-reporting.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `connectionId` | integer | Yes | Owned Amazon Ads connection ID. |  |
| `reportId` | string | No | Existing report ID; when present the API polls that report. |  |
| `reportTypeId` | string | No | Report type required by a new report unless configuration supplies it. |  |
| `adProduct` | string | No | Ad product required by a new report unless configuration supplies it. |  |
| `groupBy` | array | No | Report grouping fields. |  |
| `columns` | array | No | Requested report columns. |  |
| `name` | string | No | Optional report name. |  |
| `startDate` | string | No | Inclusive report start date for a new report. |  |
| `endDate` | string | No | Inclusive report end date for a new report. |  |
| `timeUnit` | string | No | Optional report time unit. |  |
| `format` | string | No | Optional report format. |  |
| `filters` | array | No | Optional report filters. |  |
| `configuration` | object | No | Complete Amazon Ads reporting configuration; may replace reportTypeId/adProduct/groupBy/columns. |  |
| `documentToken` | string | No | Backend-issued token for downloading a completed report. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-ads-reporting.json request.json
python3 examples/python/run.py amazon-ads-reporting request.json --dry-run
node examples/javascript/run.mjs amazon-ads-reporting request.json --dry-run
```

### Published request example

```json
{
  "endDate": "2026-07-31",
  "groupBy": [
    "campaign"
  ],
  "connectionId": 123,
  "adProduct": "SPONSORED_PRODUCTS",
  "reportTypeId": "spCampaigns",
  "startDate": "2026-07-01",
  "columns": [
    "campaignId",
    "impressions"
  ]
}
```

## Response

[Complete response definition](../../schemas/amazon-ads-reporting.response.json) · [Response example](../../examples/responses/amazon-ads-reporting.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "status": "PENDING",
    "reportId": "report-id",
    "documentToken": "opaque-document-token",
    "content": {},
    "contentType": "application/json"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
