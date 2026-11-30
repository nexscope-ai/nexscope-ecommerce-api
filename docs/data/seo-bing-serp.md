# BING Organic SERP

Bounded bing organic search results with observed ranking and source URLs. Fixed market, standard priority, one task and at most eight reads.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-bing-serp?view=api&co-from=github-ecommerce-api)

Category: Search Results & Rankings · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-bing-serp/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_bing_serp` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-bing-serp.request.json) · [Editable request](../../payloads/seo-bing-serp.json) · [Response schema](../../schemas/seo-bing-serp.response.json) · [Illustrative response](../../examples/responses/seo-bing-serp.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-bing-serp payloads/seo-bing-serp.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-bing-serp/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Bing Organic Search Results API?

Read a bounded sample of organic Bing rankings for a keyword in the supported market.

- **Check a brand's Bing position.** Search for a target keyword and retain matching result URLs together with their original rank fields.
- **Compare search snippets.** Review titles and descriptions across the returned Bing results to identify how competing pages describe the same topic.
- **Monitor one engine over time.** Repeat an analysis with the same keyword settings and record the observation time. Compare the bounded samples side by side.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_bing_serp` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
