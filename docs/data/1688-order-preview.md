# 1688 Order Preview API

Order Preview for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user and an Alipay account bound to that same 1688 buyer account. If 1688 returns BUYER_NOT_BIND_ALIPAY, complete the binding on 1688 before retrying. Procurement responses are live; do not cache or automatically retry writes. Stop on status=false even if the envelope succeeds. Totals are cents; cargo prices are CNY yuan. Inspect every previewResults entry before creating an order. Optional buyerAccountId selects one authorized buyer. Omit it for the original default buyer; never pass accountName or multiple IDs as a selector.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/1688-order-preview?view=api&co-from=github-ecommerce-api)

Category: 1688 Procurement · Data API · Contract refreshed: 2026-12-09

## Endpoint

MCP tool: `nexscope_data_alibaba1688_order_preview`

`POST https://api.nexscope.ai/alibaba1688/orderPreview`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`. Invoking the API consumes credits. This is a Nexscope endpoint; do not supply a supplier API key or OAuth access token.

## Authorization, placeholders and confirmation

Read the [1688 authorization and procurement guide](../1688-procurement-guide.md) before calling. Product, SKU, address, order and logistics identifiers in examples are placeholders, not verified records. Replace them with records accessible to your own authorized buyer account; keep IDs as strings. Confirmation examples deliberately use `false`; set the operation-specific boolean to `true` only after explicit confirmation of the exact action. Never automatically retry an uncertain write.

## Request parameters

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `buyerAccountId` | string | No | Select one buyer from authorizedStores; omit for default. | UUID |
| `addressId` | string | No | Select from receiveAddressList. | {} |
| `addressParam` | object | No | addressParam | {} |
| `cargoParamList` | array | Yes | cargoParamList | {"minItems": 1} |
| `flow` | string | No | Order flow; defaults to general when omitted. | {"allowedValues": ["general", "fenxiao", "boutiquefenxiao"], "defaultValue": "general"} |
| `isvBizType` | string | No | Cross-border business type. | {"allowedValues": ["cross", "cross_daigou", "cross_distribution"]} |
| `useBorderLogisticsSolution` | boolean | No | Whether to use a cross-border logistics solution. | {} |
| `crossBorderLogisticsSolutionId` | string | No | Cross-border logistics solution sourceId. | {} |
| `invoiceParam` | object | No | Optional invoice details for order preview. | {} |

The [complete request definition](../../schemas/1688-order-preview.request.json) contains nested fields and conditional requirements. Required alternatives: `[{"fields": ["addressId", "addressParam"], "message": "Provide addressId or addressParam."}]`. Preserve the documented names and types; examples are illustrative.

## Call this API

Copy the sample, replace illustrative values, and inspect it without sending a request:

```bash
cp payloads/1688-order-preview.json request.json
python3 examples/python/run.py 1688-order-preview request.json --dry-run
# Alternatively: node examples/javascript/run.mjs 1688-order-preview request.json --dry-run
# After reviewing parameters and authorizing the call, remove --dry-run to submit once.
```

### Published request example

```json
{
  "addressId": "987654321012345678",
  "flow": "general",
  "cargoParamList": [
    {
      "offerId": "1234567890123456789",
      "specId": "example-spec",
      "quantity": 2
    }
  ]
}
```

## Response

Check Nexscope outer `code == 0` before reading `data`; HTTP 200 alone is not business success. `cost` is elapsed milliseconds, not credits. Inspect nested business results and partial failures before taking dependent actions. The [complete response definition](../../schemas/1688-order-preview.response.json) and example below are current production documentation snapshots, not a live buyer/order test result.

If the authorized 1688 buyer account has no Alipay binding, the preview returns `data.status=false` with a message telling the buyer to bind Alipay on 1688. Do not create an order until a new preview succeeds. The provider diagnostic code for this condition is `BUYER_NOT_BIND_ALIPAY`; it is not a separate required request parameter.

```json
{
  "data": {
    "status": true,
    "sumPayment": 840,
    "sumCarriage": 0,
    "discountFee": 0,
    "cargoList": [
      {
        "offerId": "1234567890123456789",
        "quantity": 2,
        "finalUnitPrice": 4.2,
        "amount": 8.4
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

Keep the request trace when reporting errors. Do not infer authorization, order creation or payment success from a redirect, process exit or missing identifier alone.
