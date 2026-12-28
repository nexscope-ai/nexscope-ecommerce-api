# Ozon Product Detail API

Nexscope Ozon Russia SKU full detail query for one product ID per call, returning price, discount, Ozon Card price, rating, review count, stock, sales, revenue, revenue potential/lost revenue, listing date, images, and the complete product card.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_product_detail_v2`

`POST https://api.nexscope.ai/ozon/productDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productId` | integer\|string | Yes | One Ozon product SKU as an integer or string; arrays and productIds are not accepted |  |
| `startDate` | string | No | Statistics start date, format YYYY-MM-DD; latest is yesterday |  |
| `endDate` | string | No | Statistics end date, format YYYY-MM-DD; latest is yesterday |  |
| `includeFbs` | boolean | No | Whether to include FBS data for the requested SKU |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-product-detail-v2.json request.json
python3 examples/python/run.py ozon-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "includeFbs": false,
  "startDate": "2025-03-01",
  "endDate": "2025-03-31",
  "productId": 1786874757
}
```

## Response

[Complete response definition](../../schemas/ozon-product-detail-v2.response.json) · [Response example](../../examples/responses/ozon-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "successCount": 1,
    "failedCount": 0,
    "failures": [],
    "products": [
      {
        "productId": 1786874757,
        "sellerId": 1,
        "sellerIsBestSeller": false,
        "nicheId": 1,
        "firstDate": "2025-03-01",
        "updated": "2025-03-31 12:00:00",
        "imageUrl": "https://example.com/image.jpg",
        "imageCount": 1,
        "productImageUrls": [],
        "productPageUrl": "https://example.com/image.jpg",
        "price": 1,
        "oldPrice": 1,
        "ozonCardPrice": 1,
        "discount": 1,
        "rating": 1,
        "reviewCount": 1,
        "balance": 1,
        "salesPerDay": 1,
        "salesPerDayWithStock": 1,
        "dailySalesRevenue": 1,
        "dailySalesRevenueWithStock": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "previousSalesUnits": 1,
        "previousRevenue": 1,
        "revenuePotential": 1,
        "lostProfit": 1,
        "lostProfitPercent": 1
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
