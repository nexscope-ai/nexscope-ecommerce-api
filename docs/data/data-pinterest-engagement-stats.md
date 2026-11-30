# Pinterest Engagement Statistics API

Read engagement metrics for a public Pinterest item. The provider typically meters one valid statistics object.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-pinterest-engagement-stats?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-pinterest-engagement-stats?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/pinterest/engagementStats`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public Pin URL or numeric Pin ID. |
| `options` | object | No | Optional parameters for this operation. |

## Use cases

### Read publicly available engagement counts

Use Pinterest Engagement Statistics for [PUBLIC_POST_URL_OR_ID]. List returned engagement counts, preserving missing counts as unknown.

### Compare engagement on two public posts

Use Pinterest Engagement Statistics separately for [POST_A] and [POST_B]. Compare only counts present in both responses and keep each count associated with its returned URL.

## MCP and response examples

Call `nexscope_data_pinterest_engagement_stats` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-pinterest-engagement-stats.request.json)
- [Full response schema](../../schemas/data-pinterest-engagement-stats.response.json)
- [Editable request payload](../../payloads/data-pinterest-engagement-stats.json)
- [Illustrative response fixture](../../examples/responses/data-pinterest-engagement-stats.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-pinterest-engagement-stats payloads/data-pinterest-engagement-stats.json --dry-run
```
