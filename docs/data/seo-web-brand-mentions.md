# Web Brand Mentions

Bounded Web Brand Mentions observations. One Live request and fixed result limit; upstream costs remain unapproved.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-web-brand-mentions?view=api&co-from=github-ecommerce-api)

Category: Pages & Websites · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-web-brand-mentions/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_web_brand_mentions` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-web-brand-mentions.request.json) · [Editable request](../../payloads/seo-web-brand-mentions.json) · [Response schema](../../schemas/seo-web-brand-mentions.response.json) · [Illustrative response](../../examples/responses/seo-web-brand-mentions.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-web-brand-mentions payloads/seo-web-brand-mentions.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Web Brand Mentions API?

Find a bounded page-level sample of observed brand or keyword mentions.

- **Review web mentions of a brand.** Search for the brand phrase and inspect returned domains, URLs, titles and snippets as evidence of a mention.
- **Find publisher coverage to review.** Shortlist relevant pages from the response and open the original sources before reporting what they say.
- **Track a defined search phrase.** Record the exact phrase and sampling limits when comparing subsequent retrievals. Preserve the result scope in reports.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_web_brand_mentions` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
