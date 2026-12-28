# Amazon Search By Image API

Perform image-based visual product search on Amazon across 8 marketplaces. Use an image URL to find visually similar products, with optional Nexscope enrichment for sales data. Triggered when users mention Amazon image search, Amazon visual search, find similar products on Amazon, reverse image lookup Amazon, Amazon search by photo, or competitor image search. Even if the user does not explicitly mention "image search," this skill should be triggered whenever a user provides an image URL and wants to find visually matching or similar products on Amazon.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-search-by-image-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_search_by_image_v2`

`POST https://api.nexscope.ai/amazon/searchByImageV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-search-by-image-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Valid, publicly accessible image URL (maximum 1,000 characters) |  |
| `amazonDomain` | string | Yes | Amazon marketplace. Supported domains: United States (amazon.com), United Kingdom (amazon.co.uk), Germany (amazon.de), France (amazon.fr), Italy (amazon.it), Spain (amazon.es), Japan (amazon.co.jp), and India (amazon.in). Default: amazon.com |  |
| `responseFormat` | string | No | raw (default) preserves the provider result; matches forces enrichment and returns ranked matches. |  |
| `topN` | integer | No | Maximum matches in matches mode, clamped to 1-100; default 20. |  |
| `sort` | string | No | Sort by price, rating, or rating count. Values: default, price-asc-rank, price-desc-rank, rating-asc-rank, rating-desc-rank, ratings-asc-rank, and ratings-desc-rank |  |
| `deliveryZip` | string | No | Delivery postal code or city within the selected marketplace. If omitted, the marketplace default is used. Maximum 1,000 characters. Defaults: United States=10001, United Kingdom=EC1A 1BB, Germany=10115, France=75001, Italy=00100, Spain=28001, Japan=100-0001, and India=110034 |  |
| `countryOrAreaCode` | string | No | Destination country or region code for cross-border delivery, such as CN, JP, KR, TW, HK, MO, SG, TH, VN, PH, or MY. Do not provide this together with deliveryZip. Amazon India does not support cross-border destination settings. Maximum 1,000 characters |  |
| `aggregateHistory` | boolean | No | Whether to enrich results with Nexscope data such as sales rank, monthly sales, FBA fees, and dimensions |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrl",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 1,
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-search-by-image-v2.json request.json
python3 examples/python/run.py amazon-search-by-image-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-search-by-image-v2 request.json --dry-run
```

### Published request example

```json
{
  "aggregateHistory": false,
  "imageUrl": "https://m.media-amazon.com/images/I/31SkgVLWSuL._SL75_.jpg",
  "amazonDomain": "amazon.com"
}
```

## Response

[Complete response definition](../../schemas/amazon-search-by-image-v2.response.json) · [Response example](../../examples/responses/amazon-search-by-image-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "query": {},
    "matches": [],
    "caveats": [],
    "total": 1,
    "totalCount": 1,
    "perPage": 1,
    "currentPage": 1,
    "columns": [],
    "costToken": 1,
    "products": [
      {
        "asin": "B072MQ5BRX",
        "imageUrl": "https://example.com/image.jpg",
        "asinUrl": "https://www.amazon.com/dp/B072MQ5BRX",
        "price": 1,
        "oldPrice": 1,
        "rating": 1,
        "ratings": 1,
        "salesRank": 1,
        "salesRank30": 1,
        "salesRank90": 1,
        "salesRank180": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "reviewCount": 1,
        "fbaFees": 1,
        "profit": 1,
        "referralFeePercentage": 1,
        "primePrice": 1,
        "buyBoxSellerId": "example-id",
        "sellerNum": 1,
        "variationNum": 1,
        "parentAsin": "B072MQ5BRX",
        "availableDate": "2026-01-01",
        "lastUpdate": "2026-01-01",
        "itemLength": 1,
        "itemWidth": 1,
        "itemHeight": 1,
        "packageLength": 1,
        "packageWidth": 1,
        "packageHeight": 1,
        "packageQuantity": 1,
        "categoryTreeId": "example-id",
        "rootCategory": 1,
        "isAdultProduct": false,
        "isHazmat": false,
        "productImageUrls": []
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
