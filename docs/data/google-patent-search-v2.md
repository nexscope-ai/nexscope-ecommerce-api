# Google Patent Search API

Google Patent Search public data API.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/google-patent-search-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_google_patent_search_v2`

`POST https://api.nexscope.ai/google/patentSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/google-patent-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `q` | string | Yes | Patent search query, maximum 1000 characters |  |
| `num` | integer | No | Results per page, from 10 to 100 |  |
| `page` | integer | No | Page number, starting at 1 |  |
| `country` | string | No | Country codes separated by English commas, such as US,CN,WO |  |
| `language` | string | No | Google Patents language values separated by English commas |  |
| `before` | string | No | Upper date boundary such as filing:20260101 |  |
| `after` | string | No | Lower date boundary such as filing:20200101 |  |
| `sort` | string | No | Sort order: new or old |  |
| `type` | string | No | Document type: PATENT or DESIGN |  |
| `status` | string | No | Document status: GRANT or APPLICATION |  |
| `patents` | boolean | No | Include patent results |  |
| `scholar` | boolean | No | Include scholar results |  |
| `litigation` | string | No | Litigation filter: YES or NO |  |
| `inventor` | string | No | Inventor names separated by English commas |  |
| `assignee` | string | No | Assignee names separated by English commas |  |
| `clustered` | boolean | No | Cluster results by classification when supplied; only true is supported |  |
| `dups` | string | No | Omit for patent-family deduplication; language selects publication-text deduplication |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/google-patent-search-v2.json request.json
python3 examples/python/run.py google-patent-search-v2 request.json --dry-run
node examples/javascript/run.mjs google-patent-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "q": "wireless earbuds",
  "num": 10,
  "page": 1
}
```

## Response

[Complete response definition](../../schemas/google-patent-search-v2.response.json) · [Response example](../../examples/responses/google-patent-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "results": [],
    "summary": {
      "cpc": [
        {
          "percentage": 100,
          "key": "Total"
        }
      ]
    }
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
