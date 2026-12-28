# Nexscope Copyright Detection API

Detect image copyright infringement risks by comparing against a database of registered copyrighted works with similarity scoring, TRO litigation history, and radar-based infringement assessment. Triggered when users mention copyright detection, image infringement check, copyright risk analysis, TRO risk, copyright similarity search, rights owner lookup, or copyright compliance verification. Even if the user does not explicitly say "copyright," this skill should be triggered whenever the need involves checking whether an image may infringe registered copyright works.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/copyright-detection?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_copyright_detection`

`POST https://api.nexscope.ai/tools/copyrightDetection`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/copyright-detection.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public HTTP(S) image URL up to 1000 characters. Provide a URL to the image, without credentials or a fragment. | {"maxLength": 1000, "minLength": 1} |
| `topNumber` | integer | Yes | Recall quantity, range 10-200 | {"minimum": 10, "maximum": 200} |
| `enableRadar` | boolean | Yes | Whether to enable radar detection |  |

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
cp payloads/copyright-detection.json request.json
python3 examples/python/run.py copyright-detection request.json --dry-run
node examples/javascript/run.mjs copyright-detection request.json --dry-run
```

### Published request example

```json
{
  "enableRadar": false,
  "topNumber": 10,
  "imageUrl": "https://m.media-amazon.com/images/I/719mRAn2VrL._AC_SL1500_.jpg"
}
```

## Response

[Complete response definition](../../schemas/copyright-detection.response.json) · [Response example](../../examples/responses/copyright-detection.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "subRadarResult": 1,
        "copyrightUrl": "https://example.com/image.jpg",
        "troCase": false,
        "troHolder": false
      }
    ],
    "detectId": "example-id",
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
