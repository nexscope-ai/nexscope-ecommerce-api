# Tiktok Product Discovery API

Search and filter TikTok global e-commerce products based on Nexscope data, supporting keyword search, multi-dimensional filtering (category, shop type, commission rate, sales, creator count, etc.) and sorting. Trigger when users mention TikTok product selection, TikTok product search, TikTok product data, TikTok creator sales, TikTok commission rate, TikTok bestseller tracking, TikTok GMV analysis, TikTok product search, TikTok product research, TikTok creator sales, TikTok commission rate, TikTok GMV analysis, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves searching product data or analyzing product performance on TikTok.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-discovery-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_discovery_v2`

`POST https://api.nexscope.ai/tiktok/productDiscoveryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-discovery-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | No | Search keyword (fuzzy match on product title) |  |
| `region` | string | No | Market region code. Options: US (United States), GB (United Kingdom), MX (Mexico), ES (Spain), DE (Germany), IT (Italy), FR (France), ID (Indonesia), VN (Vietnam), MY (Malaysia), TH (Thailand), PH (Philippines), BR (Brazil), JP (Japan), SG (Singapore) |  |
| `category` | string | No | English category name, automatically matched to TikTok category ID. Non-English input must be translated to English first |  |
| `shopType` | integer | No | Store type: 1=local store, 2=cross-border store |  |
| `isTopSelling` | boolean | No | Filter hot-selling products only |  |
| `isNewListed` | boolean | No | Filter newly listed products only |  |
| `isSshop` | boolean | No | Filter TikTok fully managed (S-shop) products only |  |
| `isFreeShipping` | boolean | No | Filter free shipping products only |  |
| `isLocalWarehouse` | boolean | No | Filter local warehouse shipping products only |  |
| `unitsSoldRange` | object | No | Sales volume range filter, format: {"min": 100, "max": 5000} |  |
| `commissionRateRange` | object | No | Commission rate range filter, format: {"min": 0.05, "max": 0.20} (decimal, 0.10=10%) |  |
| `creatorCountRange` | object | No | Creator count range filter, format: {"min": 10, "max": 500} |  |
| `orderField` | string | No | Sort field: day7_units_sold (7-day sales), day7_gmv (7-day GMV), commission_rate (commission rate), total_units_sold (total sales), total_gmv (total GMV), creator_count (creator count). Default descending order |  |
| `page` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Items per page, max 10, default 10 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-discovery-v2.json request.json
python3 examples/python/run.py tiktok-product-discovery-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-product-discovery-v2 request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "page": 1,
  "pageSize": 10,
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-discovery-v2.response.json) · [Response example](../../examples/responses/tiktok-product-discovery-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "region": "US",
        "price": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "totalSaleCnt": 1,
        "totalSale1dCnt": 1,
        "totalSale7dCnt": 1,
        "totalSale28dCnt": 1,
        "totalSale90dCnt": 1,
        "totalSaleGmvAmt": 1,
        "totalSaleGmv7dAmt": 1,
        "totalSaleGmv28dAmt": 1,
        "totalVideoCnt": 1,
        "totalLiveCnt": 1,
        "totalIflCnt": 1,
        "productCommissionRate": 1,
        "productRating": 1,
        "reviewCount": 1,
        "skuCount": 1,
        "shopSellerId": "example-id",
        "shopTotalUnitsSold": 1,
        "isCrossBorder": 1,
        "availableDate": "2026-01-01",
        "tiktokUrl": "https://example.com/image.jpg",
        "imageUrl": "https://example.com/image.jpg"
      }
    ],
    "columns": [],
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
