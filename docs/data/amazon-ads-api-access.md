# Amazon Ads API Access

Authorize Amazon Ads and inspect owned connections and profiles.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-ads-api-access?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_ads_api_access`

`POST https://api.nexscope.ai/amazon/adsApiAccess`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-ads-api-access.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | Yes | Operation: authorize, connections, or profiles. |  |
| `region` | string | Yes | Required when operation=authorize. Amazon Ads region: NA, EU, or FE. |  |
| `marketplaceId` | string | Yes | Required when operation=authorize. Amazon marketplace identifier. |  |
| `accountName` | string | No | Optional display name for the authorization request. |  |
| `connectionId` | integer | No | Required when operation=profiles. Owned Amazon Ads connection ID. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-ads-api-access.json request.json
python3 examples/python/run.py amazon-ads-api-access request.json --dry-run
node examples/javascript/run.mjs amazon-ads-api-access request.json --dry-run
```

### Published request example

```json
{
  "region": "NA",
  "marketplaceId": "ATVPDKIKX0DER",
  "operation": "authorize",
  "accountName": "US Ads account"
}
```

## Response

[Complete response definition](../../schemas/amazon-ads-api-access.response.json) · [Response example](../../examples/responses/amazon-ads-api-access.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "authorizationUrl": "https://example.com/authorize",
    "state": "opaque-state",
    "expiresAt": "1760000000000",
    "connections": [],
    "profiles": [
      {
        "profileId": "123456789",
        "countryCode": "US",
        "currencyCode": "USD"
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
