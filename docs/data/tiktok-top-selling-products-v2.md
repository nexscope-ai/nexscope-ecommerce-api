# Tiktok Top Selling Products API

Query TikTok global e-commerce market top-selling product rankings via Nexscope data, supporting daily/weekly/monthly dimensions and category-level analysis. Trigger when users mention TikTok bestseller chart, TikTok hot product ranking, TikTok sales ranking, TikTok GMV ranking, TikTok category bestsellers, TikTok weekly product report, TikTok top-selling rankings, TikTok bestseller charts, TikTok GMV ranking, TikTok category hot sellers, TikTok weekly product report, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok platform bestseller rankings or sales rankings by time dimension.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-top-selling-products-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_top_selling_products_v2`

`POST https://api.nexscope.ai/tiktok/topSellingProductsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-top-selling-products-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `region` | string | Yes | Market region code. Options: US (United States), GB (United Kingdom), MX (Mexico), ES (Spain), DE (Germany), IT (Italy), FR (France), ID (Indonesia), VN (Vietnam), MY (Malaysia), TH (Thailand), PH (Philippines), BR (Brazil), JP (Japan), SG (Singapore) |  |
| `dateInfo` | object | Yes | Date specification object, containing type and value fields |  |
| `dateInfo.type` | string | Yes | Time granularity: day, week, month |  |
| `dateInfo.value` | string | Yes | Date value: day format YYYY-MM-DD, week format YYYY-weekNumber (e.g., 2025-18), month format YYYY-MM |  |
| `category` | string | No | Product category name (English), matched to TikTok category ID. Non-English input must be translated to English first |  |
| `orderby` | object | No | Sort rule object, containing field and order fields |  |
| `orderby.field` | string | No | Sort field: units_sold (sales), gmv (GMV), total_units_sold (total sales), total_gmv (total GMV), growth_rate (growth rate) |  |
| `orderby.order` | string | No | Sort direction: desc (descending), asc (ascending), default desc |  |
| `page` | integer | No | Page number, default 1 |  |
| `pageSize` | integer | No | Items per page, max 10, default 10 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-top-selling-products-v2.json request.json
python3 examples/python/run.py tiktok-top-selling-products-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-top-selling-products-v2 request.json --dry-run
```

### Published request example

```json
{
  "dateInfo": {
    "type": "day",
    "value": "2026-08-01"
  },
  "orderby": {
    "field": "units_sold",
    "order": "desc"
  },
  "pageSize": 10,
  "region": "US",
  "page": 1
}
```

## Response

[Complete response definition](../../schemas/tiktok-top-selling-products-v2.response.json) · [Response example](../../examples/responses/tiktok-top-selling-products-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "region": "US",
        "price": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "totalSaleCnt": 1,
        "totalSale1dCnt": 1,
        "totalSale7dCnt": 1,
        "totalSale30dCnt": 1,
        "totalSaleGmvAmt": 1,
        "totalSaleGmv1dAmt": 1,
        "totalSaleGmv7dAmt": 1,
        "totalSaleGmv30dAmt": 1,
        "growthRate": 1,
        "shopTotalUnitsSold": 1,
        "shopSellerId": "example-id",
        "productCommissionRate": 1,
        "imageUrl": "https://example.com/image.jpg"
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
