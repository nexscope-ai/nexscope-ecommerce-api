# Walmart Search API

Search and browse Walmart product listings by keyword, category, price range, and other conditions. Trigger when users mention Walmart product search, Walmart product listing, Walmart price comparison, Walmart competitor analysis, Walmart product research, Walmart market data, find products on Walmart, Walmart search, Walmart products, Walmart product selection, Walmart pricing, Walmart competitors, Walmart market. Even if the user does not explicitly mention "Walmart search", trigger this skill whenever their need involves searching for products on Walmart, checking product availability, comparing Walmart prices, or analyzing Walmart product listings.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/walmart-search-v2?view=api&co-from=github-ecommerce-api)

Category: Walmart Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_walmart_search_v2`

`POST https://api.nexscope.ai/walmart/searchV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/walmart-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | No | Search keyword, max length 1024 characters. *At least one of keyword and categoryId must be provided |  |
| `categoryId` | string | No | Category ID. *At least one of keyword and categoryId must be provided. 0 means all departments. For example: 976759_976787 means "Cookies" |  |
| `sort` | string | No | Sort method. Options: price_low (price low to high), price_high (price high to low), best_seller (best seller), best_match (best match) |  |
| `page` | integer | No | Page number for pagination, default 1, max 100 |  |
| `minPrice` | number | No | Minimum price |  |
| `maxPrice` | number | No | Maximum price |  |
| `spelling` | boolean | No | Enable spelling correction, default true. true includes spelling correction, false excludes it |  |
| `softSort` | boolean | No | Sort by relevance, default true. Set to false to disable relevance sorting |  |
| `storeId` | string | No | Store ID, used to filter products by a specific store |  |
| `device` | string | No | Device type, default desktop. Options: desktop, tablet, mobile |  |
| `facet` | string | No | Filter conditions, format as key:value pairs separated by \ |  |
| `nextDayEnabled` | boolean | No | Only show NextDay delivery results, default false. true to enable, false to disable |  |
| `jsonRestrictor` | string | No | JSON field restrictor |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/walmart-search-v2.json request.json
python3 examples/python/run.py walmart-search-v2 request.json --dry-run
node examples/javascript/run.mjs walmart-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case",
  "page": 1,
  "spelling": true
}
```

## Response

[Complete response definition](../../schemas/walmart-search-v2.response.json) · [Response example](../../examples/responses/walmart-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "usItemId": "example-id",
        "price": 1,
        "wasPrice": 1,
        "minPrice": 1,
        "rating": 1,
        "reviews": 1,
        "sellerId": "example-id",
        "imageUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "sponsored": false,
        "outOfStock": false,
        "freeShipping": false,
        "twoDayShipping": false,
        "freeShippingWithWalmartPlus": false,
        "shippingPrice": 1,
        "multipleOptionsAvailable": false,
        "variantSwatches": []
      }
    ],
    "columns": [],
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
