# TikTok Shop Search API

TikTok Shop Search with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-shop-search?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_shop_search`

`POST https://api.nexscope.ai/tiktok/shopSearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-shop-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 10, "type": "integer"} |
| `keyword` | string | No | Shop search keyword. | {"type": "string", "description": "Shop search keyword.", "example": "beauty"} |
| `category` | string | No | Product category ID. | {"type": "string", "description": "Product category ID."} |
| `sellerType` | string | No | Provider-supported seller type. | {"type": "string", "description": "Provider-supported seller type."} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "gmv_7d:desc", "example": "gmv_7d:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^[A-Za-z0-9_]+:(asc\|desc)$"} |
| `minRating` | number | No | Minimum shop rating. | {"type": "number", "description": "Minimum shop rating."} |
| `maxRating` | number | No | Maximum shop rating. | {"type": "number", "description": "Maximum shop rating."} |
| `minSold7d` | number | No | Minimum 7-day sales. | {"type": "number", "description": "Minimum 7-day sales."} |
| `maxSold7d` | number | No | Maximum 7-day sales. | {"type": "number", "description": "Maximum 7-day sales."} |
| `minGmv7d` | number | No | Minimum 7-day GMV. | {"type": "number", "description": "Minimum 7-day GMV."} |
| `maxGmv7d` | number | No | Maximum 7-day GMV. | {"type": "number", "description": "Maximum 7-day GMV."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-shop-search.json request.json
python3 examples/python/run.py tiktok-shop-search request.json --dry-run
node examples/javascript/run.mjs tiktok-shop-search request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "keyword": "beauty",
  "minRating": 4,
  "pageSize": 3
}
```

## Response

[Complete response definition](../../schemas/tiktok-shop-search.response.json) · [Response example](../../examples/responses/tiktok-shop-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "shop_name": null,
          "region": null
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
