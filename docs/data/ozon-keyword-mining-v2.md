# Ozon Keyword Mining API

Nexscope Ozon keyword mining: mines Ozon (and Wildberries) related keywords around a seed keyword with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, price, relevancy, title density, cart-add conversion, etc. Each mined keyword carries a full market profile (monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products). Use for Ozon keyword expansion, long-tail keyword mining, and seed keyword opportunity analysis. Trigger when the user mentions Ozon keyword mining, Ozon keyword expansion, Ozon long-tail keyword mining, find related keywords around a term, Ozon blue-ocean keyword mining, Nexscope Ozon, Ozon keyword mining, Ozon keyword expansion, Ozon related keywords, mine Ozon keywords. Also trigger when the intent is to mine Ozon related keywords around a seed term and view market profiles, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-keyword-mining-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_ozon_keyword_mining_v2`

`POST https://api.nexscope.ai/ozon/keywordMiningV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-keyword-mining-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Seed keyword, mining expands around this term (maxLength 1000) |  |
| `page` | object | Yes | Pagination & sorting: {page, pageSize, orders[]} |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20 |  |
| `page.orders` | array | No | Sort rules, elements {field, direction}; direction takes DESC (descending) / ASC (ascending) |  |
| `matchType` | integer | No | Keyword match mode: 0 exact, 1 fuzzy |  |
| `includeKeywords` | array | No | Include keyword array (max 1000), used to further narrow down / specify required words on top of the seed term |  |
| `excludeKeywords` | array | No | Exclude keyword array (max 1000), used to remove irrelevant terms |  |
| `wordCount` | string | No | Keyword word count range |  |
| `searchVolume` | string | No | Search volume range |  |
| `searchChange30` | string | No | 30-day search change range |  |
| `productViews` | string | No | Product views range |  |
| `products` | string | No | Product count range |  |
| `sellers` | string | No | Seller count range |  |
| `price` | string | No | Price range |  |
| `marketSpace` | string | No | Market space range |  |
| `conversionSharing` | string | No | Conversion concentration range |  |
| `relevancy` | string | No | Relevance range (degree of relevance to the seed keyword) |  |
| `uniqQueriesWCa` | string | No | Add-to-cart count range |  |
| `ca` | string | No | Add-to-cart conversion rate range |  |
| `titleDensity` | string | No | Title density range |  |
| `adRivalCount` | string | No | Ad competitor count range |  |
| `uId` | string | No | User ID |  |
| `memberId` | string | No | Member ID (a unique member identifier; data is attributed to memberId) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-keyword-mining-v2.json request.json
python3 examples/python/run.py ozon-keyword-mining-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-keyword-mining-v2 request.json --dry-run
```

### Published request example

```json
{
  "excludeKeywords": [],
  "keyword": "phone case",
  "includeKeywords": [],
  "page": {
    "page": 1,
    "pageSize": 10
  },
  "uId": "example-id",
  "matchType": 1
}
```

## Response

[Complete response definition](../../schemas/ozon-keyword-mining-v2.response.json) · [Response example](../../examples/responses/ozon-keyword-mining-v2.json)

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
        "relevancy": 1,
        "titleDensity": 1,
        "wordCount": 1,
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
