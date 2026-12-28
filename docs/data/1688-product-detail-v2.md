# 1688 Product Detail API

1688 Product Detail public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/1688-product-detail-v2?view=api&co-from=github-ecommerce-api)

Category: 1688 Sourcing · Data API

## Endpoint

MCP tool: `nexscope_1688_product_detail_v2`

`POST https://api.nexscope.ai/1688/productDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/1688-product-detail-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `offerId` | string | Yes | Positive integer 1688 product ID. Use a string to preserve large identifiers. |  |
| `country` | string | No | Optional upstream compatibility field; defaults to en. |  |
| `currency` | string | No | Optional three-letter currency code. The service normalizes it to uppercase. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/1688-product-detail-v2.json request.json
python3 examples/python/run.py 1688-product-detail-v2 request.json --dry-run
node examples/javascript/run.mjs 1688-product-detail-v2 request.json --dry-run
```

### Published request example

```json
{
  "offerId": "1040473674152"
}
```

## Response

[Complete response definition](../../schemas/1688-product-detail-v2.response.json) · [Response example](../../examples/responses/1688-product-detail-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "product": {
      "offerId": "1040473674152",
      "shippingInfo": {},
      "saleInfo": {},
      "companyName": "Example supplier",
      "skuList": [],
      "subject": "Example 1688 product"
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
