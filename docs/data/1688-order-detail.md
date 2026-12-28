# 1688 Order Detail API

Read an order belonging to the current 1688 buyer, including orders placed directly on 1688. Uses the currently authenticated Nexscope user's 1688 buyer authorization. Orders are read live through the existing 1688 connection. The buyer identity comes from the server, and results are not cached. Optional buyerAccountId selects one authorized buyer. Omit it for the original default buyer; never pass accountName or multiple IDs as a selector.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/1688-order-detail?view=api&co-from=github-ecommerce-api)

Category: 1688 Procurement · Data API · Contract refreshed: 2026-12-09

## Endpoint

MCP tool: `nexscope_data_alibaba1688_order_detail`

`POST https://api.nexscope.ai/alibaba1688/orderDetail`

Use `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`. Read the [procurement guide](../1688-procurement-guide.md) before sending a request.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `buyerAccountId` | string | No | Stable ID from authorizedStores. Omit for the default buyer; pass one ID to select a buyer. |
| `aliOrderId` | string | Yes | Positive 1688 order ID as a JSON string. |

[Complete request schema](../../schemas/1688-order-detail.request.json) · [Request sample](../../payloads/1688-order-detail.json)

## Response

[Complete response schema](../../schemas/1688-order-detail.response.json). Check the outer `code` and the business result.

```json
{
  "data": {},
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```

The example is illustrative; a real response contains the selected buyer's live data.
