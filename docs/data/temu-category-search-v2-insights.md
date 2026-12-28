# Temu Category Search API

Search synced Temu category data in the local database by keyword to find category Chinese names, English names, and category IDs for use in product/store filtering. Triggered when users mention Temu categories, Temu category ID, Temu category tree, Temu backend categories, temu categories, syncTemuCategory (Temu category sync) followed by category queries, or Temu category search. Even if the user does not mention the tool name, this skill should be triggered whenever searching for category IDs by keyword in the locally synced Temu category database.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-category-search-v2-insights?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_category_search_v2_insights`

`POST https://api.nexscope.ai/temu/categorySearchV2Insights`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-category-search-v2-insights.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword, at most 200 characters; matches category Chinese name, English name, or category ID substring. | {"maxLength": 200} |
| `page` | integer | No | Page number, at least 1; defaults to 1. | {"minimum": 1} |
| `pageSize` | integer | No | Results per page, from 1 to 200; defaults to 50. | {"minimum": 1, "maximum": 200} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-category-search-v2-insights.json request.json
python3 examples/python/run.py temu-category-search-v2-insights request.json --dry-run
node examples/javascript/run.mjs temu-category-search-v2-insights request.json --dry-run
```

### Published request example

```json
{
  "keyword": "home",
  "page": 1,
  "pageSize": 50
}
```

## Response

[Complete response definition](../../schemas/temu-category-search-v2-insights.response.json) · [Response example](../../examples/responses/temu-category-search-v2-insights.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "categories": [
      {
        "id": "example-id",
        "categoryId": "example-id",
        "parentId": "example-id",
        "level": 1,
        "isDeleted": 1,
        "hasChildren": false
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
