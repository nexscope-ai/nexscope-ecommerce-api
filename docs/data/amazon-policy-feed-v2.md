# Amazon Policy Feed API

Query Amazon is latest policy, regulation, and compliance feed. Supports paginated browsing by marketplace and time range (with AI-generated Chinese summaries), and fetching full article body by record ID. Trigger when users mention Amazon policies & regulations, seller compliance announcements, platform rule changes, policy alerts, FBA/fee policy updates, multi-marketplace policy tracking, policy original text, news details, or similar terms. Even if the user does not explicitly mention "policy feed," trigger this skill whenever the request involves Amazon is officially published policies, regulations, and news for sellers, including their full text.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-policy-feed-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_policy_feed_v2`

`POST https://api.nexscope.ai/amazon/policyFeedV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-policy-feed-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `site` | string | No | Amazon marketplace code in uppercase; defaults to US. Site filtering applies only to some news types. |  |
| `publishedAtGte` | string | No | Inclusive publication or change time lower bound, yyyy-MM-dd HH:mm:ss; defaults to seven days before the request. |  |
| `publishedAtLte` | string | No | Inclusive publication or change time upper bound, yyyy-MM-dd HH:mm:ss; defaults to the request time. |  |
| `page` | integer | No | Page number, starting from 1. |  |
| `pageSize` | integer | No | Items per page, range 1-100. |  |
| `id` | string | No | 32-character news record ID from data[].id. Required for the detail endpoint; omit for the list endpoint. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-policy-feed-v2.json request.json
python3 examples/python/run.py amazon-policy-feed-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-policy-feed-v2 request.json --dry-run
```

### Published request example

```json
{
  "site": "US",
  "page": 1,
  "pageSize": 20
}
```

## Response

[Complete response definition](../../schemas/amazon-policy-feed-v2.response.json) · [Response example](../../examples/responses/amazon-policy-feed-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "type": "tableListWorkbenches",
    "data": [
      {
        "id": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4",
        "title": "Amazon policy update",
        "summaryZh": "Policy summary",
        "originalUrl": "https://example.com/news",
        "publishedAt": "2026-01-01 00:00:00"
      }
    ],
    "stdout": "# Amazon policy update",
    "title": "Amazon policy update",
    "summaryZh": "Policy summary",
    "costTime": 1,
    "costToken": 1,
    "columns": []
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
