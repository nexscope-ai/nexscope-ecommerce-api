# TikTok Creator Agencies API

TikTok Creator Agencies with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-rankings-agencies?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_rankings_agencies`

`POST https://api.nexscope.ai/tiktok/creatorRankingsAgencies`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-rankings-agencies.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `page` | integer | No | Page number, starting at 1. | {"example": 1, "description": "Page number, starting at 1.", "minimum": 1, "type": "integer"} |
| `pageSize` | integer | No | Maximum records per page. | {"minimum": 1, "example": 5, "description": "Maximum records per page.", "maximum": 20, "type": "integer"} |
| `sort` | string | No | Provider sort field and direction (field:asc or field:desc). | {"default": "gmv_30d:desc", "example": "gmv_30d:desc", "description": "Provider sort field and direction (field:asc or field:desc).", "type": "string", "pattern": "^[A-Za-z0-9_]+:(asc\|desc)$"} |
| `category` | string | No | Agency category. | {"type": "string", "description": "Agency category."} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-rankings-agencies.json request.json
python3 examples/python/run.py tiktok-creator-rankings-agencies request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-rankings-agencies request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-rankings-agencies.response.json) · [Response example](../../examples/responses/tiktok-creator-rankings-agencies.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "avg_commission_rate": null,
          "follower_count": null,
          "has_email_address": null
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
