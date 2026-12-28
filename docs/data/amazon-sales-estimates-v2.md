# Amazon Sales Estimates API

Nexscope ASIN sales estimates query, returning daily estimated sales and latest known price for a specified ASIN over a given time period, covering 10 marketplaces including US, UK, Germany, and Japan. Triggered when users mention ASIN sales estimates, ASIN daily sales, sales estimation, competitor sales monitoring, average daily sales, sales trends, product sales tracking, Nexscope sales data, sales estimates, daily sales, estimated units sold, ASIN sales tracking, competitor sales monitoring, product sales trend, daily unit sales. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves viewing daily estimated sales data for an Amazon ASIN over a time period.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-sales-estimates-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_sales_estimates_v2`

`POST https://api.nexscope.ai/amazon/salesEstimatesV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-sales-estimates-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Target marketplace code. Options: us, uk, de, in, ca, fr, it, es, mx, jp |  |
| `asin` | string | Yes | Amazon ASIN to query |  |
| `startDate` | string | Yes | Start date (format: YYYY-MM-DD) |  |
| `endDate` | string | Yes | End date (format: YYYY-MM-DD); must be earlier than the current date |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-sales-estimates-v2.json request.json
python3 examples/python/run.py amazon-sales-estimates-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-sales-estimates-v2 request.json --dry-run
```

### Published request example

```json
{
  "marketplace": "us",
  "asin": "B072MQ5BRX",
  "startDate": "2026-01-01",
  "endDate": "2026-01-01"
}
```

## Response

[Complete response definition](../../schemas/amazon-sales-estimates-v2.response.json) · [Response example](../../examples/responses/amazon-sales-estimates-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "salesEstimateList": [
      {
        "asin": "B072MQ5BRX",
        "id": "example-id",
        "parentAsin": "B072MQ5BRX",
        "isParent": false,
        "isVariant": false,
        "isStandalone": false,
        "variants": [],
        "dailyEstimates": [
          {
            "date": "2026-01-01",
            "estimatedUnitsSold": 1,
            "lastKnownPrice": 1
          }
        ]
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
