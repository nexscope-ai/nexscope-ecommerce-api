# Fine Cutout Image Segmentation API

Create a fine cutout task and return the completed result.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/fine-cutout-image-segmentation?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_fine_cutout_image_segmentation`

`POST https://api.nexscope.ai/creative/fineCutoutImageSegmentation`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/fineCutoutImageSegmentation/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/fine-cutout-image-segmentation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of the image to cut out. |  |
| `pointList` | array | Yes | Selection points. Each item should include x, y, and isSelect. |  |
| `scoreUrl` | string | No | Optional score map URL returned by a previous step. |  |
| `featureUrl` | string | No | Optional feature map URL returned by a previous step. |  |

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
    "minWidthPixels": null,
    "maxWidthPixels": null,
    "minHeightPixels": null,
    "maxHeightPixels": null,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/fine-cutout-image-segmentation.json request.json
python3 examples/python/run.py fine-cutout-image-segmentation request.json --dry-run
node examples/javascript/run.mjs fine-cutout-image-segmentation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py fine-cutout-image-segmentation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "pointList": [
    {
      "x": 120,
      "y": 180,
      "isSelect": true
    }
  ],
  "scoreUrl": "https://example.com/score.png",
  "featureUrl": "https://example.com/feature.bin"
}
```

## Response

[Complete response definition](../../schemas/fine-cutout-image-segmentation.response.json) · [Response example](../../examples/responses/fine-cutout-image-segmentation.json)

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
