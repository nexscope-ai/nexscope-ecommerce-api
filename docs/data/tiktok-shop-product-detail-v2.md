# TikTok Shop Product Detail API

TikTok Shop Product Detail public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-shop-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_shop_product_detail_v2`

`POST https://api.nexscope.ai/tiktok/shopProductDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-shop-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productInput` | string | Yes | 19-digit TikTok Shop product ID or supported HTTPS TikTok product URL |  |
| `region` | string | No | TikTok Shop region: US, GB, ID, MY, TH, VN, PH, SG, DE, FR, IT, or ES |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-shop-product-detail-v2.json request.json
python3 examples/python/run.py tiktok-shop-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-shop-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "productInput": "1729937400435937604",
  "region": "US"
}
```

## Response

[Complete response definition](../../schemas/tiktok-shop-product-detail-v2.response.json) · [Response example](../../examples/responses/tiktok-shop-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "product": {
      "productId": "1729937400435937604",
      "title": "Example TikTok Shop product",
      "seller": {
        "name": "CARER SPARK"
      }
    }
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
