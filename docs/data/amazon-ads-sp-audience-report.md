# Amazon Ads SP Audience Report API

Amazon Ads SP Audience Report using an owned Amazon Ads connection.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-ads-sp-audience-report?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_ads_sp_audience_report`

`POST https://api.nexscope.ai/amazon/adsSpAudienceReport`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-ads-sp-audience-report.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `connectionId` | integer | Yes | Owned Amazon Ads connection ID; profile and region are resolved by the backend. |  |
| `startDate` | string | Yes | Inclusive report start date in YYYY-MM-DD. |  |
| `endDate` | string | Yes | Inclusive YYYY-MM-DD date, not after today or before startDate. |  |
| `advertiserAccountId` | string | No | Optional explicit recovery account ID; omitted means unique mapping from the authorized profile. |  |
| `timeUnit` | string | No | DAILY or SUMMARY; defaults to DAILY. |  |
| `detailLevel` | string | No | ACCOUNT, CAMPAIGN or AD_GROUP; defaults to ACCOUNT. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-ads-sp-audience-report.json request.json
python3 examples/python/run.py amazon-ads-sp-audience-report request.json --dry-run
node examples/javascript/run.mjs amazon-ads-sp-audience-report request.json --dry-run
```

### Published request example

```json
{
  "connectionId": 123,
  "startDate": "2026-08-01",
  "endDate": "2026-08-07"
}
```

## Response

[Complete response definition](../../schemas/amazon-ads-sp-audience-report.response.json) · [Response example](../../examples/responses/amazon-ads-sp-audience-report.json)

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
