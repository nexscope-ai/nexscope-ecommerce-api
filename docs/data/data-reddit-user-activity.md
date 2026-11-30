# Reddit User Activity API

Read public submissions or comments from a Reddit account. The provider meters the valid records returned for this request. Each continuation is a separate query.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-reddit-user-activity?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-reddit-user-activity?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/reddit/userActivity`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public Reddit profile URL or username, with optional u/ prefix. |
| `options` | object | No | Optional parameters for this operation. |
| `options.tab` | string | No | Choose submissions, comments, or the public activity overview. |
| `options.limit` | integer | No | Maximum public activity records to request. |
| `options.after` | string | No | Continuation cursor returned by the previous page. |

## Use cases

### Review recent public submissions

Request up to 20 public submissions from [REDDIT_USERNAME] using the submitted tab. Summarize the topics found in the returned records.

### Continue a public comment history

Continue the comments tab for [REDDIT_USERNAME] from [AFTER_CURSOR], keeping the prior result limit. Summarize the returned comments and show any next cursor.

### Scan the combined public activity tab

Read the overview tab for [REDDIT_PROFILE_URL] and summarize the mix of public posts and comments in the returned activity.

## MCP and response examples

Call `nexscope_data_reddit_user_activity` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-reddit-user-activity.request.json)
- [Full response schema](../../schemas/data-reddit-user-activity.response.json)
- [Editable request payload](../../payloads/data-reddit-user-activity.json)
- [Illustrative response fixture](../../examples/responses/data-reddit-user-activity.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-reddit-user-activity payloads/data-reddit-user-activity.json --dry-run
```
