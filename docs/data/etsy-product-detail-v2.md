# Etsy Product Detail API

Etsy Product Detail public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/etsy-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: Etsy Marketplace · Data API

## Endpoint

MCP tool: `nexscope_etsy_product_detail_v2`

`POST https://api.nexscope.ai/etsy/productDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/etsy-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productUrl` | string | Yes | HTTPS Etsy listing URL containing a numeric listing ID |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/etsy-product-detail-v2.json request.json
python3 examples/python/run.py etsy-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs etsy-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "productUrl": "https://www.etsy.com/listing/1710567856/its-okay-to-make-some-mistakes-shirt"
}
```

## Response

[Complete response definition](../../schemas/etsy-product-detail-v2.response.json) · [Response example](../../examples/responses/etsy-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "product": {
      "images": [],
      "title": "Example Etsy product",
      "price": "24.99",
      "productId": "1710567856",
      "currency": "EUR"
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
