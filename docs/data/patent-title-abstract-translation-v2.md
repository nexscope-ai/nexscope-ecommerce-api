# Patent Title Abstract Translation API

Retrieve translated patent titles and abstracts from the Nexscope (Nexscope) patent database. Triggered when users request patent abstract translation, patent title translation, translated patent abstracts, patent content in other languages, patent abstracts in Chinese/English/Japanese, or need to look up abstracts and titles of specific patents by patent ID or publication number, patent abstract translation, patent title translation, Nexscope, patent translation, or abstract lookup. Also triggered when users mention Nexscope, Nexscope, or patent abstract queries, even if "translation" is not explicitly mentioned.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-title-abstract-translation-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_title_abstract_translation_v2`

`POST https://api.nexscope.ai/patent/titleAbstractTranslationV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-title-abstract-translation-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Nexscope patent IDs separated by English commas; maximum 60,000 characters |  |
| `patentNumber` | string | No | Publication numbers separated by English commas; maximum 60,000 characters |  |
| `replaceByRelated` | integer | No | Whether to substitute with a family patent's abstract when the abstract is unavailable: 1 Yes, 0 No. Default 0 |  |
| `lang` | string | No | Target translation language. Options: en (English, default), cn (Chinese), jp (Japanese). Max length: 1,000 characters |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-title-abstract-translation-v2.json request.json
python3 examples/python/run.py patent-title-abstract-translation-v2 request.json --dry-run
node examples/javascript/run.mjs patent-title-abstract-translation-v2 request.json --dry-run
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

[Complete response definition](../../schemas/patent-title-abstract-translation-v2.response.json) · [Response example](../../examples/responses/patent-title-abstract-translation-v2.json)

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
