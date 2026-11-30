# Trustpilot Business Profile API

Look up a business profile, rating and review topics. The provider typically meters one valid profile. See the receipt for any included records.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-trustpilot-business-profile?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-trustpilot-business-profile?co-from=github-ecommerce-api)

Category: Public Social Media Research · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/trustpilot/businessProfile`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `target` | string | Yes | Trustpilot review page URL, merchant domain, or merchant website URL. |
| `options` | object | No | Optional parameters for this operation. |
| `options.includeTopics` | boolean | No | Include the business review topics. |

## Use cases

### Check a merchant’s public rating

Look up [BUSINESS_DOMAIN] and summarize the public business profile, including any returned rating information.

### Find topics for a targeted review lookup

Retrieve the Trustpilot profile for [BUSINESS_DOMAIN] with review topics included. List the available topic names and IDs for a later business review search.

## MCP and response examples

Call `nexscope_data_trustpilot_business_profile` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

The response fixture shows the no-data format. A verified response with results is unavailable. The `pointCost` field records provider points rather than Nexscope credits.

- [Full request schema](../../schemas/data-trustpilot-business-profile.request.json)
- [Full response schema](../../schemas/data-trustpilot-business-profile.response.json)
- [Editable request payload](../../payloads/data-trustpilot-business-profile.json)
- [Illustrative response fixture](../../examples/responses/data-trustpilot-business-profile.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-trustpilot-business-profile payloads/data-trustpilot-business-profile.json --dry-run
```
