# Web Search API

Web search, online retrieval, real-time information query, search engine search, Reddit and other community platform discussions, external site posts and trending topics. Trigger when users need to search for the latest information online, look up recent news or trends, query real-time data, research topics via search engines, browse Reddit or community discussions, discover external site posts and trending topics, obtain any online content, web search, online lookup, real-time information, news search, Reddit, trending topics, search engine. Even if the user does not explicitly say "search", trigger this skill whenever their intent involves obtaining real-time web information or verifying current facts.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/web-search-v2?view=api&co-from=github-ecommerce-api)

Category: Search & Trend Intelligence · Data API

## Endpoint

MCP tool: `nexscope_web_search_v2`

`POST https://api.nexscope.ai/web/searchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/web-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `keyword` | string | Yes | Search keyword, max length 1000 characters |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/web-search-v2.json request.json
python3 examples/python/run.py web-search-v2 request.json --dry-run
node examples/javascript/run.mjs web-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case"
}
```

## Response

[Complete response definition](../../schemas/web-search-v2.response.json) · [Response example](../../examples/responses/web-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "searchList": [
      {
        "score": 1,
        "url": "https://example.com/image.jpg"
      }
    ],
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
