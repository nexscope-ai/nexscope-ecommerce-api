# Google Hotels Search

Retrieve bounded Nexscope Google Hotels Search results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-google-hotels-search?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-hotels-search/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_google_hotels_search` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-google-hotels-search.request.json) · [Editable request](../../payloads/seo-google-hotels-search.json) · [Response schema](../../schemas/seo-google-hotels-search.response.json) · [Illustrative response](../../examples/responses/seo-google-hotels-search.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-google-hotels-search payloads/seo-google-hotels-search.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Google Hotels Search API?

Find hotel listings and available quotes scoped to specified dates, adult count and currency.

- **Compare hotel quotes on the same terms.** Search one market with the same stay dates, guest count and currency so returned prices can be compared.
- **Shortlist hotels for details.** Retain hotelIdentifier and the original search conditions for a follow-up Google Hotel Info lookup.
- **Handle missing quote evidence.** Show which hotels had a matching price response. Leave availability unknown when no quote was observed.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_google_hotels_search` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.

Replace the illustrated dates with valid stay dates before testing.
