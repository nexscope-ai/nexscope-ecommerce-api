# Google Business Reviews

Bounded Google business review observations. Fixed US/en standard-priority task; missing review fields remain explicit.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-google-business-reviews?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-reviews/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_google_business_reviews` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-google-business-reviews.request.json) · [Editable request](../../payloads/seo-google-business-reviews.json) · [Response schema](../../schemas/seo-google-business-reviews.response.json) · [Illustrative response](../../examples/responses/seo-google-business-reviews.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-google-business-reviews payloads/seo-google-business-reviews.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-reviews/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Google Business Reviews API?

Retrieve a standard sample of Google Business reviews for a selected listing.

- **Summarize branch feedback.** Use the branch’s Google Place ID and group the returned review text by recurring topics such as service or opening hours.
- **Track recurring issues.** Recheck the same listing over time and compare publication dates and available review IDs. Keep sample size visible in a recurring report.
- **Verify the listing before analysis.** Compare the returned listing identifiers with the requested reference. Preserve missing ratings or timestamps as unknown values.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_google_business_reviews` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
