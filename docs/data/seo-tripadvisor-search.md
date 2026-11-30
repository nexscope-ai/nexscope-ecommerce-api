# Tripadvisor Search

Retrieve bounded Nexscope Tripadvisor Search results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-tripadvisor-search?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-tripadvisor-search/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_tripadvisor_search` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-tripadvisor-search.request.json) · [Editable request](../../payloads/seo-tripadvisor-search.json) · [Response schema](../../schemas/seo-tripadvisor-search.response.json) · [Illustrative response](../../examples/responses/seo-tripadvisor-search.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-tripadvisor-search payloads/seo-tripadvisor-search.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-tripadvisor-search/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Tripadvisor Search API?

Search Tripadvisor listings by keyword and numeric location code. Results include a listing path usable by the reviews endpoint.

- **Find places in a market.** Search for a venue type with the intended location code and review returned titles, categories and ratings.
- **Resolve the correct venue.** Compare similarly named listings and retain the selected urlPath with the matching location code.
- **Prepare a review lookup.** Reuse a listing path from search in Tripadvisor Reviews to keep the review sample tied to the selected place.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_tripadvisor_search` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
