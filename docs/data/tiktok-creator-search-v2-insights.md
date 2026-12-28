# TikTok Creator Rankings API

Search TikTok ecommerce creator rankings.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-search-v2-insights?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_search_v2_insights`

`POST https://api.nexscope.ai/tiktok/creatorSearchV2Insights`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-search-v2-insights.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | No | Optional TikTok Shop market region. |  |
| `dateRange` | string | No | Relative date range. |  |
| `pageNumber` | integer | No | Page number, 1-5. Finite numeric strings and optional null remain accepted by the backend for compatibility. | {"minimum": 1, "maximum": 5} |
| `pageSize` | integer | No | Rows per page, 5-100. Finite numeric strings and optional null remain accepted by the backend for compatibility. | {"minimum": 5, "maximum": 100} |
| `currency` | string | No | Currency code. |  |
| `language` | string | No | Response language. |  |
| `sortField` | object | No | Optional provider sort object. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-search-v2-insights.json request.json
python3 examples/python/run.py tiktok-creator-search-v2-insights request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-search-v2-insights request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "dateRange": "last30Day",
  "pageNumber": 1,
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-search-v2-insights.response.json) · [Response example](../../examples/responses/tiktok-creator-search-v2-insights.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "creator_id": "68616495085350913",
        "creator_nickname": "Example creator",
        "creator_handle": "@creator",
        "creator_followers": "100000",
        "content_views": "1000000",
        "sales_volumn": 100,
        "revenue": 1000,
        "video_revenue": 600,
        "live_revenue": 400,
        "revenue_growth_rate": 12.5,
        "creator_region": "US",
        "creator_status": "active",
        "new_followers": 1000,
        "video_number": 20,
        "live_number": 5,
        "product_number": 10,
        "shop_number": 3
      }
    ]
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
