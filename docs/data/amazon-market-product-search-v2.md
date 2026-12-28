# Amazon Market Product Search API

Multi-dimensional Amazon product search and filtering based on Nexscope data, covering 14 marketplaces, with support for historical monthly snapshot lookback. Trigger when the user mentions Nexscope product search, Amazon product filtering, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot review, product search, monthly sales/revenue, ABA keyword product discovery, price range filtering, new product discovery, multi-condition combined filtering, product search, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot. Even if the user does not explicitly mention "Nexscope", if their need involves Amazon product search, filtering, comparison, or product exploration by category/brand/seller dimensions, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-market-product-search-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_market_product_search_v2`

`POST https://api.nexscope.ai/amazon/marketProductSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-market-product-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Amazon site code: us, gb, de, fr, in, ca, jp, es, it, mx, ae, au, br, sa |  |
| `queryMode` | integer | No | Query mode. 1: single condition query (default); 2: multi-condition combined query (AND relationship) |  |
| `queryType` | integer | No | Query type (1-16), only effective when queryMode=1. See the complete Query Types description in SKILL.md |  |
| `queryValue` | string | No | Query condition value, format varies by queryMode and queryType. See the format description for each queryType in SKILL.md |  |
| `page` | integer | No | Page number, default 1. Max 100 products per page |  |
| `queryMonth` | string | No | Historical month lookback, format yyyy-MM. When not specified, queries real-time data |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-market-product-search-v2.json request.json
python3 examples/python/run.py amazon-market-product-search-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-market-product-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "queryValue": "B072MQ5BRX",
  "queryType": 1,
  "marketplace": "us",
  "queryMode": 1,
  "page": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-market-product-search-v2.response.json) · [Response example](../../examples/responses/amazon-market-product-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "page": 1,
    "pageCount": 1,
    "costTime": 1,
    "costToken": 1,
    "requestConsumed": 1,
    "columns": [],
    "products": [
      {
        "asin": "B072MQ5BRX",
        "asinUrl": "B072MQ5BRX",
        "imageUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "parentAsin": "B072MQ5BRX",
        "variationNum": 1,
        "size": [],
        "price": 1,
        "oldPrice": 1,
        "salesPrice": 1,
        "coupon": 1,
        "fbaFees": 1,
        "fbaDetail": [],
        "platformFee": 1,
        "profitAmount": 1,
        "profitRate": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "listingSalesVolumeOfDaily": 1,
        "listingSalesOfDaily": 1,
        "salesRank": 1,
        "category": [],
        "bsrCategory": [],
        "rating": 1,
        "ratings": 1,
        "availableDate": "2026-01-01",
        "onlineDays": 1,
        "buyBoxSellerId": "example-id",
        "isFBA": false,
        "sellerNum": 1,
        "aPlus": false,
        "hasVideo": false,
        "hasBrandStore": false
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
