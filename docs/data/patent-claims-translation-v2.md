# Patent Claims Translation API

Retrieves translated patent claims from the Nexscope (Nexscope) patent database. Trigger when the user asks about patent claims, claims translation, viewing claims in specific languages (Chinese, English, or Japanese), querying patent claims by patent ID or publication number, analyzing claim text, claim translation, patent claim translation, Nexscope, patent translation. Also trigger when the user needs patent claim content in a specific language, even without explicitly mentioning translated claims.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-claims-translation-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_claims_translation_v2`

`POST https://api.nexscope.ai/patent/claimsTranslationV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-claims-translation-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID. Up to 100 English comma-separated values are supported. When both patentNumber and this are present, the patent ID takes precedence. Max length: 60000 characters |  |
| `patentNumber` | string | No | Publication (announcement) number. Up to 100 English comma-separated values are supported. Max length: 60000 characters |  |
| `lang` | string | No | Translation language. Supports en (English, default), cn (Chinese), jp (Japanese). Max length: 1000 characters |  |
| `replaceByRelated` | integer | No | Whether to substitute with a family patent when claims are unavailable: 1 yes, 0 no (default) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-claims-translation-v2.json request.json
python3 examples/python/run.py patent-claims-translation-v2 request.json --dry-run
node examples/javascript/run.mjs patent-claims-translation-v2 request.json --dry-run
```

### Published request example

```json
{
  "lang": "en",
  "patentNumber": "CN115000000A",
  "replaceByRelated": 0
}
```

## Response

[Complete response definition](../../schemas/patent-claims-translation-v2.response.json) · [Response example](../../examples/responses/patent-claims-translation-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id"
      }
    ],
    "columns": [],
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
