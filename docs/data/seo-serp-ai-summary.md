# SERP AI Summary

Retrieve bounded Nexscope SERP AI Summary results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-serp-ai-summary?view=api&co-from=github-ecommerce-api)

Category: Search Results & Rankings · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-serp-ai-summary/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_serp_ai_summary` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-serp-ai-summary.request.json) · [Editable request](../../payloads/seo-serp-ai-summary.json) · [Response schema](../../schemas/seo-serp-ai-summary.response.json) · [Illustrative response](../../examples/responses/seo-serp-ai-summary.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-serp-ai-summary payloads/seo-serp-ai-summary.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the SERP AI Summary API?

Generate a DataForSEO summary of an eligible Google Organic SERP call owned by the same account.

- **Summarize a retained search result.** Pass sourceCallId from an eligible Google Organic SERP call on your account and retain the reference alongside the summary.
- **Inspect search themes.** Use the generated summary to organize themes in the original search result. Review the underlying rankings separately.
- **Reconcile source and summary costs.** Track the original SERP purchase and the summary as separate calls. Read completed results by their own call IDs.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_serp_ai_summary` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.

Replace the sample source identifiers with eligible references from your own account.
