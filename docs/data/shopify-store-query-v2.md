# Shopify Store Query API

Filter Shopify standalone stores by multiple dimensions (store name/domain, country, years since creation, product count, ad count, monthly visits, monthly orders, social media followers, etc.). Triggered when users mention Shopify stores, Shopify store analysis, standalone stores, Shopify sellers, competitor standalone stores, Shopify monthly visits, standalone store ad library, shopify stores, or Shopify store query. Even if the user does not mention the tool name, this skill should be triggered whenever searching for stores, filtering store data, or analyzing store performance on Shopify standalone stores.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/shopify-store-query-v2?view=api&co-from=github-ecommerce-api)

Category: Shopify Commerce · Data API

## Endpoint

MCP tool: `nexscope_shopify_store_query_v2`

`POST https://api.nexscope.ai/shopify/storeQueryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/shopify-store-query-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `searchKey` | string | No | Store name or domain keyword |  |
| `country` | string | No | Country code (e.g., US, CN) |  |
| `year` | integer | No | Store creation year: 1=Last 1 year, 2=1~2 years, 3=2~3 years, 4=3+ years |  |
| `productNumMin` | integer | No | Product count range start |  |
| `productNumMax` | integer | No | Product count range end |  |
| `advertiseCountMin` | integer | No | Ad count range start |  |
| `advertiseCountMax` | integer | No | Ad count range end |  |
| `monthlyVisitMin` | integer | No | Monthly visits range start |  |
| `monthlyVisitMax` | integer | No | Monthly visits range end |  |
| `monthOrderMin` | integer | No | Monthly orders range start |  |
| `monthOrderMax` | integer | No | Monthly orders range end |  |
| `sortBy` | integer | No | Sort field: 0=Product count, 1=Category count, 2=Monthly visits, 3=FB followers, 4=Ins followers, 5=Ad count, 6=Relevance, 7=Monthly orders (default) |  |
| `orderBy` | string | No | Sort direction: desc (default) / asc |  |
| `page` | integer | No | Page number (starting from 1) |  |
| `pageSize` | integer | No | Results per page, default 20, max 100 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/shopify-store-query-v2.json request.json
python3 examples/python/run.py shopify-store-query-v2 request.json --dry-run
node examples/javascript/run.mjs shopify-store-query-v2 request.json --dry-run
```

### Published request example

```json
{
  "page": 1,
  "searchKey": "phone case",
  "pageSize": 20
}
```

## Response

[Complete response definition](../../schemas/shopify-store-query-v2.response.json) · [Response example](../../examples/responses/shopify-store-query-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "storeNum": 1,
    "stores": [
      {
        "storeId": "example-id",
        "shopId": "example-id",
        "facebookUrl": "https://example.com/image.jpg",
        "instagramUrl": "https://example.com/image.jpg"
      }
    ],
    "columns": []
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
