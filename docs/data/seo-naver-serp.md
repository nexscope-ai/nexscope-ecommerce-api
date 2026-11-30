# NAVER Organic SERP

Bounded naver organic search results with observed ranking and source URLs. Fixed market, standard priority, one task and at most eight reads.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-naver-serp?view=api&co-from=github-ecommerce-api)

Category: Search Results & Rankings · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-naver-serp/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_naver_serp` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-naver-serp.request.json) · [Editable request](../../payloads/seo-naver-serp.json) · [Response schema](../../schemas/seo-naver-serp.response.json) · [Illustrative response](../../examples/responses/seo-naver-serp.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-naver-serp payloads/seo-naver-serp.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-naver-serp/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Naver Organic Search Results API?

Read a bounded organic Naver sample. The request takes a keyword without market or language overrides.

- **Check a Korean product query.** Use a Korean product keyword and capture URLs and original ranks from the returned Naver sample.
- **Review content coverage.** Compare result titles for a topic to identify which kinds of pages appear in the sampled results.
- **Track a recurring keyword.** Keep the query and observation time alongside each sample. Treat missing placement outside the returned rows as unknown.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_naver_serp` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
