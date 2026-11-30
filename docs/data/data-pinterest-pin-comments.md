# Pinterest Pin Comments API

Read comments and their continuation cursor for a public Pin. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-pinterest-pin-comments?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-pinterest-pin-comments?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/pinterest/pinComments`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public Pin URL or numeric Pin ID. |
| `options` | object | No | Optional parameters for this operation. |
| `options.maxPages` | integer | No | Maximum provider pages for this request. Default is 1. |
| `options.cursor` | string | No | Opaque continuation cursor from the previous response. |

## Use cases

### Read the first page of public Pin comments

Read the first page of comments on [PIN_URL_OR_ID]. Summarize themes in the returned comments and show the continuation bookmark if there is one.

### Continue a reviewed Pin discussion

For the same Pin [PIN_URL_OR_ID], use the previous bookmark [CURSOR] to read the next comments. Mark this as a separate page.

## MCP and response examples

Call `nexscope_data_pinterest_pin_comments` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-pinterest-pin-comments.request.json)
- [Full response schema](../../schemas/data-pinterest-pin-comments.response.json)
- [Editable request payload](../../payloads/data-pinterest-pin-comments.json)
- [Illustrative response fixture](../../examples/responses/data-pinterest-pin-comments.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-pinterest-pin-comments payloads/data-pinterest-pin-comments.json --dry-run
```
