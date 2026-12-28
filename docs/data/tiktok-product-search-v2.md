# TikTok Product Market Search API

TikTok Product Market Search with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-search-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_search_v2`

`POST https://api.nexscope.ai/tiktok/productSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 10, "type": "integer"} |
| `keyword` | string | No | Product search keyword. | {"type": "string", "description": "Product search keyword.", "example": "beauty"} |
| `category` | string | No | Product category ID. | {"type": "string", "description": "Product category ID."} |
| `sellerType` | string | No | Seller type: 1 overseas non-brand, 2 local, 3 brand, 4 non-brand. | {"example": "2", "description": "Seller type: 1 overseas non-brand, 2 local, 3 brand, 4 non-brand.", "enum": ["1", "2", "3", "4"], "type": "string"} |
| `freeShipping` | boolean | No | Filter by free shipping availability. | {"type": "boolean", "description": "Filter by free shipping availability.", "example": true} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "gmv_7d:desc", "example": "gmv_7d:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^(daily_sold\|gmv_30d\|gmv_7d\|price\|rating\|sold_30d\|sold_7d):(asc\|desc)$"} |
| `minPrice` | number | No | Minimum price in USD. | {"type": "number", "description": "Minimum price in USD."} |
| `maxPrice` | number | No | Maximum price in USD. | {"type": "number", "description": "Maximum price in USD."} |
| `minRating` | number | No | Minimum product rating. | {"description": "Minimum product rating.", "minimum": 0, "maximum": 5, "type": "number"} |
| `maxRating` | number | No | Maximum product rating. | {"description": "Maximum product rating.", "minimum": 0, "maximum": 5, "type": "number"} |
| `minSold7d` | number | No | Minimum 7-day sales. | {"type": "number", "description": "Minimum 7-day sales."} |
| `maxSold7d` | number | No | Maximum 7-day sales. | {"type": "number", "description": "Maximum 7-day sales."} |
| `minSold30d` | number | No | Minimum 30-day sales. | {"type": "number", "description": "Minimum 30-day sales."} |
| `maxSold30d` | number | No | Maximum 30-day sales. | {"type": "number", "description": "Maximum 30-day sales."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-search-v2.json request.json
python3 examples/python/run.py tiktok-product-search-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-product-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "keyword": "beauty",
  "minRating": 4,
  "freeShipping": true,
  "pageSize": 5
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-search-v2.response.json) · [Response example](../../examples/responses/tiktok-product-search-v2.json)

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
