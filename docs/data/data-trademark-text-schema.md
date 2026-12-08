# Trademark Detection Field Reference API

Retrieve supported jurisdictions, field definitions, detection limits and the current trademark data version.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-trademark-text-schema?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-trademark-text-schema?co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/ai/trademarkTextSchema`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Supply an empty JSON object or omit the body. This free endpoint returns the detector field reference.

## Request fields

No request fields are required.

## Use cases

### Check the current detection contract

Retrieve the current trademark lookup schema. Summarize the input limits, field definitions, and data and response versions. Use the field reference without running a detection.

### Identify countries with text detection coverage

List jurisdictions that support text detection, offer only registration profiles, or are uncovered. Include any source coverage notes.

## MCP and response examples

Call `nexscope_data_trademark_text_schema` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

- [Full request schema](../../schemas/data-trademark-text-schema.request.json)
- [Full response schema](../../schemas/data-trademark-text-schema.response.json)
- [Editable request payload](../../payloads/data-trademark-text-schema.json)
- [Illustrative response fixture](../../examples/responses/data-trademark-text-schema.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-trademark-text-schema payloads/data-trademark-text-schema.json --dry-run
```
