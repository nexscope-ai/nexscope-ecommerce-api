# Tiktok Seller Detail API

Query TikTok Shop store (seller) details, retrieving a complete store profile by sellerId with total sales, multi-period (1d/7d/30d/90d) sales and GMV, followers, rating, review count, positive feedback rate, delivery rate, response rate, in-store product count, promoting creator count, promotional video count, livestream count, price range, product categories, and estimated listing time. Trigger when users mention TikTok store detail, TikTok seller detail, TikTok store analysis, TikTok store data, TikTok store profile, TikTok Shop store detail, TikTok seller detail, Nexscope store profile. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves querying the full detail/profile of a specific TikTok Shop store (with a known sellerId).

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-seller-detail-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_seller_detail_v2`

`POST https://api.nexscope.ai/tiktok/sellerDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-seller-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `sellerId` | string | Yes | TikTok Shop seller ID. Obtainable from the "Nexscope TikTok Seller Search" skill (the TikTok seller search tool) results, or from the ID in a known store link. Max length 1000 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-seller-detail-v2.json request.json
python3 examples/python/run.py tiktok-seller-detail-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-seller-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "sellerId": "7496162162184128712"
}
```

## Response

[Complete response definition](../../schemas/tiktok-seller-detail-v2.response.json) · [Response example](../../examples/responses/tiktok-seller-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "costToken": 1,
    "columns": [],
    "sellerId": "example-id",
    "coverUrl": "https://example.com/image.jpg",
    "region": "US",
    "categoryId": "example-id",
    "categoryL2Id": "example-id",
    "categoryL3Id": "example-id",
    "totalSaleCnt": 1,
    "totalSale1dCnt": 1,
    "totalSale7dCnt": 1,
    "totalSale30dCnt": 1,
    "totalSale90dCnt": 1,
    "totalSaleGmvAmt": 1,
    "totalSaleGmv1dAmt": 1,
    "totalSaleGmv7dAmt": 1,
    "totalSaleGmv30dAmt": 1,
    "totalSaleGmv90dAmt": 1,
    "followersCount": 1,
    "rating": 1,
    "reviewCount": 1,
    "positiveFeedbackRate": 1,
    "responseRate": 1,
    "deliveryRate": 1,
    "totalProductCnt": 1,
    "totalCrawlProductCnt": 1,
    "spuAvgPrice": 1,
    "minPrice": 1,
    "maxPrice": 1,
    "totalIflCnt": 1,
    "totalVideoCnt": 1,
    "totalLiveCnt": 1,
    "firstCrawlDt": 1,
    "userId": "example-id"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
