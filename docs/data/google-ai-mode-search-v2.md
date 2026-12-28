# Google AI Mode Search API

AI Overview (AI Mode) scraping via Google Search. Returns AI-summarized key points for a single keyword, ideal for deep research, technical Q&A, long-tail product selection, and cross-border consumer preference analysis using the latest web information. Single-round only; follow-ups require the agent to summarize context and issue a new request. Triggered by: Google AI, AI Overview, AI Mode, Google AI search, AI search, deep research, consumer preference analysis, web summary, long-tail product research, cross-border market insights.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/google-ai-mode-search-v2?view=api&co-from=github-ecommerce-api)

Category: Search & Trend Intelligence · Data API

## Endpoint

MCP tool: `nexscope_google_ai_mode_search_v2`

`POST https://api.nexscope.ai/google/aiModeSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/google-ai-mode-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Google search keyword, passed as the q= parameter to initiate a Google AI Mode search. Only supports single-turn conversation; follow-up prompts are not supported. To ask follow-up questions, the agent must independently summarize key information from the previous AI overview, concatenate the new question, and send it as a new keyword in a new request |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/google-ai-mode-search-v2.json request.json
python3 examples/python/run.py google-ai-mode-search-v2 request.json --dry-run
node examples/javascript/run.mjs google-ai-mode-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "best phone case material for iPhone"
}
```

## Response

[Complete response definition](../../schemas/google-ai-mode-search-v2.response.json) · [Response example](../../examples/responses/google-ai-mode-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "sourceUrl": "https://example.com/image.jpg",
    "resultsNum": 1,
    "costTime": 1,
    "costToken": 1,
    "taskId": "example-id"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
