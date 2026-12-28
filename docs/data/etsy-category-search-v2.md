# Etsy Category Search API

Search Etsy category data by name, ID, or parent IDs to find category identifiers for product/store filtering. Trigger when user mentions Etsy category, Etsy category ID, Etsy category tree, Etsy category lookup, syncEtsyCategory, or category search — even if the tool name is not mentioned, as long as the need is to find a category ID by keyword in a locally synced Etsy category library.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/etsy-category-search-v2?view=api&co-from=github-ecommerce-api)

Category: Etsy Marketplace · Data API

## Endpoint

MCP tool: `nexscope_etsy_category_search_v2`

`POST https://api.nexscope.ai/etsy/categorySearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/etsy-category-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Keyword, at most 200 characters; matches category name, category ID, or parentIds by substring |  |
| `page` | integer | No | Page number, starting from 1; defaults to 1 |  |
| `pageSize` | integer | No | Items per page, from 1 to 200; defaults to 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/etsy-category-search-v2.json request.json
python3 examples/python/run.py etsy-category-search-v2 request.json --dry-run
node examples/javascript/run.mjs etsy-category-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case",
  "page": 1,
  "pageSize": 1
}
```

## Response

[Complete response definition](../../schemas/etsy-category-search-v2.response.json) · [Response example](../../examples/responses/etsy-category-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "costToken": 1,
    "categories": [
      {
        "categoryLevel": 1,
        "id": "example-id",
        "parentId": "example-id"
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
