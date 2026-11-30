# Reddit User Profile API

Look up public Reddit account details and activity metadata. The provider typically meters one valid profile. See the receipt for any included records.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-reddit-user-profile?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-reddit-user-profile?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/reddit/userProfile`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public Reddit profile URL or username, with optional u/ prefix. |
| `options` | object | No | Optional parameters for this operation. |
| `options.tab` | string | No | Choose submissions, comments, or the public activity overview. |

## Use cases

### Review a public Reddit profile

Look up [REDDIT_PROFILE_URL_OR_USERNAME] in overview mode and summarize the public profile and activity included in the result.

### Read submissions included with the profile

Look up [REDDIT_USERNAME] in submitted mode. Summarize the submissions included with the public profile and report any continuation information.

## MCP and response examples

Call `nexscope_data_reddit_user_profile` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-reddit-user-profile.request.json)
- [Full response schema](../../schemas/data-reddit-user-profile.response.json)
- [Editable request payload](../../payloads/data-reddit-user-profile.json)
- [Illustrative response fixture](../../examples/responses/data-reddit-user-profile.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-reddit-user-profile payloads/data-reddit-user-profile.json --dry-run
```
