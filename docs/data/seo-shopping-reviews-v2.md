# Google Shopping Reviews API

Bounded reviews for a product selected from your Shopping Products result.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/seo-shopping-reviews-v2?view=api&co-from=github-ecommerce-api)

Category: Reviews & Reputation · Data API

## Endpoint

MCP tool: `nexscope_seo_shopping_reviews_v2`

`POST https://api.nexscope.ai/seo/shoppingReviewsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/seo/shoppingReviewsV2/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/seo-shopping-reviews-v2.request.json)

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/seo-shopping-reviews-v2.json request.json
python3 examples/python/run.py seo-shopping-reviews-v2 request.json --dry-run
node examples/javascript/run.mjs seo-shopping-reviews-v2 request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py seo-shopping-reviews-v2 --task TASK_ID --dry-run
```

### Published request example

```json
{
  "productRef": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "task_id": "22222222-2222-4222-8222-222222222222"
}
```

## Response

[Complete response definition](../../schemas/seo-shopping-reviews-v2.response.json) · [Response example](../../examples/responses/seo-shopping-reviews-v2.json)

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
