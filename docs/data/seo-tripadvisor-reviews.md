# Tripadvisor Reviews

Retrieve bounded Nexscope Tripadvisor Reviews results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-tripadvisor-reviews?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-tripadvisor-reviews/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_tripadvisor_reviews` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-tripadvisor-reviews.request.json) · [Editable request](../../payloads/seo-tripadvisor-reviews.json) · [Response schema](../../schemas/seo-tripadvisor-reviews.response.json) · [Illustrative response](../../examples/responses/seo-tripadvisor-reviews.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-tripadvisor-reviews payloads/seo-tripadvisor-reviews.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-tripadvisor-reviews/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Tripadvisor Reviews API?

Retrieve up to ten Tripadvisor reviews for a listing path. A language filter changes the request cost.

- **Review guest feedback for a place.** Use the urlPath returned for the selected venue and preserve each review's text, rating and publication time.
- **Filter the review language.** Set languageCode when a language-specific sample is needed. Treat this as a separate request with its own charge.
- **Tag repeat themes.** Group the returned review text by topic and state the sample size when summarizing issues.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_tripadvisor_reviews` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
