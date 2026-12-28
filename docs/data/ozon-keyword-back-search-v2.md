# Ozon Keyword Back Search API

Nexscope Ozon keyword reverse lookup: reverse-looks up Ozon (and Wildberries) search keywords by a list of product SKUs (up to 20), returning which search terms those products appear under (organic/ad search terms), with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, natural rank, ad rank, exposure, conversion, cart-add conversion, etc. Each keyword carries monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products, and organic/ad channel, rank, exposure, and conversion (dimension) market profiles. Use for Ozon keyword reverse lookup, listing keyword optimization, competitor traffic word mining, and ad keyword analysis. Trigger when the user mentions Ozon keyword reverse lookup, Ozon reverse keyword search, Ozon SKU keyword reverse, Ozon product traffic keywords, Ozon competitor ranking keywords, Ozon organic/ad keyword reverse lookup, Nexscope Ozon, Ozon keyword back search, Ozon reverse keyword lookup, Ozon SKU keyword reverse. Also trigger when the intent is to reverse-lookup Ozon search keywords by product SKU and view market profiles, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-keyword-back-search-v2?view=api&co-from=github-ecommerce-api)

Category: Keyword & Search Demand · Data API

## Endpoint

MCP tool: `nexscope_ozon_keyword_back_search_v2`

`POST https://api.nexscope.ai/ozon/keywordBackSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-keyword-back-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `skuIds` | array | Yes | Array of integer SKUs to back-search, max 20 |  |
| `hasVariant` | integer | Yes | Whether to exclude variants: 0 do not exclude variants, 1 exclude variants |  |
| `page` | object | Yes | Pagination & sorting: {page, pageSize, orders[]} |  |
| `page.page` | integer | No | Page number, starting from 1, default 1 |  |
| `page.pageSize` | integer | No | Items per page, default 20 |  |
| `page.orders` | array | No | Sort rules, elements {field, direction}; direction takes DESC (descending) / ASC (ascending) |  |
| `matchType` | integer | No | Keyword match mode: 0 exact, 1 fuzzy |  |
| `type` | array | No | Array of strings: "0" organic search terms, "1" ad search terms; no filtering if omitted |  |
| `historyDate` | string | No | Historical month yyyy-MM (e.g., 2026-02); omitted for current period |  |
| `includeKeywords` | array | No | Include keyword array (max 1000), only returns search terms containing the specified words |  |
| `excludeKeywords` | array | No | Exclude keyword array (max 1000), removes irrelevant terms |  |
| `searchVolume` | object | No | Monthly search volume range {min,max}; either bound may be omitted |  |
| `searchChange30` | object | No | 30-day search change range {min,max}; either bound may be omitted |  |
| `wordCount` | object | No | Keyword word count range {min,max}; either bound may be omitted |  |
| `productViews` | object | No | Product views range {min,max}; either bound may be omitted |  |
| `products` | object | No | Product count range {min,max}; either bound may be omitted |  |
| `sellers` | object | No | Seller count range {min,max}; either bound may be omitted |  |
| `marketSpace` | object | No | Market space range {min,max}; either bound may be omitted |  |
| `conversionSharing` | object | No | Conversion concentration range {min,max}; either bound may be omitted |  |
| `uniqQueriesWCa` | object | No | Add-to-cart count range {min,max}; either bound may be omitted |  |
| `ca` | object | No | Add-to-cart conversion rate range {min,max}; either bound may be omitted |  |
| `conversion` | object | No | Conversion rate range {min,max}; either bound may be omitted |  |
| `titleDensity` | object | No | Title density range {min,max}; either bound may be omitted |  |
| `adRivalCount` | object | No | Ad competitor count range {min,max}; either bound may be omitted |  |
| `adRank` | object | No | Ad ranking range {min,max}; either bound may be omitted |  |
| `naturalRank` | object | No | Organic ranking range {min,max}; either bound may be omitted |  |
| `exposure` | object | No | Exposure range {min,max}; either bound may be omitted |  |
| `uId` | string | No | User ID |  |
| `memberId` | string | No | Member ID (a unique member identifier; data is attributed to memberId) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-keyword-back-search-v2.json request.json
python3 examples/python/run.py ozon-keyword-back-search-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-keyword-back-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "type": [
    "0"
  ],
  "historyDate": "2026-02",
  "skuIds": [
    175924376
  ],
  "page": {
    "page": 1,
    "pageSize": 20
  },
  "hasVariant": 1,
  "matchType": 1
}
```

## Response

[Complete response definition](../../schemas/ozon-keyword-back-search-v2.response.json) · [Response example](../../examples/responses/ozon-keyword-back-search-v2.json)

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
        "titleDensity": 1,
        "wordCount": 1,
        "categories": [],
        "dimension": {
          "type": 1,
          "naturalRank": 1,
          "exposure": 1,
          "conversion": 1,
          "x": []
        },
        "products": [
          {
            "ozonId": 1,
            "sku": 1,
            "imageUrl": "https://example.com/image.jpg",
            "advert": 1
          }
        ],
        "id": "example-id",
        "categoryInfos": [
          {
            "id": "example-id",
            "crossBorderSellable": false
          }
        ]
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
