# Trustpilot Business Search API

Find reviewed businesses by keyword. The provider meters the valid records returned for this request. Each continuation is a separate query.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-trustpilot-business-search?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-trustpilot-business-search?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/trustpilot/businessSearch`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Business search keyword. |
| `options` | object | No | Optional parameters for this operation. |
| `options.maxPages` | integer | No | Maximum provider pages for this request. Default is 1. |
| `options.cursor` | string | No | Opaque continuation cursor from the previous response. |
| `options.semantic` | boolean | No | Enable semantic search where available. |

## Use cases

### Find reviewed businesses by name or keyword

Search Trustpilot for [BUSINESS_KEYWORD] and list the businesses returned on the first page.

### Find businesses related to a concept

Search Trustpilot for [BUSINESS_CONCEPT] with semantic search enabled. Show the returned search mode and businesses.

### Continue a business search

Repeat [BUSINESS_KEYWORD] with the same search mode and the previous [CURSOR]. Return the next set of businesses and the available continuation information.

## MCP and response examples

Call `nexscope_data_trustpilot_business_search` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-trustpilot-business-search.request.json)
- [Full response schema](../../schemas/data-trustpilot-business-search.response.json)
- [Editable request payload](../../payloads/data-trustpilot-business-search.json)
- [Illustrative response fixture](../../examples/responses/data-trustpilot-business-search.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-trustpilot-business-search payloads/data-trustpilot-business-search.json --dry-run
```
