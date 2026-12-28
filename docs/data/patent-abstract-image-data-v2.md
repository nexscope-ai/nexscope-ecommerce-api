# Patent Abstract Image Data API

Retrieves patent abstract images (drawings) from the Nexscope (Nexscope) patent database by patent ID or publication number. Trigger when the user mentions patent abstract drawings, patent diagrams, patent figures, patent images, abstract drawing retrieval, patent image lookup, patent abstract images, patent drawings, patent illustrations, Nexscope, abstract image lookup. Also trigger when the user needs to view the drawings or figures in patent documents, even without explicitly mentioning Nexscope.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-abstract-image-data-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_abstract_image_data_v2`

`POST https://api.nexscope.ai/patent/abstractImageDataV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-abstract-image-data-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent IDs. At least one of patentId and patentNumber must be provided. Separate up to 100 IDs with English commas. If both fields are present, patentId takes precedence. Max length 60000 characters. | {"maxLength": 60000} |
| `patentNumber` | string | No | Publication/announcement numbers. At least one of patentId and patentNumber must be provided. Separate up to 100 numbers with English commas. If both fields are present, patentId takes precedence. Max length 60000 characters. | {"maxLength": 60000} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-abstract-image-data-v2.json request.json
python3 examples/python/run.py patent-abstract-image-data-v2 request.json --dry-run
node examples/javascript/run.mjs patent-abstract-image-data-v2 request.json --dry-run
```

### Published request example

```json
{
  "patentNumber": "US11299876B2"
}
```

## Response

[Complete response definition](../../schemas/patent-abstract-image-data-v2.response.json) · [Response example](../../examples/responses/patent-abstract-image-data-v2.json)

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
