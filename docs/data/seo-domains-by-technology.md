# Domains by Technology

Bounded Domains by Technology observations. One Live request and fixed result limit; upstream costs remain unapproved.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-domains-by-technology?view=api&co-from=github-ecommerce-api)

Category: Pages & Websites · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-domains-by-technology/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_domains_by_technology` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-domains-by-technology.request.json) · [Editable request](../../payloads/seo-domains-by-technology.json) · [Response schema](../../schemas/seo-domains-by-technology.response.json) · [Illustrative response](../../examples/responses/seo-domains-by-technology.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-domains-by-technology payloads/seo-domains-by-technology.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Domains by Technology API?

Find a bounded sample of domains associated with a requested web technology.

- **Discover candidate sites on a platform.** Search for the technology name and use the returned domains as a shortlist for further verification.
- **Sample adoption in a technology category.** Compare separately obtained domain samples and keep per-query limits visible in analysis.
- **Verify a domain before outreach.** Use the observed match as a lead and independently verify the current implementation for individual domains.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_domains_by_technology` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
