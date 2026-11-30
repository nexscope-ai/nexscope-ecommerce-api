# GitHub Repository Search

Search public GitHub repositories by keyword. Returns one page of repository metadata, GitHub’s reported match count, and whether more results or incomplete results are available. 10 Nexscope credits per completed lookup, including valid empty results. Failed and rate-limited requests are not charged.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/social-github-repository-search?view=api&co-from=github-ecommerce-api)

Category: Social Media Data · Data API

## Endpoint and authentication

`POST https://api.nexscope.ai/social/github/search/repositories`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.
Use `social_github_repository_search` when calling through MCP.

Successful search calls cost 10 credits. Failed calls do not charge credits. Read the settled amount from `data.usage.chargedCredits`.

## Request and response

[Request schema](../../schemas/social-github-repository-search.request.json) · [Editable request](../../payloads/social-github-repository-search.json) · [Response schema](../../schemas/social-github-repository-search.response.json) · [Illustrative response](../../examples/responses/social-github-repository-search.json)

From the repository root, preview the POST before sending a billable request:

```bash
python3 examples/python/run.py social-github-repository-search payloads/social-github-repository-search.json --dry-run
```

Check the business `code` in the JSON response as well as the HTTP status. Replace example identifiers with values valid for your account and workflow.

## Examples and use cases

What can I do with the GitHub Repository Search API?

Search public GitHub repositories by keyword or GitHub repository search qualifiers.

- **Find storefront examples.** Search for `shopify theme language:liquid` and use the repository links to inspect relevant projects.
- **Shortlist integrations.** Search for `shopify inventory language:typescript` and compare the returned repository descriptions and update timestamps.
- **Review another page.** Request `page: 2` with the same query and page size when `hasMore` is true. Treat results marked `incompleteResults` as partial.

In an MCP client, call `social_github_repository_search` with the same arguments. The displayed example uses illustrative metrics.
