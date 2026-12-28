# 1688 Authorize URL API

Authorize URL for the currently authenticated Nexscope user. Use your Nexscope API key. Complete authorization manually, then verify ACTIVE and expired=false. Before previewing or placing an order, bind Alipay to that same 1688 buyer account on 1688. OAuth authorization alone does not complete this step. Procurement responses are live; do not cache or automatically retry writes. With createNew=true, add another buyer. With buyerAccountId, reauthorize that buyer. Omit both to reauthorize the default buyer. The two selectors cannot be combined.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/1688-authorize-url?view=api&co-from=github-ecommerce-api)

Category: 1688 Procurement · Data API · Contract refreshed: 2026-12-09

## Endpoint

MCP tool: `nexscope_data_alibaba1688_authorize_url`

`POST https://api.nexscope.ai/alibaba1688/authorizeUrl`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`. Invoking the API consumes credits. This is a Nexscope endpoint; do not supply a supplier API key or OAuth access token.

## Authorization, placeholders and confirmation

Read the [1688 authorization and procurement guide](../1688-procurement-guide.md) before calling. Product, SKU, address, order and logistics identifiers in examples are placeholders, not verified records. Replace them with records accessible to your own authorized buyer account; keep IDs as strings. Confirmation examples deliberately use `false`; set the operation-specific boolean to `true` only after explicit confirmation of the exact action. Never automatically retry an uncertain write.

## Request parameters

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `createNew` | boolean | No | Add a new buyer; cannot be combined with buyerAccountId. | {} |
| `buyerAccountId` | string | No | Reauthorize one buyer from authorizedStores; omit for default. | UUID |
| `accountName` | string | Yes | Display name for this authorization. | {} |

The [complete request definition](../../schemas/1688-authorize-url.request.json) contains nested fields and conditional requirements. Required alternatives: `[]`. Preserve the documented names and types; examples are illustrative.

## Call this API

Copy the sample, replace illustrative values, and inspect it without sending a request:

```bash
cp payloads/1688-authorize-url.json request.json
python3 examples/python/run.py 1688-authorize-url request.json --dry-run
# Alternatively: node examples/javascript/run.mjs 1688-authorize-url request.json --dry-run
# After reviewing parameters and authorizing the call, remove --dry-run to submit once.
```

### Published request example

```json
{
  "accountName": "My 1688 account"
}
```

## Response

Check Nexscope outer `code == 0` before reading `data`; HTTP 200 alone is not business success. `cost` is elapsed milliseconds, not credits. Inspect nested business results and partial failures before taking dependent actions. The [complete response definition](../../schemas/1688-authorize-url.response.json) and example below are current production documentation snapshots, not a live buyer/order test result.

```json
{
  "data": {
    "buyerAccountId": "11111111-1111-1111-1111-111111111111",
    "authorizeUrl": "https://auth.1688.com/example"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```

Keep the request trace when reporting errors. Do not infer authorization, order creation or payment success from a redirect, process exit or missing identifier alone.
