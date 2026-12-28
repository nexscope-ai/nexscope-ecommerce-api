# 1688 Order List API

List one page of the current buyer's 1688 orders. Current and historical tables are paged separately. Uses the currently authenticated Nexscope user's 1688 buyer authorization. Orders are read live through the existing 1688 connection. The buyer identity comes from the server, and results are not cached. Optional buyerAccountId selects one authorized buyer. Omit it for the original default buyer; never pass accountName or multiple IDs as a selector. sellerLoginId and sellerMemberId filter sellers within the selected buyer only.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/1688-order-list?view=api&co-from=github-ecommerce-api)

Category: 1688 Procurement · Data API · Contract refreshed: 2026-12-09

## Endpoint

MCP tool: `nexscope_data_alibaba1688_order_list`

`POST https://api.nexscope.ai/alibaba1688/orderList`

Use `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`. Read the [procurement guide](../1688-procurement-guide.md) before sending a request.

## Request parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `buyerAccountId` | string | No | Stable ID from authorizedStores. Omit for the default buyer; pass one ID to select a buyer. |
| `page` | integer | No | Page number, starting at 1. |
| `pageSize` | integer | No | Orders per page, 1 to 20. |
| `orderStatus` | string | No | Original 1688 order status filter. |
| `refundStatus` | string | No | Refund status filter. |
| `createStartTime` | string | No | Creation start time with a timezone. |
| `createEndTime` | string | No | Creation end time with a timezone. |
| `modifyStartTime` | string | No | Modification start time with a timezone. |
| `modifyEndTime` | string | No | Modification end time with a timezone. |
| `sellerLoginId` | string | No | Seller login filter; does not switch the buyer. |
| `sellerMemberId` | string | No | Seller member filter; does not switch the buyer. |
| `productName` | string | No | Product name filter. |
| `isHis` | boolean | No | False selects current orders; true selects historical orders. |

[Complete request schema](../../schemas/1688-order-list.request.json) · [Request sample](../../payloads/1688-order-list.json)

## Response

[Complete response schema](../../schemas/1688-order-list.response.json). Check the outer `code` and the business result.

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
