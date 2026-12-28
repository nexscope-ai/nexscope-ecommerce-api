# Nexscope Temu Category List API

List Temu category records.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-category-list?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_category_list`

`POST https://api.nexscope.ai/temu/categoryListV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-category-list.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `parentCatId` | integer | No | Known nonnegative category ID; omit for top-level categories |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-category-list.json request.json
python3 examples/python/run.py temu-category-list request.json --dry-run
node examples/javascript/run.mjs temu-category-list request.json --dry-run
```

### Published request example

```json
{}
```

## Response

[Complete response definition](../../schemas/temu-category-list.response.json) · [Response example](../../examples/responses/temu-category-list.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "categories": [],
    "total": 0,
    "columns": []
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
