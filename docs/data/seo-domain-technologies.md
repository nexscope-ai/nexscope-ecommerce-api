# Domain Technologies

Bounded technology observations for one public domain. One Live request; no contact details or arbitrary filters.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-domain-technologies?view=api&co-from=github-ecommerce-api)

Category: Pages & Websites · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-domain-technologies/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_domain_technologies` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-domain-technologies.request.json) · [Editable request](../../payloads/seo-domain-technologies.json) · [Response schema](../../schemas/seo-domain-technologies.response.json) · [Illustrative response](../../examples/responses/seo-domain-technologies.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-domain-technologies payloads/seo-domain-technologies.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Domain Technologies API?

Look up observed technology names and categories for a single domain.

- **Audit your website stack.** Check a known domain and group detected technologies by category. Record when the provider last observed the site.
- **Compare public storefront infrastructure.** Run the lookup on selected domains and compare detected ecommerce, analytics or hosting technologies.
- **Spot changes for follow-up.** Compare successive observations and investigate differences using other evidence when a detection is missing.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_domain_technologies` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
