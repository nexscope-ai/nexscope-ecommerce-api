# Ozon Product Search API

Nexscope Ozon Russia product search and reverse lookup. Searches Ozon products in the Nexscope database by Russian keyword or SKU, returning product ID, title, brand, and seller information. The entry point for Ozon product discovery and competitor analysis chains. Trigger when the user mentions Ozon product selection, Ozon product search, Russian e-commerce product selection, Ozon keyword search, Ozon SKU query, Nexscope Ozon, Ozon product search, Nexscope Ozon, Russian marketplace, Ozon SKU lookup, Ozon keyword search. Also trigger when the intent is to discover or reverse-lookup products on Ozon Russia by keyword or SKU, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-product-search-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_product_search_v2`

`POST https://api.nexscope.ai/ozon/productSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-product-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | No | Russian search keyword, e.g., кроссовки (running shoes); provide keyword or productIds |  |
| `productIds` | array | No | List of Ozon product SKUs (integer or string) |  |
| `startDate` | string | No | Statistics start date, format YYYY-MM-DD; defaults to one year ago if empty; latest is yesterday |  |
| `endDate` | string | No | Statistics end date, format YYYY-MM-DD; defaults to yesterday if empty; latest is yesterday |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-product-search-v2.json request.json
python3 examples/python/run.py ozon-product-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-product-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "кроссовки",
  "startDate": "2026-01-01",
  "endDate": "2026-01-31"
}
```

## Response

[Complete response definition](../../schemas/ozon-product-search-v2.response.json) · [Response example](../../examples/responses/ozon-product-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": 1,
        "productPageUrl": "https://example.com/image.jpg",
        "imageUrl": "https://example.com/image.jpg",
        "brandId": 1,
        "sellerId": 1
      }
    ],
    "columns": [],
    "costTime": 1,
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
