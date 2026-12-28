# Shopify Product Query API

Filter Shopify standalone store products by multiple dimensions (keyword/URL, price, weekly sales, listing date, Facebook ads, competitiveness, supplier availability, shipping country, etc.). Triggered when users mention Shopify products, Shopify product selection, standalone store product selection, Shopify bestsellers, Shopify dropshipping, standalone store sourcing, Facebook ad products, Shopify product query, or shopify items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing weekly sales/revenue/competitiveness, or filtering products on Shopify standalone stores.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/shopify-product-query-v2?view=api&co-from=github-ecommerce-api)

Category: Shopify Commerce · Data API

## Endpoint

MCP tool: `nexscope_shopify_product_query_v2`

`POST https://api.nexscope.ai/shopify/productQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/shopify-product-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKey` | string | No | Keyword or Shopify product/store URL |  |
| `priceMin` | number | No | Price range start (USD), combined with priceMax to form upstream price |  |
| `priceMax` | number | No | Price range end (USD) |  |
| `salesWeeklyMin` | integer | No | Weekly sales range start |  |
| `salesWeeklyMax` | integer | No | Weekly sales range end |  |
| `publishedTimeBegin` | string | No | Listing date range start |  |
| `publishedTimeEnd` | string | No | Listing date range end |  |
| `facebookAd` | integer | No | Has Facebook ad: 1=Yes |  |
| `competitionMin` | integer | No | Competition (number of stores selling) range start |  |
| `competitionMax` | integer | No | Competition (number of stores selling) range end |  |
| `hasSupplier` | integer | No | Has supplier: 1=Yes, 0=No |  |
| `showDeleted` | integer | No | Show delisted products: 1=Yes, 0=No |  |
| `country` | string | No | Shipping country (two-letter country code, e.g., US) |  |
| `sortBy` | integer | No | Sort field (default 14=Weekly sales descending; also includes price/ad count/competition/revenue etc. values, see enumeration below) |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Results per page, default 20, max 100, recommended not to exceed 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/shopify-product-query-v2.json request.json
python3 examples/python/run.py shopify-product-query-v2 request.json --dry-run
node examples/javascript/run.mjs shopify-product-query-v2 request.json --dry-run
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

[Complete response definition](../../schemas/shopify-product-query-v2.response.json) · [Response example](../../examples/responses/shopify-product-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "productNum": 1,
    "products": [
      {
        "productId": "example-id",
        "previewImageUrl": "https://example.com/image.jpg",
        "storeId": "example-id",
        "shopId": "example-id"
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
