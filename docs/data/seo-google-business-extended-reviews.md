# Google Business Extended Reviews

Bounded Google extended business review observations. Fixed US/en standard-priority task; missing review fields remain explicit.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-google-business-extended-reviews?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-extended-reviews/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_google_business_extended_reviews` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-google-business-extended-reviews.request.json) · [Editable request](../../payloads/seo-google-business-extended-reviews.json) · [Response schema](../../schemas/seo-google-business-extended-reviews.response.json) · [Illustrative response](../../examples/responses/seo-google-business-extended-reviews.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-google-business-extended-reviews payloads/seo-google-business-extended-reviews.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-extended-reviews/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Google Business Extended Reviews API?

Retrieve an extended Google Business review sample under a separate actual-cost rule.

- **Investigate detailed feedback.** Use the listing’s verified reference when an extended sample is needed for a review of recurring customer issues.
- **Keep standard and extended runs distinct.** Record which endpoint produced each sample so reports and credit reconciliations can distinguish the two retrieval modes.
- **Compare selected branches.** Run the extended lookup on a small set of verified listings. Compare matching periods and disclose limits when a returned sample is incomplete.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_google_business_extended_reviews` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
