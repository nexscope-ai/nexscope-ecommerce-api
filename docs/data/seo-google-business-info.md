# Google Business Info

Bounded Google business info observations. Fixed US/en standard-priority task; no contact details or user-supplied depth.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-google-business-info?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-info/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_google_business_info` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-google-business-info.request.json) · [Editable request](../../payloads/seo-google-business-info.json) · [Response schema](../../schemas/seo-google-business-info.response.json) · [Illustrative response](../../examples/responses/seo-google-business-info.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-google-business-info payloads/seo-google-business-info.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-google-business-info/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Google Business Profile API?

Retrieve a Google business listing profile from a supported listing identifier or keyword.

- **Check a known listing.** Use a CID or Place ID for the intended location and verify the returned title and category before recording profile details.
- **Review branch categories.** Retrieve profiles for selected branches and compare the observed category values and identifiers.
- **Resolve an ambiguous venue name.** Use a focused keyword, then check the returned listing identifiers before attaching the result to an internal business record.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_google_business_info` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
