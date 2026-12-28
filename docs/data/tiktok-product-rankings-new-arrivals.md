# TikTok Product New Arrivals API

TikTok Product New Arrivals with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-rankings-new-arrivals?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_rankings_new_arrivals`

`POST https://api.nexscope.ai/tiktok/productRankingsNewArrivals`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-rankings-new-arrivals.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 20, "type": "integer"} |
| `category` | string | No | Product category ID. | {"type": "string", "description": "Product category ID."} |
| `sellerType` | string | No | Seller type. | {"enum": ["1", "2", "3", "4"], "type": "string", "description": "Seller type."} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "gmv_3d:desc", "example": "gmv_3d:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^(gmv_3d\|sold_count_3d\|total_gmv\|total_sold_count):(asc\|desc)$"} |
| `listedFrom` | string | No | Earliest listing date in YYYYMMDD format. | {"pattern": "^[0-9]{8}$", "type": "string", "description": "Earliest listing date in YYYYMMDD format."} |
| `listedTo` | string | No | Latest listing date in YYYYMMDD format. | {"pattern": "^[0-9]{8}$", "type": "string", "description": "Latest listing date in YYYYMMDD format."} |
| `productStatus` | string | No | Provider product status. | {"enum": ["1", "2", "3", "4"], "type": "string", "description": "Provider product status."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-rankings-new-arrivals.json request.json
python3 examples/python/run.py tiktok-product-rankings-new-arrivals request.json --dry-run
node examples/javascript/run.mjs tiktok-product-rankings-new-arrivals request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-rankings-new-arrivals.response.json) · [Response example](../../examples/responses/tiktok-product-rankings-new-arrivals.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "product_id": null,
          "product_name": null
        }
      ]
    }
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
