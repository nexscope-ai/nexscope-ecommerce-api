# Walmart Product Detail API

Query Walmart product details via Nexscope, including pricing history and sales trends. Trigger when users mention Walmart product detail, Walmart product data, Nexscope, Walmart price trends, Walmart sales trends, Walmart product detail, Walmart price history, Walmart sales trend, Nexscope product. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing detailed information, historical price changes, or sales trends for a single Walmart product.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/walmart-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: Walmart Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_walmart_product_detail_v2`

`POST https://api.nexscope.ai/walmart/productDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/walmart-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productId` | integer | Yes | Product ID (ItemId), the numeric ID contained in the product detail link. For example: the 5169493923 in https://www.walmart.com/ip/5169493923 |  |
| `includeStats` | boolean | No | Whether to include historical price/historical sales, default true |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/walmart-product-detail-v2.json request.json
python3 examples/python/run.py walmart-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs walmart-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "productId": "5169493923",
  "includeStats": true
}
```

## Response

[Complete response definition](../../schemas/walmart-product-detail-v2.response.json) · [Response example](../../examples/responses/walmart-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "usItemId": 1,
        "productId": "example-id",
        "price": 1,
        "wasPrice": 1,
        "minPrice": 1,
        "rating": 1,
        "reviews": 1,
        "salesEstimate": 1,
        "revenue": 1,
        "productPageUrl": "https://example.com/image.jpg",
        "imageUrl": "https://example.com/image.jpg",
        "departmentId": 1,
        "listingScore": 1,
        "contentScore": 1,
        "outOfStock": 1,
        "sponsored": 1,
        "isBranded": 1,
        "multipleOptionsAvailable": 1,
        "updatedAt": "2026-01-01T00:00:00.000000Z",
        "stats": {
          "price": [],
          "sales": []
        }
      }
    ],
    "columns": [],
    "costTime": 1,
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
