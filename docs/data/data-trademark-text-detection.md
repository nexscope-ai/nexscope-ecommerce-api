# Trademark Text Detection API

Screen product titles or descriptions for trademark matches, risk-ranked candidates, jurisdiction coverage and registration evidence.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/data-trademark-text-detection?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/data-trademark-text-detection?co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/ai/trademarkTextDetect`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

A request may consume Nexscope credits. Check the official API documentation for current pricing.

## Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `productTitle` | string | No | Product title. Supply a title, product text, or both. No surrounding whitespace. |
| `productText` | string | No | Product description or bullet points. No surrounding whitespace. |
| `regions` | array | No | Two-letter codes. EU maps to EM. At most 20 distinct codes after normalization. Omit or pass [] for unrestricted coverage. |
| `mode` | string | No | Smart can review and rerank rule matches. Fast uses rules only. |
| `riskMode` | string | No | Balanced excludes low-risk candidates rejected in review. Strict keeps review-approved or high-risk candidates. Full keeps all candidates. Fast always uses full. |
| `limit` | integer | No | Maximum registration-level rows. |
| `nameLimit` | integer | No | Maximum name-level risk candidates. |
| `evidenceLimit` | integer | No | Maximum name-level match evidence records. |
| `includeDead` | boolean | No | Include expired records. Pending or unknown status can still appear when false. |
| `includeNumberDetails` | boolean | No | Expand up to 2,000 nested number details. Registration-level results remain available when false. |

Provide at least one of `productTitle`, `productText`.

## Use cases

### Screen a listing title by jurisdiction

Screen [PRODUCT_TITLE] in the US and EU using smart detection. Show the overall signal, jurisdiction coverage, and the matching text for high-risk candidates.

### Screen listing copy and bullet points

Screen [PRODUCT_DESCRIPTION_AND_BULLETS] using fast detection without a jurisdiction filter. Return the match evidence and explain any coverage gaps shown in the result.

### Prioritize a strict review

Review [PRODUCT_TITLE] and [DESCRIPTION] in smart mode with the strict risk strategy. Exclude dead records, return at most 20 candidate names, and flag a truncated candidate list.

### Review registration numbers and owner evidence

Screen [PRODUCT_TEXT] with the full risk strategy and include number details. Return up to 100 registration rows and 50 evidence rows. Preserve registration and application numbers exactly as returned and flag any truncated list.

### Summarize findings without expanded numbers

Screen [PRODUCT_TITLE] with the balanced strategy and omit expanded number details. Summarize the risk-ranked names and keep the separately returned registration rows available for review.

## MCP and response examples

Call `nexscope_data_trademark_text_detection` with `tools/call`. The public response is in `structuredContent` for MCP and in the response body for REST.

Check the outer `code` for success (`0`). The `data` field carries the operation result. The top-level `cost` field is elapsed time in milliseconds.

Use the returned `coverage` fields to interpret supported jurisdictions. Preserve registration and application numbers as strings, including leading zeros.

- [Full request schema](../../schemas/data-trademark-text-detection.request.json)
- [Full response schema](../../schemas/data-trademark-text-detection.response.json)
- [Editable request payload](../../payloads/data-trademark-text-detection.json)
- [Illustrative response fixture](../../examples/responses/data-trademark-text-detection.json)

Preview the request without sending it:

```bash
python3 examples/python/run.py data-trademark-text-detection payloads/data-trademark-text-detection.json --dry-run
```
