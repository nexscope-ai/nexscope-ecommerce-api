# Print & Pattern Extraction API

Extract printed artwork from an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/print-pattern-extraction?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_print_pattern_extraction`

`POST https://api.nexscope.ai/creative/printPatternExtraction`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/printPatternExtraction/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/print-pattern-extraction.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the image containing the print. The image must be up to 20 MB and between 385 and 8192 pixels in both width and height. |  |

### Asset upload constraints

```json
[
  {
    "fieldName": "imageUrl",
    "mediaKind": "image",
    "acceptedContentTypes": [
      "image/jpeg",
      "image/png",
      "image/webp"
    ],
    "maxFileSizeBytes": "20971520",
    "maxFiles": 1,
    "minWidthPixels": 385,
    "maxWidthPixels": 8192,
    "minHeightPixels": 385,
    "maxHeightPixels": 8192,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/print-pattern-extraction.json request.json
python3 examples/python/run.py print-pattern-extraction request.json --dry-run
node examples/javascript/run.mjs print-pattern-extraction request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py print-pattern-extraction --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg"
}
```

## Response

[Complete response definition](../../schemas/print-pattern-extraction.response.json) · [Response example](../../examples/responses/print-pattern-extraction.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "taskId": "example-task",
    "status": "PENDING",
    "result": null
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
