# Google Hotel Info

Retrieve bounded Nexscope Google Hotel Info results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-google-hotel-info?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-hotel-info/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_google_hotel_info` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-google-hotel-info.request.json) · [Editable request](../../payloads/seo-google-hotel-info.json) · [Response schema](../../schemas/seo-google-hotel-info.response.json) · [Illustrative response](../../examples/responses/seo-google-hotel-info.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-google-hotel-info payloads/seo-google-hotel-info.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the Google Hotel Info API?

Look up one hotel with its Google Hotels identifier. Daily quotes are optional and incur a separate actual-cost tier.

- **Check a specific hotel's quote.** Reuse the identifier from Hotel Search and keep the same stay dates, adult count, location and currency.
- **Inspect prices by night.** Set loadPricesByDates when daily quotes are needed. Compare only returned dates and keep the optional request cost separate.
- **Review quote scope.** Display the observed quote with its dates, currency and occupancy so it is not reused for a different stay.

Check the returned status, data coverage and charged credits for the completed call.

A compatible MCP client can use `nexscope_seo_google_hotel_info` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.

Replace the illustrated dates with valid stay dates before testing.
