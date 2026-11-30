# Pinterest Profile Details API

Read the profile of a public Pinterest account. The provider typically meters one valid profile. See the receipt for any included records.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-pinterest-profile?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-pinterest-profile?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/pinterest/profile`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Public Pinterest profile URL or username, with optional @ prefix. |
| `options` | object | No | Optional parameters for this operation. |

## Use cases

### Identify the public Pinterest account

Look up [PINTEREST_PROFILE_URL_OR_USERNAME] and summarize the available profile details.

### Review the work attached to a profile

Open the public profile [PINTEREST_USERNAME] and summarize the works included in this response. Report the included records as a sample.

## MCP and response examples

Call `nexscope_data_pinterest_profile` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-pinterest-profile.request.json)
- [Full response schema](../../schemas/data-pinterest-profile.response.json)
- [Editable request payload](../../payloads/data-pinterest-profile.json)
- [Illustrative response fixture](../../examples/responses/data-pinterest-profile.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-pinterest-profile payloads/data-pinterest-profile.json --dry-run
```
