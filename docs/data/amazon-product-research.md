# Amazon Product Research API

Browse the complete set of independently callable Amazon product-research APIs.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-product-research?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_product_research`

`POST https://api.nexscope.ai/amazon/productResearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-product-research.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `goal` | string | No | Optional filter: all, search, detail, reviews, image-search, opportunity, keyword, price-history, or sales-estimates. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-product-research.json request.json
python3 examples/python/run.py amazon-product-research request.json --dry-run
node examples/javascript/run.mjs amazon-product-research request.json --dry-run
```

### Published request example

```json
{
  "goal": "all"
}
```

## Response

[Complete response definition](../../schemas/amazon-product-research.response.json) · [Response example](../../examples/responses/amazon-product-research.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "directoryType": "amazon-product-research-directory",
    "goal": "all",
    "count": 33,
    "recommendedApis": [
      {
        "typicalFields": [
          "keyword",
          "marketplace"
        ],
        "requestExample": {
          "marketplace": "US",
          "keyword": "wireless speaker"
        },
        "reason": "Search Amazon storefront results by keyword.",
        "endpoint": "/amazon/searchV3",
        "slug": "amazon-search-v2",
        "operation": "amazon_search"
      },
      {
        "typicalFields": [
          "keyword",
          "marketplace"
        ],
        "requestExample": {
          "marketplace": "US",
          "keyword": "wireless speaker"
        },
        "reason": "Search Amazon Alexa ranking and product results.",
        "endpoint": "/amazon/alexaSearchV2",
        "slug": "amazon-alexa-search-v2",
        "operation": "amazon_alexa_search"
      }
    ],
    "usage": "Invoke one recommended API directly for the actual research result."
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
