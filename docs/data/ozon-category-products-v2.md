# Ozon Category Products API

Nexscope Ozon Russia category drill-down product list by Russian category path. Returns all products in a category with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for category bestseller mining, blue-ocean insight discovery, category ranking analysis, brand landscape observation. Trigger when the user mentions Ozon category drill-down, Ozon category products, Ozon blue-ocean mining, Ozon category bestsellers, Ozon category ranking, Ozon subcategory structure, Ozon niche SKUs, Nexscope category, Ozon category drill-down, Russian marketplace niche, Ozon niche mining, Ozon subcategory bestseller. Also trigger when the intent is to view all products and their sales/price/ranking performance under an Ozon category path, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ozon-category-products-v2?view=api&co-from=github-ecommerce-api)

Category: Ozon Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ozon_category_products_v2`

`POST https://api.nexscope.ai/ozon/categoryProductsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ozon-category-products-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `categoryPath` | string | Yes | Full Ozon Russian category path, levels separated by /, e.g., Одежда/Женская одежда/Футболки и топы женские |  |
| `startDate` | string | No | Statistics start date YYYY-MM-DD; latest is yesterday |  |
| `endDate` | string | No | Statistics end date YYYY-MM-DD; latest is yesterday |  |
| `page` | integer | No | Page number, starting from 1 |  |
| `pageSize` | integer | No | Rows per page 1-100, default 100 |  |
| `sortField` | string | No | Sort column name (snake_case), e.g., sales, revenue, final_price, balance, rating |  |
| `sortDirection` | string | No | asc / desc |  |
| `currency` | string | No | Currency code, default RUB, e.g., USD |  |
| `currencyRate` | integer | No | Custom exchange rate (for non-default currency) |  |
| `includeFbs` | boolean | No | Whether to include FBS data |  |
| `filters` | array | No | Numeric conditions combined with AND |  |
| `filters[].field` | string | No | Snake-case numeric column name, such as sales, final_price, rating, comments, balance, revenue, days_in_stock, turnover_days, lost_profit or category_position |  |
| `filters[].op` | string | No | GTE, LTE, GT, LT, EQ, NOT_EQ or BETWEEN |  |
| `filters[].value` | number | No | Primary value; lower bound for BETWEEN |  |
| `filters[].value2` | number | No | Required upper bound for BETWEEN |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ozon-category-products-v2.json request.json
python3 examples/python/run.py ozon-category-products-v2 request.json --dry-run
node examples/javascript/run.mjs ozon-category-products-v2 request.json --dry-run
```

### Published request example

```json
{
  "endDate": "2026-07-31",
  "page": 1,
  "currencyRate": 1,
  "startDate": "2026-07-01",
  "includeFbs": false,
  "pageSize": 100,
  "categoryPath": "Электроника/Телефоны и смарт-часы/Аксессуары для смартфонов и телефонов/Чехлы для смартфонов"
}
```

## Response

[Complete response definition](../../schemas/ozon-category-products-v2.response.json) · [Response example](../../examples/responses/ozon-category-products-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": 1,
        "brandId": 1,
        "sellerId": 1,
        "nicheId": 1,
        "firstDate": "2026-01-01",
        "imageUrl": "https://example.com/image.jpg",
        "productPageUrl": "https://example.com/image.jpg",
        "price": 1,
        "oldPrice": 1,
        "ozonCardPrice": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "averagePrice": 1,
        "rating": 1,
        "reviewCount": 1,
        "balance": 1,
        "balanceFbs": 1,
        "frozenStocks": 1,
        "warehousesCount": 1,
        "isFbs": false,
        "salesPerDay": 1,
        "monthlySalesUnits": 1,
        "monthlySalesRevenue": 1,
        "lostProfit": 1,
        "daysInSite": 1,
        "daysInStock": 1,
        "turnoverDays": 1,
        "position": 1,
        "categoryPosition": 1,
        "revenueSharePercent": 1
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
