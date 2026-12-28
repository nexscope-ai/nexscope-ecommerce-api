# SERP AI Summary API

Retrieve bounded Nexscope SERP AI Summary results.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-serp-ai-summary-v2?view=api&co-from=github-ecommerce-api)

Category: Search Results & Rankings · Data API

## Endpoint

MCP tool: `nexscope_seo_serp_ai_summary_v2`

`POST https://api.nexscope.ai/seo/serpAiSummaryV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/seo-serp-ai-summary-v2.request.json)

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/seo-serp-ai-summary-v2.json request.json
python3 examples/python/run.py seo-serp-ai-summary-v2 request.json --dry-run
node examples/javascript/run.mjs seo-serp-ai-summary-v2 request.json --dry-run
```

### Published request example

```json
{
  "taskId": "22222222-2222-4222-8222-222222222222"
}
```

## Response

[Complete response definition](../../schemas/seo-serp-ai-summary-v2.response.json) · [Response example](../../examples/responses/seo-serp-ai-summary-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "retryable": false,
    "reason": "IN_PROGRESS",
    "callId": "00000000-0000-4000-8000-000000000001",
    "status": "PROCESSING"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
