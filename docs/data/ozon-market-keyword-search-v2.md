# Ozon Market Keyword Search API

Nexscope Ozon market hot keyword search: filters Ozon (and Wildberries) market keywords by multi-dimensional metrics including search volume, growth, product count, seller count, competitor count, price, sales, conversion concentration, etc. Each keyword carries monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products, and market profile. Use for Ozon keyword selection, blue-ocean keyword mining, and market opportunity analysis. Trigger when the user mentions Ozon hot keywords, Ozon keyword market analysis, Ozon keyword selection, Ozon blue-ocean keywords, Ozon search volume, Wildberries keywords, Nexscope Ozon, Ozon market keyword search, Ozon keyword research, blue ocean keywords Ozon. Also trigger when the intent is to filter Ozon market keywords by metrics and view market profiles, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-market-keyword-search-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_ozon_market_keyword_search_v2`

`POST https://api.nexscope.ai/ozon/marketKeywordSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-market-keyword-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `page` | object | Yes | Pagination & sorting: {page, pageSize, orders[]} |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20 |  |
| `page.orders` | array | No | Sort rules, elements {field, direction}; direction takes DESC (descending) / ASC (ascending) |  |
| `keywords` | array | No | Keyword array (max 1000), used with matchType |  |
| `matchType` | integer | No | Keyword match mode: 0 exact, 1 fuzzy |  |
| `searchDate` | string | No | Query date yyyy-MM-dd (e.g., 2026-04-01); defaults to last 30 days if omitted; passing 2026-04-01 queries March 2026 data |  |
| `categories` | array | No | Category ID array (max 1000) |  |
| `searchVolume` | object | No | Search volume range {min,max} |  |
| `searchChange30` | object | No | 30-day search change range {min,max} |  |
| `monthlySales` | object | No | Monthly sales range {min,max} |  |
| `monthlyRevenue` | object | No | Monthly revenue range {min,max} |  |
| `price` | object | No | Price range {min,max} |  |
| `productViews` | object | No | Product views range {min,max} |  |
| `products` | object | No | Product count range {min,max} |  |
| `volume` | object | No | Volume range {min,max} |  |
| `marketSpace` | object | No | Market space range {min,max} |  |
| `conversionSharing` | object | No | Conversion concentration range {min,max} |  |
| `reviews` | object | No | Review count range {min,max} |  |
| `ratings` | object | No | Rating range {min,max} |  |
| `sellers` | object | No | Seller count range {min,max} |  |
| `weight` | object | No | Weight range {min,max} |  |
| `uId` | string | No | User ID |  |
| `memberId` | string | No | Member ID (a unique member identifier; data is attributed to memberId) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-market-keyword-search-v2.json request.json
python3 examples/python/run.py ozon-market-keyword-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-market-keyword-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "page": {
    "orders": [
      {
        "field": "searchVolume",
        "direction": "DESC"
      }
    ],
    "page": 1,
    "pageSize": 10
  }
}
```

## Response

[Complete response definition](../../schemas/ozon-market-keyword-search-v2.response.json) · [Response example](../../examples/responses/ozon-market-keyword-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "query": "phone case",
        "queryCn": "phone case",
        "platform": 1,
        "searchVolume": 1,
        "count30GrowthRate": 1,
        "productCount": 1,
        "competingProducts": 1,
        "sellers": 1,
        "avgPrice": 1,
        "itemsViews": 1,
        "viewSharing": 1,
        "conversionSharing": 1,
        "marketSpace": 1,
        "returnCancellationRate": 1,
        "uniqQueriesWCa": 1,
        "ca": 1,
        "categories": [],
        "categoryInfos": [
          {
            "id": "example-id",
            "crossBorderSellable": false
          }
        ],
        "products": [
          {
            "ozonId": 1,
            "sku": 1,
            "imageUrl": "https://example.com/image.jpg",
            "advert": 1
          }
        ],
        "id": "example-id"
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
