# Amazon Advertising API

Run a catalogued Amazon Ads entity operation.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-advertising?view=api&co-from=github-ecommerce-api)

Category: Amazon Advertising · Data API

## Endpoint

MCP tool: `nexscope_amazon_advertising`

`POST https://api.nexscope.ai/amazon/advertising`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-advertising.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operationId` | string | Yes | Exact catalog operation ID, for example ads_manager.sp.list_campaigns. |  |
| `connectionId` | integer | Yes | Owned Amazon Ads connection ID. |  |
| `payload` | object | No | Documented fields for the selected operation; required by create/update operations. SP POST /list filters such as campaignIdFilter and stateFilter belong in payload as objects with non-empty include arrays of strings. |  |
| `queryString` | string | No | Optional operation-specific query string without a leading ?; do not use it for SP POST /list filters. |  |
| `adType` | string | No | Required only by ads_manager.sb.create_ads. |  |
| `action` | string | No | preview (default) or confirm for mutations; ignored for reads. |  |
| `confirmationToken` | string | No | Single-use token required when action is confirm. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-advertising.json request.json
python3 examples/python/run.py amazon-advertising request.json --dry-run
node examples/javascript/run.mjs amazon-advertising request.json --dry-run
```

### Published request example

```json
{
  "payload": {
    "maxResults": 10,
    "campaignIdFilter": {
      "include": [
        "123456789"
      ]
    }
  },
  "connectionId": 123,
  "operationId": "ads_manager.sp.list_campaigns"
}
```

## Response

[Complete response definition](../../schemas/amazon-advertising.response.json) · [Response example](../../examples/responses/amazon-advertising.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {},
    "confirmationToken": "opaque-token",
    "expiresAt": "1760000000000"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
