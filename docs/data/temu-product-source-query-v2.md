# Temu Product Source Query API

Filter Temu products by multiple dimensions (keyword/product ID/store ID, front/backend categories, price, rating, reviews, total/weekly/daily sales, listing date, fully-managed/semi-managed, semi-managed regions, tags, etc.). Triggered when users mention Temu products, Temu product selection, Pinduoduo cross-border, Temu bestsellers, Temu semi-managed, fully-managed products, Temu product query, or temu items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing sales/ratings/prices, or filtering products on Temu.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-product-source-query-v2?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_product_source_query_v2`

`POST https://api.nexscope.ai/temu/productSourceQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-product-source-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKey` | string | No | Keyword or product ID / store ID |  |
| `categoryHome` | string | No | Front-end category ID |  |
| `categoryBackend` | string | No | Back-end category ID |  |
| `priceBegin` | number | No | Price range start (USD), combined to form upstream price |  |
| `priceEnd` | number | No | Price range end (USD) |  |
| `ratingBegin` | number | No | Rating range start, combined to form upstream rating |  |
| `ratingEnd` | number | No | Rating range end |  |
| `reviewsBegin` | integer | No | Review count range start, combined to form reviews |  |
| `reviewsEnd` | integer | No | Review count range end |  |
| `salesTotalBegin` | integer | No | Total sales range start, combined to form sales_total |  |
| `salesTotalEnd` | integer | No | Total sales range end |  |
| `salesWeeklyBegin` | integer | No | Weekly sales range start, combined to form sales_weekly |  |
| `salesWeeklyEnd` | integer | No | Weekly sales range end |  |
| `salesDailyBegin` | integer | No | Daily sales range start, combined to form sales_daily |  |
| `salesDailyEnd` | integer | No | Daily sales range end |  |
| `publishTimeBegin` | string | No | Listing date range start, combined to form publish_time |  |
| `publishTimeEnd` | string | No | Listing date range end |  |
| `soldOut` | integer | No | Whether delisted: 0=Listed, 1=Delisted |  |
| `isLocal` | integer | No | Whether semi-managed: 0=Fully managed, 1=Semi-managed |  |
| `region` | string | No | Semi-managed regions, comma-separated |  |
| `tags` | string | No | Product tags, comma-separated |  |
| `customTags` | string | No | Custom tags, comma-separated |  |
| `sortBy` | string | No | Sort field+direction: order_week-0 (weekly sales descending, default), price-0, order_total-0, rating-0, etc. |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Results per page, max 100, recommended not to exceed 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-product-source-query-v2.json request.json
python3 examples/python/run.py temu-product-source-query-v2 request.json --dry-run
node examples/javascript/run.mjs temu-product-source-query-v2 request.json --dry-run
```

### Published request example

```json
{
  "page": 1,
  "searchKey": "phone case",
  "pageSize": 20
}
```

## Response

[Complete response definition](../../schemas/temu-product-source-query-v2.response.json) · [Response example](../../examples/responses/temu-product-source-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "productNum": 1,
    "products": [
      {
        "productId": "example-id",
        "logoUrl": "https://example.com/image.jpg",
        "storeId": "example-id"
      }
    ],
    "columns": []
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
