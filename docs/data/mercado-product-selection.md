# Mercado Product Selection API

Run one of 23 documented Mercado Libre product, category, trend, seller, review, or exchange-rate tools.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/mercado-product-selection?view=api&co-from=github-ecommerce-api)

Category: Product & Market Research · Data API

Validates the selected tool and its required arguments before calling the governed Lingdong gateway.

## Endpoint

`POST https://api.nexscope.ai/api/skill-api/v1/skills/mercado-product-selection/run`

Headers: `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Execution: synchronous; inspect the response envelope and business fields documented in the current official API reference.

## Request parameters

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `toolName` | string | Yes | Exact Mercado tool name. | {"allowedValues": ["catalogHistory", "catalogInfo", "catalogSearch", "categorySearch", "categorySmallSearch", "itemHistory", "itemInfo", "itemSearch", "keywordDateSearch", "keywordMonthSearch", "keywordReverse", "rateInfo", "reviewSearch", "sellerSearch", "trendBrandTopBrand", "trendBrandTopItem", "trendBrandTopSeller", "trendNewItems", "trendPrice", "trendSale", "trendSoldHis", "trendStatistical", "trendStoreInventoryType"]} |
| `arguments` | object | Yes | Arguments for the selected tool. | {} |

The table summarizes the published fields. Consult the full request definition for nested objects, alternatives, and conditional requirements.

## Call this API

Run these commands from the repository root after [setting your API key](../../README.md#1-get-and-configure-your-api-key). Copy the sample to a separate file and replace illustrative URLs, IDs, search terms, and required values before submitting. Sample responses are documentation fixtures, not live results.

```bash
cp payloads/mercado-product-selection.json request.json
# Edit request.json for your inputs.
bash examples/curl/run.sh mercado-product-selection request.json
# Or: node examples/javascript/run.mjs mercado-product-selection request.json
# Or: python3 examples/python/run.py mercado-product-selection request.json
```

### Published request example

```json
{
  "arguments": {
    "searchText": "Auriculares",
    "siteId": "MLM"
  },
  "toolName": "categorySearch"
}
```

## Response

Check that the HTTP request succeeded and that the response envelope has `code: 0`. Read the operation result in `data`.

### Published response example

```json
{
  "data": {
    "type": "rawMcpToolResult",
    "toolName": "categorySearch",
    "charged": false,
    "data": {},
    "contentText": "Category results...",
    "textParsedAsJson": true,
    "total": 1,
    "costToken": 0,
    "costTime": 308
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```

## Full definitions

- [Request definition](../../schemas/mercado-product-selection.request.json) — field-descriptors
- [Response definition](../../schemas/mercado-product-selection.response.json) — json-schema
- [Editable request sample](../../payloads/mercado-product-selection.json)
- [Response fixture](../../examples/responses/mercado-product-selection.json)

Some source definitions use field descriptors rather than JSON Schema; these are preserved and labeled rather than presented as strict validation schemas.

## MCP

Tool name: `nexscope_mercado_product_selection`. See [MCP integration](../calling-apis.md#mcp).

Production contract verified: 2026-12-08. See [source and validation notes](../source-notes.md).
