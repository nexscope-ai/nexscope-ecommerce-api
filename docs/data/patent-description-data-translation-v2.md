# Patent Description Data Translation API

Retrieve translated patent description (specification) text from Nexscope. Triggered when users request patent specification translation, patent full text in other languages, translated patent full text, or want to view patent specifications in Chinese, English, or Japanese, patent specification translation, patent description translation, Nexscope, or patent translation. Also triggered when users provide a patent ID or publication number and request specification/description content in another language, or mention "patent specification translation," "description translation," "translated full text," or similar intent.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-description-data-translation-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_description_data_translation_v2`

`POST https://api.nexscope.ai/patent/descriptionDataTranslationV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-description-data-translation-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Up to 100 English comma-separated values are supported. Max length: 60000 characters |  |
| `patentNumber` | string | No | Publication (grant) number. At least one of patentId and patentNumber must be provided; if both are present, patentId takes priority. Up to 100 English comma-separated values are supported. Max length: 60000 characters |  |
| `lang` | string | No | Translation language, supports en (English, default), cn (Chinese), jp (Japanese). Max length: 1000 characters |  |
| `replaceByRelated` | integer | No | Whether to substitute with a family patent's description when the description is unavailable: 1 Yes, 0 No (default 0) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-description-data-translation-v2.json request.json
python3 examples/python/run.py patent-description-data-translation-v2 request.json --dry-run
node examples/javascript/run.mjs patent-description-data-translation-v2 request.json --dry-run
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

[Complete response definition](../../schemas/patent-description-data-translation-v2.response.json) · [Response example](../../examples/responses/patent-description-data-translation-v2.json)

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
