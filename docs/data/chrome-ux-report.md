# Chrome UX Report

Look up mobile real-user LCP, INP, and CLS p75 for a public web page in the current 28-day observation window.

[All APIs](../../README.md#complete-api-catalog) · [Official API docs](https://www.nexscope.ai/api-docs/chrome-ux-report?co-from=github-ecommerce-api) · [MCP tool](https://www.nexscope.ai/mcp-map/chrome-ux-report?co-from=github-ecommerce-api) · [Integration demo](../../demos/seo/pages-websites/chrome-ux-report/README.md)

Category: Pages & Websites · Data API

## REST request

POST https://api.nexscope.ai/api/skill-api/v1/skills/chrome-ux-report/run

Send a Nexscope API key in the Authorization bearer header and set Content-Type to application/json. Submit the required url field as a public HTTP or HTTPS page URL up to 2,048 characters. Use a URL without credentials or a custom port. Nexscope removes its query string and fragment before lookup.

```bash
curl --silent --show-error --fail-with-body \
  'https://api.nexscope.ai/api/skill-api/v1/skills/chrome-ux-report/run' \
  -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  -H 'Content-Type: application/json' \
  -H 'X-Nexscope-Http-Status: semantic' \
  --data @payloads/chrome-ux-report.json
```

## Interpret the result

| Result | What to report | Credits |
| --- | --- | ---: |
| AVAILABLE with level URL | Measurements for the returned page target. | 10 |
| AVAILABLE with level ORIGIN | Site-wide measurements for the returned origin. The page had no qualifying mobile sample. | 10 |
| NO_DATA | Neither lookup had a qualifying sample. The target, level, dates and p75 are null. | 0 |

Each lookup settles once. Read firstDate and lastDate as inclusive dates. LCP and INP are in milliseconds, and CLS is unitless. Preserve null for any unavailable metric. The platform cost field is elapsed time in milliseconds.

Check the business code on every response. A nonzero code indicates a failure. The optional semantic HTTP header enables meaningful HTTP statuses, including 429 for capacity or rate limiting, 504 for an upstream timeout, and 502 or 503 for provider or local service failure. These failed lookups cost 0 credits. Retry transient errors with backoff. Review any uncertain result before resubmitting.

## MCP request

Use an authenticated Nexscope MCP session. Send the following tools/call request. The REST business envelope appears in structuredContent. Check isError and the business code. NO_DATA is a successful result.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "nexscope_chrome_ux_report",
    "arguments": {
      "url": "https://www.allbirds.com/products/mens-wool-runner-nz-natural-black-blizzard"
    }
  }
}
```

## Schemas and examples

- [Request schema](../../schemas/chrome-ux-report.request.json) and [response schema](../../schemas/chrome-ux-report.response.json)
- [Allbirds request](../../payloads/chrome-ux-report.json) and [full API Docs response fixture](../../examples/responses/chrome-ux-report.json)
- [Published example](https://api.nexscope.ai/api/skill-api/v1/doc-examples/chrome-ux-report) and [published Q&A](https://api.nexscope.ai/api/skill-api/v1/doc-qa/chrome-ux-report)

The fixture uses the published sample measurements and illustrative timing metadata. A live query uses the current observation window.

Attribute the measurements to [Google Chrome UX Report](https://developer.chrome.com/docs/crux) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
