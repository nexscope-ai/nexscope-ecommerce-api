# Trustpilot Business Reviews API

Read public business reviews with rating, language, date and topic filters. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-trustpilot-business-reviews?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-trustpilot-business-reviews?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/trustpilot/businessReviews`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Trustpilot review page URL, merchant domain, or merchant website URL. |
| `options` | object | No | Optional parameters for this operation. |
| `options.maxPages` | integer | No | Maximum provider pages for this request. Default is 1. |
| `options.cursor` | string | No | Opaque continuation cursor from the previous response. |
| `options.sort` | string | No | Review ordering. Defaults to recency. |
| `options.languages` | string | No | Review language filter, such as en or de. Defaults to all. |
| `options.stars` | integer | No | Filter by one rating from 1 through 5. |
| `options.date` | string | No | Filter by review age. |
| `options.topics` | array\|string | No | Up to ten topic IDs as an array or a comma-separated string. All supplied topics must match. |

## Use cases

### Review recent feedback by rating and language

Read one page of recent English one-star reviews for [BUSINESS_DOMAIN] from the last 30 days. Summarize issues mentioned in the returned review sample.

### Find reviews about known business topics

Read reviews for [BUSINESS_DOMAIN] that match the topic IDs [TOPIC_IDS] obtained from its business profile. Use at most ten IDs and summarize the returned feedback.

### Continue the same Trustpilot review sample

For [BUSINESS_DOMAIN], keep the previous filters and use [CURSOR] to fetch the next review page. Report the returned sample and any new cursor.

## MCP and response examples

Call `nexscope_data_trustpilot_business_reviews` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-trustpilot-business-reviews.request.json)
- [Full response schema](../../schemas/data-trustpilot-business-reviews.response.json)
- [Editable request payload](../../payloads/data-trustpilot-business-reviews.json)
- [Illustrative response fixture](../../examples/responses/data-trustpilot-business-reviews.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-trustpilot-business-reviews payloads/data-trustpilot-business-reviews.json --dry-run
```
