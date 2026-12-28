# TikTok Creator Commercial API

TikTok Creator Commercial with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-rankings-commercial?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_rankings_commercial`

`POST https://api.nexscope.ai/tiktok/creatorRankingsCommercial`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-rankings-commercial.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 20, "type": "integer"} |
| `date` | string | Yes | Ranking date in YYYYMMDD format. | {"example": "20260824", "description": "Ranking date in YYYYMMDD format.", "pattern": "^[0-9]{8}$", "type": "string"} |
| `granularity` | string | Yes | Ranking period. | {"example": "daily", "description": "Ranking period.", "enum": ["daily", "weekly", "monthly", "0", "1", "2"], "type": "string"} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "total_gmv:desc", "example": "total_gmv:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^[A-Za-z0-9_]+:(asc\|desc)$"} |
| `creatorCategory` | string | No | Creator category. | {"type": "string", "description": "Creator category."} |
| `productCategory` | string | No | Product category. | {"type": "string", "description": "Product category."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-rankings-commercial.json request.json
python3 examples/python/run.py tiktok-creator-rankings-commercial request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-rankings-commercial request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "pageSize": 10,
  "date": "20260828",
  "granularity": "daily"
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-rankings-commercial.response.json) · [Response example](../../examples/responses/tiktok-creator-rankings-commercial.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "bio_email": null,
          "category_label": null,
          "country_code": null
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
