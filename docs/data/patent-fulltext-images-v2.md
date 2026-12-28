# Patent Fulltext Images API

Retrieve fulltext images (drawings, diagrams, charts) from patent documents by patent ID or publication number. Triggered when users ask about patent images, patent drawings, patent diagrams, patent illustrations, fulltext drawings, patent charts, patent technical drawings, or want to view/download embedded images in patent documents, patent fulltext drawings, patent diagrams, technical drawings, patent images, or Nexscope. Even if the user does not explicitly mention "fulltext drawings," this skill should be triggered whenever their need involves obtaining visual content (drawings, diagrams, charts) from specific patents.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/patent-fulltext-images-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_patent_fulltext_images_v2`

`POST https://api.nexscope.ai/patent/fulltextImagesV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/patent-fulltext-images-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `patentId` | string | No | Patent ID |  |
| `patentNumber` | string | No | Publication (grant) number |  |
| `limit` | string | No | Total number of images to return, max 100, default "100" |  |
| `offset` | string | No | Offset |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/patent-fulltext-images-v2.json request.json
python3 examples/python/run.py patent-fulltext-images-v2 request.json --dry-run
node examples/javascript/run.mjs patent-fulltext-images-v2 request.json --dry-run
```

### Published request example

```json
{
  "limit": "100",
  "patentNumber": "US11299876B2",
  "offset": "0"
}
```

## Response

[Complete response definition](../../schemas/patent-fulltext-images-v2.response.json) · [Response example](../../examples/responses/patent-fulltext-images-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "patentId": "example-id",
        "fulltextImagePath": "https://example.com/image.jpg"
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
