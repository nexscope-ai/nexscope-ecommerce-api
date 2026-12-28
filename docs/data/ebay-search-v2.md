# Ebay Search API

Search and browse product listings across multiple eBay international sites. Trigger when user mentions eBay product search, eBay listing query, eBay price comparison, eBay market browsing, eBay sold items, eBay auction search, eBay product research, eBay products, eBay pricing, eBay competitors, eBay auctions, eBay market analysis — even if "eBay" is not explicitly mentioned, as long as the need involves searching products on eBay, comparing eBay prices, finding sold listings, or analyzing eBay market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ebay-search-v2?view=api&co-from=github-ecommerce-api)

Category: eBay Marketplace · Data API

## Endpoint

MCP tool: `nexscope_ebay_search_v2`

`POST https://api.nexscope.ai/ebay/searchV3`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/ebay-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | No | Search keyword, max 1024 characters; required unless categoryId is supplied |  |
| `ebayDomain` | string | No | eBay site domain, default ebay.com. Options: ebay.com (United States), ebay.co.uk (United Kingdom), ebay.de (Germany), ebay.fr (France), ebay.it (Italy), ebay.es (Spain), ebay.ca (Canada), ebay.com.au (Australia), ebay.nl (Netherlands), ebay.at (Austria), ebay.ch (Switzerland), ebay.pl (Poland), ebay.ie (Ireland), ebay.com.hk (Hong Kong, China), ebay.com.my (Malaysia), ebay.com.sg (Singapore) |  |
| `page` | integer | No | Page number for pagination, default 1 |  |
| `pageSize` | integer | No | Maximum results per page, default 50. Options: 25, 50, 100, 200 |  |
| `orderBy` | string | No | Sort order, default 12 (Best Match). Options: 1 (Ending soonest), 2 (Price lowest), 3 (Price highest), 7 (Distance nearest), 10 (Newly listed), 12 (Best Match), 15 (Price + shipping lowest), 16 (Price + shipping highest), 18 (New first), 19 (Used first) |  |
| `priceMin` | number | No | Minimum price filter |  |
| `priceMax` | number | No | Maximum price filter |  |
| `itemCondition` | string | No | Item condition codes separated by \|. Options: 1000, 1500, 1750, 2000, 2010, 2020, 2030, 2500, 2750, 3000, 7000 |  |
| `buyingFormat` | string | No | Buying format. Options: Auction, BIN (Buy It Now), BO (Best Offer) |  |
| `showOnly` | string | No | Filter conditions, comma-separated for multiple values. Options: Complete (Ended), FR (Free returns), RPA (Returns accepted), AS (Authorized seller), Savings (Discounts), SaleItems (Sale items), Lots (Lots), Charity (Charity), AV, FS (Free shipping), LPickup (Local pickup) |  |
| `location` | integer | No | Country/region code of item location (e.g., 1=United States, 2=Canada, 3=United Kingdom, 45=China, 77=Germany) |  |
| `prefLoc` | string | No | Preferred location scope. Options: 1 (Domestic), 2 (Regional), 3 (Worldwide) |  |
| `zipCode` | string | No | ZIP or postal code for filtering shippable items by region |  |
| `categoryId` | integer | No | eBay category ID for category-specific search; required unless keyword is supplied |  |
| `noCache` | boolean | No | Whether to bypass cache, default false |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/ebay-search-v2.json request.json
python3 examples/python/run.py ebay-search-v2 request.json --dry-run
node examples/javascript/run.mjs ebay-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case",
  "page": 1,
  "pageSize": 50
}
```

## Response

[Complete response definition](../../schemas/ebay-search-v2.response.json) · [Response example](../../examples/responses/ebay-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "products": [
      {
        "productId": "example-id",
        "price": 1,
        "minPrice": 1,
        "maxPrice": 1,
        "oldPrice": 1,
        "imageUrl": "https://example.com/image.jpg",
        "sellerReviews": 1,
        "positiveFeedbackInPercentage": 1,
        "salesQuantity": 1,
        "bidsCount": 1,
        "sponsored": false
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
