# TikTok Live Search API

TikTok Live Search

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-live-search?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_live_search`

`POST https://api.nexscope.ai/tiktok/liveSearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-live-search.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase request market. Returned country_code may differ; preserve both. | {"enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"]} |
| `page` | integer | No | Page number, starting at 1. No automatic pagination. | {"minimum": 1, "default": 1} |
| `pageSize` | integer | No | Items per page, from 1 to 10. Omission preserves the upstream default. | {"minimum": 1, "maximum": 10} |
| `keyword` | string | No | Livestream keyword. |  |
| `category` | string | No | Provider-approved livestream category; no enum is published. |  |
| `productCategory` | string | No | Provider-approved product category. |  |
| `isLiving` | boolean | No | Filter currently live rooms. |  |
| `isCommercial` | boolean | No | Filter rooms promoting products. |  |
| `minSold` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxSold` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `minGmv` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxGmv` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `minAudience` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `maxAudience` | number | No | Provider filter value; retain the provider metric definition without unit conversion. |  |
| `sort` | string | No | Provider-approved field followed by :asc or :desc. No complete field enum is published. | {"pattern": "^[^:]+:(asc\|desc)$", "default": "gmv:desc"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-live-search.json request.json
python3 examples/python/run.py tiktok-live-search request.json --dry-run
node examples/javascript/run.mjs tiktok-live-search request.json --dry-run
```

### Published request example

```json
{
  "pageSize": 3,
  "page": 1,
  "country": "us"
}
```

## Response

[Complete response definition](../../schemas/tiktok-live-search.response.json) · [Response example](../../examples/responses/tiktok-live-search.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [],
      "total_count": 0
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
