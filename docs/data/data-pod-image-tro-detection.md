# Print-on-Demand Image IP Search API

Find similar IP for print-on-demand artwork and review similarity scores and any available temporary restraining order case details.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-pod-image-tro-detection?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-pod-image-tro-detection?co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/ai/podImageTroDetect`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `mainProductImage` | string | Yes | Public HTTP(S) image URL, Base64 data URI, or raw Base64. JPEG, PNG, WEBP, and GIF up to 10 MiB. |
| `description` | string | No | Optional short product or artwork description. |
| `language` | string | No | Response text language. |

## Use cases

### Find similar artwork before publishing

Check [ARTWORK_IMAGE_URL] for similar IP. Return candidate titles, IP types, and similarity scores from the image search.

### Check artwork with a description

Check [ARTWORK_IMAGE_URL] and include [ARTWORK_DESCRIPTION] as provided. Return English result text and any available rights holder and registration details.

### Review available court case leads

Check [ARTWORK_IMAGE_URL] and summarize any returned plaintiff, court docket, and filing date for similar candidates. Keep unavailable case details blank.

## MCP and response examples

Call `nexscope_data_pod_image_tro_detection` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

A successful response can contain zero candidates. Similarity scores describe search relevance from 0 to 1.

- [Full request schema](../../schemas/data-pod-image-tro-detection.request.json)
- [Full response schema](../../schemas/data-pod-image-tro-detection.response.json)
- [Editable request payload](../../payloads/data-pod-image-tro-detection.json)
- [Illustrative response fixture](../../examples/responses/data-pod-image-tro-detection.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-pod-image-tro-detection payloads/data-pod-image-tro-detection.json --dry-run
```
