# Tiktok Product Search API

Search and analyze TikTok product data including sales, influencer sales data, pricing, and commission rates across 16 TikTok Shop sites. Trigger when users mention TikTok product search, TikTok Shop product analysis, TikTok sales data, influencer sales, TikTok product selection, TikTok commission rate, TikTok product ranking, Nexscope data query, TikTok product search, TikTok sales, influencer sales, TikTok commission, TikTok product selection, short-video e-commerce, TikTok data. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching products on TikTok Shop or analyzing TikTok product performance metrics.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-search-v2-insights?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_search_v2_insights`

`POST https://api.nexscope.ai/tiktok/productSearchV2Insights`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-search-v2-insights.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | No | Product keyword (please translate to the local language). Max length 1000 |  |
| `region` | string | No | Region, default US. Options: US (United States), ID (Indonesia), TH (Thailand), PH (Philippines), MY (Malaysia), VN (Vietnam), GB (United Kingdom), MX (Mexico), SG (Singapore), SA (Saudi Arabia), BR (Brazil), ES (Spain), JP (Japan), DE (Germany), IT (Italy), FR (France) |  |
| `categoryKeywordCN` | string | No | Product category (please enter in Chinese). Max length 1000 |  |
| `minTotalSaleCnt` | integer | No | Total sales (minimum) |  |
| `maxTotalSaleCnt` | integer | No | Total sales (maximum) |  |
| `minTotalSale30dCnt` | integer | No | 30-day sales (minimum) |  |
| `maxTotalSale30dCnt` | integer | No | 30-day sales (maximum) |  |
| `minTotalSaleGmvAmt` | string | No | Product total GMV (minimum). Max length 1000 |  |
| `maxTotalSaleGmvAmt` | string | No | Product total GMV (maximum). Max length 1000 |  |
| `minTotalSaleGmv30dAmt` | string | No | Product total GMV (30-day) (minimum). Max length 1000 |  |
| `maxTotalSaleGmv30dAmt` | string | No | Product total GMV (30-day) (maximum). Max length 1000 |  |
| `minSpuAvgPrice` | number | No | SPU average price (minimum) |  |
| `maxSpuAvgPrice` | number | No | SPU average price (maximum) |  |
| `minProductRating` | number | No | Product rating (minimum) |  |
| `maxProductRating` | number | No | Product rating (maximum) |  |
| `minReviewCount` | integer | No | Review count (minimum) |  |
| `maxReviewCount` | integer | No | Review count (maximum) |  |
| `minProductCommissionRate` | number | No | Product commission rate (minimum). Input as percentage will be automatically converted to decimal, e.g., 5%->0.05 |  |
| `maxProductCommissionRate` | number | No | Product commission rate (maximum). Input as percentage will be automatically converted to decimal, e.g., 5%->0.05 |  |
| `minTotalIflCnt` | integer | No | Promoting creator count (minimum) |  |
| `maxTotalIflCnt` | integer | No | Promoting creator count (maximum) |  |
| `minTotalVideoCnt` | integer | No | Promotional video count (minimum) |  |
| `maxTotalVideoCnt` | integer | No | Promotional video count (maximum) |  |
| `minTotalViewsCnt` | integer | No | Promotional view count (minimum) |  |
| `maxTotalViewsCnt` | integer | No | Promotional view count (maximum) |  |
| `minFirstCrawlDt` | integer | No | Product listing time (minimum), format YYYYMMDD (e.g., 20200101 represents 2020-01-01) |  |
| `maxFirstCrawlDt` | integer | No | Product listing time (maximum), format YYYYMMDD |  |
| `saleDays` | integer | No | Days the product has been on sale, unit is days |  |
| `productSortField` | integer | No | Sort field: 1=total sales, 2=total GMV, 3=SPU average price, 4=7-day sales, 5=30-day sales, 6=7-day GMV, 7=30-day GMV. Default 1 |  |
| `sortType` | integer | No | Sort direction: 0=ascending, 1=descending. Default 1 |  |
| `pageNum` | integer | No | Page number. Default 1 |  |
| `pageSize` | integer | No | Items per page. Default 50 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-search-v2-insights.json request.json
python3 examples/python/run.py tiktok-product-search-v2-insights request.json --dry-run
node examples/javascript/run.mjs tiktok-product-search-v2-insights request.json --dry-run
```

### Published request example

```json
{
  "region": "US",
  "pageNumber": 1,
  "keyword": "phone case",
  "pageSize": 10
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-search-v2-insights.response.json) · [Response example](../../examples/responses/tiktok-product-search-v2-insights.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "imageUrl": "https://example.com/image.jpg",
        "coverUrl": "https://example.com/image.jpg",
        "productImageUrls": [],
        "categoryIds": [],
        "region": "US",
        "price": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "spuAvgPrice": 1,
        "productRating": 1,
        "reviewCount": 1,
        "ratings": 1,
        "productCommissionRate": 1,
        "totalSaleCnt": 1,
        "totalSale1dCnt": 1,
        "totalSale7dCnt": 1,
        "totalSale15dCnt": 1,
        "totalSale30dCnt": 1,
        "totalSale60dCnt": 1,
        "totalSale90dCnt": 1,
        "monthlySalesUnits": 1,
        "totalSaleGmvAmt": 1,
        "totalSaleGmv1dAmt": 1,
        "totalSaleGmv7dAmt": 1,
        "totalSaleGmv15dAmt": 1,
        "totalSaleGmv30dAmt": 1,
        "totalSaleGmv60dAmt": 1,
        "totalSaleGmv90dAmt": 1,
        "firstCrawlDt": 1,
        "availableDate": "2026-01-01",
        "salePropsInfo": [],
        "asin": "B072MQ5BRX"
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
