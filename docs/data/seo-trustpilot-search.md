# Trustpilot Business Search

Search Trustpilot business profiles with bounded rating and review-count observations. One standard-priority task and at most eight fixed reads; missing observations are explicit.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-trustpilot-search?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/api/skill-api/v1/skills/seo-trustpilot-search/run`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `nexscope_seo_trustpilot_search` when calling through MCP.

Nexscope settles credits on the server using the actual provider cost and the current account pricing rules. Read settlement from `data.usage.billingStatus` and `data.usage.chargedCredits`. The outer HTTP envelope field `cost` measures elapsed time in milliseconds.

## Request and response

[Request schema](../../schemas/seo-trustpilot-search.request.json) · [Editable request](../../payloads/seo-trustpilot-search.json) · [Response schema](../../schemas/seo-trustpilot-search.response.json) · [Illustrative response](../../examples/responses/seo-trustpilot-search.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py seo-trustpilot-search payloads/seo-trustpilot-search.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Retrieve the task result

A successful submission can return a processing receipt. Save its `data.callId` and use it as the `taskId` path parameter. Use the same account and API key to poll the existing call. Polling is free.

```bash
curl --fail-with-body -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  "https://api.nexscope.ai/api/skill-api/v1/skills/seo-trustpilot-search/tasks/${CALL_ID}"
```

Continue reading that record while its status is `PROCESSING`. A terminal receipt can contain results, an empty result, or a failure. The published response example is a completed result. With MCP, read the same call using `nexscope_seo_call_result` and its `callId` argument.

## Examples and use cases

What can I do with the Trustpilot Business Search API?

Find Trustpilot business listings by name and retrieve the domain used by the reviews endpoint.

- **Match a brand to its listing.** Search for the company name and compare returned domains before choosing the listing used in a reputation report.
- **Disambiguate similar names.** Keep the listing title and domain together when several companies share a name. Select the matching domain before retrieving reviews.
- **Build a review shortlist.** Record available ratings and review counts for shortlisted listings. Use the reviews endpoint only for domains selected for follow-up.

If the run response is PROCESSING, preserve its callId and check the original call for the completed result.

A compatible MCP client can use `nexscope_seo_trustpilot_search` with the illustrated arguments when the tool is enabled.

The request and response examples use fictional data. Review the actual status and charged credits in your own response.
