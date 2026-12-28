# Shopee Product Detail API

Shopee Product Detail public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/shopee-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: Shopee Marketplace · Data API

## Endpoint

MCP tool: `nexscope_shopee_product_detail_v2`

`POST https://api.nexscope.ai/shopee/productDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/shopee-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productUrl` | string | Yes | HTTPS product URL on shopee.sg, shopee.co.id, shopee.com.my, shopee.ph, shopee.co.th, shopee.tw, shopee.vn, or shopee.com.br; path ends in -i.<shopId>.<itemId>, with no port or port 443 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/shopee-product-detail-v2.json request.json
python3 examples/python/run.py shopee-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs shopee-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "productUrl": "https://shopee.sg/example-i.9641401.29691169956"
}
```

## Response

[Complete response definition](../../schemas/shopee-product-detail-v2.response.json) · [Response example](../../examples/responses/shopee-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "product": {
      "images": [],
      "name": "Example Shopee product",
      "itemId": "29691169956",
      "shopId": "9641401",
      "models": []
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
