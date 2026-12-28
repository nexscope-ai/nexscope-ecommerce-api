# Amazon Category Lookup API

Browse Amazon category nodes or search category metadata by name.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-category-lookup-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_category_lookup_v2`

`POST https://api.nexscope.ai/amazon/categoryLookupV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-category-lookup-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `operation` | string | No | lookup (default) or like. |  |
| `marketId` | string | No | Amazon marketplace or site identifier. |  |
| `nodeId` | string | No | Parent category node identifier. |  |
| `table` | string | No | Optional upstream category table selector. |  |
| `nodeLabel` | string | No | Category label required by operation=like. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-category-lookup-v2.json request.json
python3 examples/python/run.py amazon-category-lookup-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-category-lookup-v2 request.json --dry-run
```

### Published request example

```json
{
  "operation": "lookup",
  "nodeId": "0",
  "marketId": "1"
}
```

## Response

[Complete response definition](../../schemas/amazon-category-lookup-v2.response.json) · [Response example](../../examples/responses/amazon-category-lookup-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "nodeId": "172282",
        "nodeLabel": "Electronics",
        "parentNodeId": "0"
      }
    ],
    "costToken": 150
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
