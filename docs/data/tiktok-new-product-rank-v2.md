# Tiktok New Product Rank API

Discover trending new products across 16 TikTok Shop regional markets via Nexscope new product ranking data. Trigger when users mention TikTok new product rankings, TikTok hot-selling products, TikTok Shop bestsellers, short-video e-commerce product selection, TikTok new product discovery, cross-border TikTok product selection, TikTok new product rankings, TikTok bestsellers, short-video product selection, TikTok viral products, new product ranking, TikTok product trends. Even if the user does not explicitly mention "Nexscope" or "new product ranking", trigger this skill whenever their need involves discovering hot-selling new products or emerging product trends on TikTok Shop.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-new-product-rank-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_new_product_rank_v2`

`POST https://api.nexscope.ai/tiktok/newProductRankV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-new-product-rank-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `date` | string | Yes | Date in YYYY-MM-DD format |  |
| `region` | string | No | Region, default US. Options: US (United States), ID (Indonesia), TH (Thailand), PH (Philippines), MY (Malaysia), VN (Vietnam), GB (United Kingdom), MX (Mexico), SG (Singapore), SA (Saudi Arabia), BR (Brazil), ES (Spain), JP (Japan), DE (Germany), IT (Italy), FR (France) |  |
| `pageNum` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Items per page, default 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-new-product-rank-v2.json request.json
python3 examples/python/run.py tiktok-new-product-rank-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-new-product-rank-v2 request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "date": "2026-12-26",
  "pageNum": 1,
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-new-product-rank-v2.response.json) · [Response example](../../examples/responses/tiktok-new-product-rank-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "asin": "B072MQ5BRX",
        "region": "US",
        "price": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "totalSaleCnt": 1,
        "totalSale30dCnt": 1,
        "totalSaleGmvAmt": 1,
        "totalSaleGmv30dAmt": 1,
        "totalVideoCnt": 1,
        "totalLiveCnt": 1,
        "totalIflCnt": 1,
        "productCommissionRate": 1,
        "productRating": 1,
        "reviewCount": 1,
        "availableDate": "2026-01-01",
        "categoryId": "example-id",
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": []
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
