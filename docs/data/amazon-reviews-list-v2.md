# Amazon Reviews List API

Fetch and analyze Amazon product reviews by ASIN, supporting 15 marketplaces (including US) with star rating filtering. Triggered when users mention Amazon reviews, US reviews, product reviews, buyer complaints, negative reviews, positive reviews, star ratings, review analysis, review sentiment, product improvement suggestions, Vine reviews, verified purchase reviews, competitor review research, Amazon reviews, US reviews, Amazon.com reviews, product feedback, negative review analysis, positive review analysis, star rating filter, review sentiment analysis, product improvement insights, Vine reviews, competitor reviews, customer feedback. Even if users do not explicitly say "reviews", this skill should be triggered whenever the task involves reading, filtering, or analyzing Amazon product customer reviews.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-reviews-list-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_reviews_list_v2`

`POST https://api.nexscope.ai/amazon/reviewsListV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-reviews-list-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `asin` | string | Yes | Amazon product ASIN |  |
| `domainCode` | string | No | Amazon domain code, default com. Options: com, ca, co.uk, in, de, fr, it, es, co.jp, com.au, com.br, nl, se, com.mx, ae. Use com for the US site |  |
| `star1Num` | integer | No | Number of 1-star reviews, default 10, max 100 |  |
| `star2Num` | integer | No | Number of 2-star reviews, default 10, max 100 |  |
| `star3Num` | integer | No | Number of 3-star reviews, default 10, max 100 |  |
| `star4Num` | integer | No | Number of 4-star reviews, default 10, max 100 |  |
| `star5Num` | integer | No | Number of 5-star reviews, default 10, max 100 |  |
| `filterByKeyword` | string | No | Filter reviews by keyword, max length 1000 characters |  |
| `sortBy` | string | No | Review sort order: recent (most recent reviews) or helpful (most helpful reviews), default recent |  |
| `reviewerType` | string | No | Reviewer type: all_reviews (all reviews) or avp_only_reviews (verified purchases only), default all_reviews |  |
| `mediaType` | string | No | Media type: all_contents (all content) or media_reviews_only (reviews with media only), default all_contents |  |
| `formatType` | string | No | Format type: all_formats (all formats) or current_format (current format), default all_formats |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-reviews-list-v2.json request.json
python3 examples/python/run.py amazon-reviews-list-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-reviews-list-v2 request.json --dry-run
```

### Published request example

```json
{
  "asin": "B072MQ5BRX",
  "domainCode": "com",
  "star4Num": 1,
  "star3Num": 1,
  "star2Num": 1,
  "star1Num": 1,
  "star5Num": 1
}
```

## Response

[Complete response definition](../../schemas/amazon-reviews-list-v2.response.json) · [Response example](../../examples/responses/amazon-reviews-list-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "reviewId": "example-id",
        "asin": "B072MQ5BRX",
        "date": "2026-01-01",
        "verified": false,
        "vine": false,
        "numberOfHelpful": 1,
        "imageUrlList": [],
        "videoUrlList": [],
        "countRatings": 1,
        "countReviews": 1,
        "variationId": "example-id",
        "variationList": [],
        "currentPage": 1,
        "statusCode": 1,
        "locale": {},
        "reviewSummary": {},
        "filters": {}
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
