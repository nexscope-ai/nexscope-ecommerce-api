# Trustpilot Business Reviews

Recent Trustpilot reviews for one business domain, with observed text, rating and time. Fixed 20-review depth and standard-priority asynchronous task.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-trustpilot-reviews?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-trustpilot-reviews/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_trustpilot_reviews` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-trustpilot-reviews.request.json) · [Editable request](../../payloads/seo-trustpilot-reviews.json) · [Response schema](../../schemas/seo-trustpilot-reviews.response.json) · [Illustrative response](../../examples/responses/seo-trustpilot-reviews.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-trustpilot-reviews payloads/seo-trustpilot-reviews.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-trustpilot-reviews/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Trustpilot Reviews API?

Read a bounded sample of reviews for a Trustpilot business domain.

- **Triage customer issues.** Use a confirmed business domain, then group the returned review text by theme. Keep the original rating and publication time with each excerpt.
- **Compare recent feedback.** Retrieve comparable samples for two verified domains. Report the returned sample size alongside any comparisons of ratings or issues.
- **Review verification evidence.** Preserve the verification value on each review when present. Leave missing values unknown when summarizing review evidence.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_trustpilot_reviews` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
