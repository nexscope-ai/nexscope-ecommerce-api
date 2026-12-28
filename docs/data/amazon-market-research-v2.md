# Amazon Market Research API

Use Nexscope market list capability to filter Amazon niche markets by category dimensions, supporting market size, competition, top concentration, seller structure, new product share, price/rating/margin ranges, and many other criteria for discovering viable markets and evaluating product selection directions. Trigger when the user mentions Amazon market research, niche category research, market opportunity screening, market concentration analysis, new product opportunities, market selection, Nexscope market research, category market research. Even if the user does not explicitly mention "Nexscope", if the need is to screen and evaluate Amazon markets by category dimensions, this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-market-research-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_market_research_v2`

`POST https://api.nexscope.ai/amazon/marketResearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-market-research-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `marketplace` | string | Yes | Site code, see [marketplace](#marketplace-options) |  |
| `nodeIdPath` | string | No | Category node ID path, e.g. 172282:281407 |  |
| `departmentKeyword` | string | No | Category keyword path, e.g. Electronics:Accessories & Supplies |  |
| `sellerLocation` | string | No | Seller location, multiple values comma-separated; see Nexscope table 1.3 for values |  |
| `newProduct` | integer | No | New product definition (months) |  |
| `topNum` | integer | No | Top Listing count |  |
| `month` | string | No | Filter date: nearly or yyyyMM |  |
| `page` | integer | No | Page number, starting from 1 |  |
| `size` | integer | No | Results per page |  |
| `orderField` | string | No | Sort field, see [orderField](#orderfield-options) |  |
| `orderDesc` | boolean | No | true descending, false ascending |  |
| `minAvgRevenue` | number | No | Minimum / maximum average monthly sales revenue |  |
| `maxAvgRevenue` | number | No | Minimum / maximum average monthly sales revenue |  |
| `minAvgUnits` | integer | No | Minimum / maximum average monthly sales volume |  |
| `maxAvgUnits` | integer | No | Minimum / maximum average monthly sales volume |  |
| `minGoodsCount` | integer | No | Minimum / maximum product count |  |
| `maxGoodsCount` | integer | No | Minimum / maximum product count |  |
| `minSellers` | integer | No | Minimum / maximum seller count |  |
| `maxSellers` | integer | No | Minimum / maximum seller count |  |
| `minBrands` | integer | No | Minimum / maximum brand count |  |
| `maxBrands` | integer | No | Minimum / maximum brand count |  |
| `minAvgSellers` | number | No | Minimum / maximum average seller count |  |
| `maxAvgSellers` | number | No | Minimum / maximum average seller count |  |
| `minGoodsCrn` | number | No | Minimum / maximum product concentration (decimal 0-1) |  |
| `maxGoodsCrn` | number | No | Minimum / maximum product concentration (decimal 0-1) |  |
| `minSellerCrn` | number | No | Minimum / maximum seller concentration (decimal 0-1) |  |
| `maxSellerCrn` | number | No | Minimum / maximum seller concentration (decimal 0-1) |  |
| `minBrandCrn` | number | No | Minimum / maximum brand concentration (decimal 0-1) |  |
| `maxBrandCrn` | number | No | Minimum / maximum brand concentration (decimal 0-1) |  |
| `minAmazonSelfProportion` | number | No | Minimum / maximum Amazon self-operated share (decimal 0-1) |  |
| `maxAmazonSelfProportion` | number | No | Minimum / maximum Amazon self-operated share (decimal 0-1) |  |
| `minFbaProportion` | number | No | Minimum / maximum FBA share (decimal 0-1) |  |
| `maxFbaProportion` | number | No | Minimum / maximum FBA share (decimal 0-1) |  |
| `minFbmProportion` | number | No | Minimum / maximum FBM share (decimal 0-1) |  |
| `maxFbmProportion` | number | No | Minimum / maximum FBM share (decimal 0-1) |  |
| `minEbcProportion` | number | No | Minimum / maximum A+ share (decimal 0-1) |  |
| `maxEbcProportion` | number | No | Minimum / maximum A+ share (decimal 0-1) |  |
| `minNewProportion` | number | No | Minimum / maximum new product share (scale may differ from other ratio fields; refer to tool schema / actual network behavior) |  |
| `maxNewProportion` | number | No | Minimum / maximum new product share (scale may differ from other ratio fields; refer to tool schema / actual network behavior) |  |
| `minAvgPrice` | number | No | Minimum / maximum average price |  |
| `maxAvgPrice` | number | No | Minimum / maximum average price |  |
| `minAvgRating` | number | No | Minimum / maximum average rating value |  |
| `maxAvgRating` | number | No | Minimum / maximum average rating value |  |
| `minAvgRatings` | integer | No | Minimum / maximum average review count |  |
| `maxAvgRatings` | integer | No | Minimum / maximum average review count |  |
| `minAvgProfit` | number | No | Minimum / maximum average gross margin (input N means N%, 0-100) |  |
| `maxAvgProfit` | number | No | Minimum / maximum average gross margin (input N means N%, 0-100) |  |
| `minAvgBsr` | integer | No | Minimum / maximum average BSR rank |  |
| `maxAvgBsr` | integer | No | Minimum / maximum average BSR rank |  |
| `minNewCount` | integer | No | Minimum / maximum new product count |  |
| `maxNewCount` | integer | No | Minimum / maximum new product count |  |
| `minNewAvgPrice` | number | No | Minimum / maximum new product average price |  |
| `maxNewAvgPrice` | number | No | Minimum / maximum new product average price |  |
| `minNewAvgRating` | number | No | Minimum / maximum new product average star rating |  |
| `maxNewAvgRating` | number | No | Minimum / maximum new product average star rating |  |
| `minNewAvgRatings` | integer | No | Minimum / maximum new product average review count |  |
| `maxNewAvgRatings` | integer | No | Minimum / maximum new product average review count |  |
| `minNewAvgUnits` | number | No | Minimum / maximum new product average monthly sales |  |
| `maxNewAvgUnits` | number | No | Minimum / maximum new product average monthly sales |  |
| `minNewAvgRevenue` | number | No | Minimum / maximum new product average monthly revenue |  |
| `maxNewAvgRevenue` | number | No | Minimum / maximum new product average monthly revenue |  |
| `minTopAvgUnits` | integer | No | Minimum / maximum top listing average monthly sales |  |
| `maxTopAvgUnits` | integer | No | Minimum / maximum top listing average monthly sales |  |
| `minTopAvgRevenue` | number | No | Minimum / maximum top listing average monthly revenue |  |
| `maxTopAvgRevenue` | number | No | Minimum / maximum top listing average monthly revenue |  |
| `minTopAvgBsr` | integer | No | Minimum / maximum top listing average BSR |  |
| `maxTopAvgBsr` | integer | No | Minimum / maximum top listing average BSR |  |
| `minWeight` | number | No | Minimum / maximum weight |  |
| `maxWeight` | number | No | Minimum / maximum weight |  |
| `minVolume` | number | No | Minimum / maximum volume |  |
| `maxVolume` | number | No | Minimum / maximum volume |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-market-research-v2.json request.json
python3 examples/python/run.py amazon-market-research-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-market-research-v2 request.json --dry-run
```

### Published request example

```json
{
  "size": 50,
  "marketplace": "US",
  "topNum": 10,
  "page": 1,
  "departmentKeyword": "phone case",
  "newProduct": 3
}
```

## Response

[Complete response definition](../../schemas/amazon-market-research-v2.response.json) · [Response example](../../examples/responses/amazon-market-research-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "marketplace": "US",
    "data": [
      {
        "nodeId": "example-id",
        "marketplace": "US",
        "ranking": 1,
        "totalProducts": 1,
        "topProducts": 1,
        "sellers": 1,
        "brands": 1,
        "avgSellers": 1,
        "avgUnits": 1,
        "totalUnits": 1,
        "avgRevenue": 1,
        "totalRevenue": 1,
        "avgPrice": 1,
        "avgRating": 1,
        "avgRatings": 1,
        "avgBsr": 1,
        "avgProfit": 1,
        "fbaProportion": 1,
        "fbmProportion": 1,
        "amazonSelfProportion": 1,
        "ebcProportion": 1,
        "returnRatio": 1,
        "avgReturnRatio": 1,
        "searchToPurchaseRatio": 1,
        "sellerProportion": 1,
        "avgWeight": 1,
        "baseAvgWeight": 1,
        "avgVolume": 1,
        "baseAvgVolume": 1,
        "top10Images": [
          {
            "image": "https://example.com/image.jpg",
            "asin": "B072MQ5BRX"
          }
        ]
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
