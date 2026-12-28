# TikTok Product Top Selling API

TikTok Product Top Selling with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-rankings-top-selling?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_rankings_top_selling`

`POST https://api.nexscope.ai/tiktok/productRankingsTopSelling`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-rankings-top-selling.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 20, "type": "integer"} |
| `date` | string | Yes | Ranking date in YYYYMMDD format. | {"example": "20260824", "description": "Ranking date in YYYYMMDD format.", "pattern": "^[0-9]{8}$", "type": "string"} |
| `granularity` | string | Yes | Ranking period. | {"example": "daily", "description": "Ranking period.", "enum": ["daily", "weekly", "monthly", "0", "1", "2"], "type": "string"} |
| `category` | string | No | Product category ID. | {"type": "string", "description": "Product category ID."} |
| `sellerType` | string | No | Seller type. | {"enum": ["1", "2", "3", "4"], "type": "string", "description": "Seller type."} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "interval_sold_count:desc", "example": "interval_sold_count:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^(gmv_growth_rate\|interval_gmv\|interval_sold_count\|sold_count_growth_rate\|total_gmv\|total_sold_count):(asc\|desc)$"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-rankings-top-selling.json request.json
python3 examples/python/run.py tiktok-product-rankings-top-selling request.json --dry-run
node examples/javascript/run.mjs tiktok-product-rankings-top-selling request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "pageSize": 10,
  "date": "20260824",
  "granularity": "daily"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-rankings-top-selling.response.json) · [Response example](../../examples/responses/tiktok-product-rankings-top-selling.json)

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
