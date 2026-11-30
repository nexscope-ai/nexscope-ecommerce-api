# Instagram Engagement Statistics API

Read engagement metrics for a public Instagram item. The provider typically meters one valid statistics object.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-instagram-engagement-stats?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-instagram-engagement-stats?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/instagram/engagementStats`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public post or Reel URL or shortcode. |
| `options` | object | No | Optional parameters for this operation. |

## Use cases

### Read publicly available engagement counts

Use Instagram Engagement Statistics for [PUBLIC_POST_URL_OR_ID]. List returned engagement counts, preserving missing counts as unknown.

### Compare engagement on two public posts

Use Instagram Engagement Statistics separately for [POST_A] and [POST_B]. Compare only counts present in both responses and keep each count associated with its returned URL.

## MCP and response examples

Call `nexscope_data_instagram_engagement_stats` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-instagram-engagement-stats.request.json)
- [Full response schema](../../schemas/data-instagram-engagement-stats.response.json)
- [Editable request payload](../../payloads/data-instagram-engagement-stats.json)
- [Illustrative response fixture](../../examples/responses/data-instagram-engagement-stats.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-instagram-engagement-stats payloads/data-instagram-engagement-stats.json --dry-run
```
