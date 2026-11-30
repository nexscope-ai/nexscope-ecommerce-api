# Google Shopping Reviews

Bounded reviews for a product selected from your Shopping Products result. Fixed US/en and depth ten. A fresh owner-bound product reference is required.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-shopping-reviews?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-shopping-reviews/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_shopping_reviews` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-shopping-reviews.request.json) · [Editable request](../../payloads/seo-shopping-reviews.json) · [Response schema](../../schemas/seo-shopping-reviews.response.json) · [Illustrative response](../../examples/responses/seo-shopping-reviews.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-shopping-reviews payloads/seo-shopping-reviews.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-shopping-reviews/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Google Shopping Reviews API?

Retrieve reviews for a product reference returned by a previous Google Shopping Products call on the same account.

- **Reuse a known product.** Pass the Shopping Products call reference and the matching productRef returned in that call. Retrieve reviews for the selected product.
- **Investigate product feedback.** Group the returned reviews by packaging, fit or other product attributes. Keep the product reference attached to the sample.
- **Handle a product with no review sample.** Record a successful EMPTY result when the provider returns no rows. Use the existing result when reconciling charges or checking status.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_shopping_reviews` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.

Replace the sample source identifiers with eligible references from your own account.
