# Tiktok Batch Product Detail API

Batch query TikTok product detail data, including multi-period sales and GMV (1d/7d/15d/30d/60d/90d/cumulative), live sales and live GMV, promoting video and creator data, views, price, rating, review count, commission rate, and delisted/fully-managed status. Supports batch retrieval by product ID or TikTok Shop product URL. Trigger when users mention TikTok product detail, batch query TikTok products, TikTok product sales analysis, TikTok product GMV, TikTok live sales, TikTok influencer sales data, TikTok product price rating, batch get TikTok product info, Nexscope product detail, TikTok product detail, batch product lookup, TikTok sales analysis, TikTok GMV, TikTok live sales, TikTok influencer data. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves batch retrieval of detailed TikTok product sales and marketing data by product ID or product URL.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-batch-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_batch_product_detail_v2`

`POST https://api.nexscope.ai/tiktok/batchProductDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-batch-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productIds` | array | No | List of product IDs (max 1000). Example: ["1729382310407603945", "1729382310407603946"] |  |
| `productUrls` | array | No | List of product URLs (max 1000), in the form https://shop.tiktok.com/us/pdp/<slug>/<productId>?...; the backend will extract the trailing productId from each URL and merge into productIds, not mutually exclusive with productIds |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-batch-product-detail-v2.json request.json
python3 examples/python/run.py tiktok-batch-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-batch-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "productIds": [
    "1732294342978343112"
  ]
}
```

## Response

[Complete response definition](../../schemas/tiktok-batch-product-detail-v2.response.json) · [Response example](../../examples/responses/tiktok-batch-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "region": "US",
        "sellerId": "example-id",
        "categoryId": "example-id",
        "categoryL2Id": "example-id",
        "categoryL3Id": "example-id",
        "minPrice": 1,
        "maxPrice": 1,
        "spuAvgPrice": 1,
        "productRating": 1,
        "reviewCount": 1,
        "productCommissionRate": 1,
        "totalSaleCnt": 1,
        "totalSale1dCnt": 1,
        "totalSale7dCnt": 1,
        "totalSale15dCnt": 1,
        "totalSale30dCnt": 1,
        "totalSale60dCnt": 1,
        "totalSale90dCnt": 1,
        "totalSaleGmvAmt": 1,
        "totalSaleGmv1dAmt": 1,
        "totalSaleGmv7dAmt": 1,
        "totalSaleGmv15dAmt": 1,
        "totalSaleGmv30dAmt": 1,
        "totalSaleGmv60dAmt": 1,
        "totalSaleGmv90dAmt": 1,
        "totalLiveCnt": 1,
        "totalLive1dCnt": 1,
        "totalLive7dCnt": 1,
        "totalLive15dCnt": 1,
        "totalLive30dCnt": 1,
        "totalLive60dCnt": 1,
        "totalLive90dCnt": 1,
        "totalLiveSale1dCnt": 1,
        "totalLiveSale7dCnt": 1,
        "totalLiveSale15dCnt": 1,
        "totalLiveSale30dCnt": 1,
        "totalLiveSale60dCnt": 1,
        "totalLiveSale90dCnt": 1,
        "totalLiveSaleGmv1dAmt": 1,
        "totalLiveSaleGmv7dAmt": 1,
        "totalLiveSaleGmv15dAmt": 1,
        "totalLiveSaleGmv30dAmt": 1,
        "totalLiveSaleGmv60dAmt": 1,
        "totalLiveSaleGmv90dAmt": 1,
        "totalVideoCnt": 1,
        "totalVideo1dCnt": 1,
        "totalVideo7dCnt": 1,
        "totalVideo15dCnt": 1,
        "totalVideo30dCnt": 1,
        "totalVideo60dCnt": 1,
        "totalVideo90dCnt": 1,
        "totalIflCnt": 1,
        "totalIflVideo1dCnt": 1,
        "totalIflVideo7dCnt": 1,
        "totalIflVideo15dCnt": 1,
        "totalIflVideo30dCnt": 1,
        "totalIflVideo60dCnt": 1,
        "totalIflVideo90dCnt": 1,
        "totalIflLive1dCnt": 1,
        "totalIflLive7dCnt": 1,
        "totalIflLive15dCnt": 1,
        "totalIflLive30dCnt": 1,
        "totalIflLive60dCnt": 1,
        "totalIflLive90dCnt": 1,
        "totalViewsCnt": 1,
        "totalViews1dCnt": 1,
        "totalViews7dCnt": 1,
        "totalViews15dCnt": 1,
        "totalViews30dCnt": 1,
        "totalViews60dCnt": 1,
        "totalViews90dCnt": 1,
        "freeShipping": 1,
        "salesFlag": 1,
        "salesTrendFlag": 1,
        "isSShop": 1,
        "offMark": 1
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
