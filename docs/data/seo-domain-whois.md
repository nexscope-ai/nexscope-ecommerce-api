# Domain Whois Overview

Bounded Domain Whois Overview observations. One Live request and fixed result limit; upstream costs remain unapproved.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-domain-whois?view=api&co-from=github-ecommerce-api)

Category: Pages & Websites · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-domain-whois/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_domain_whois` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-domain-whois.request.json) · [Editable request](../../payloads/seo-domain-whois.json) · [Response schema](../../schemas/seo-domain-whois.response.json) · [Illustrative response](../../examples/responses/seo-domain-whois.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-domain-whois payloads/seo-domain-whois.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Domain Whois Overview API?

Read allowed domain registration metadata such as registrar and available registration dates.

- **Check a domain's registration state.** Review the returned registered flag and registrar for a candidate domain. Confirm any purchase decision with the registrar.
- **Plan a renewal review.** Use returned expiry dates to prioritize domains for a manual renewal check. Leave missing dates unclassified.
- **Compare registration evidence.** Track the registrar and available dates in an internal inventory without inferring registrant identity.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_domain_whois` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
