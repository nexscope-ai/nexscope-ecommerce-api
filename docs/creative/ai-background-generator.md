# AI Background Generator API

Generate an ecommerce scene image from a prompt.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/ai-background-generator?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_ai_background_generator`

`POST https://api.nexscope.ai/creative/aiBackgroundGenerator`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/aiBackgroundGenerator/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/ai-background-generator.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `prompt` | string | Yes | Text prompt describing the desired scene. |  |
| `imageUrl` | string | No | Optional reference image URL. |  |
| `style` | string | No | Style preset. Supported values: scene-material, portrait-material, ancient-chinese, expressive-sketch, cyberpunk, pixel-illustration, tranquil-ink, anime-line-art, makoto-shinkai, hayao-miyazaki, cg, monochrome-illustration, retro-anime, chibi-character, realistic-oil-painting, c4d-paper-cut, expressive-watercolor, fresh-anime. |  |
| `scale` | string | No | Output aspect ratio. Supported values: 1:1, 16:9, 9:16. Defaults to 1:1. |  |
| `outputNum` | integer | No | Number of images to generate, from 1 to 4. Defaults to 4. |  |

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
cp payloads/ai-background-generator.json request.json
python3 examples/python/run.py ai-background-generator request.json --dry-run
node examples/javascript/run.mjs ai-background-generator request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py ai-background-generator --task TASK_ID --dry-run
```

### Published request example

```json
{
  "prompt": "a premium phone case on a clean marble desk",
  "imageUrl": "https://example.com/product.jpg",
  "style": "scene-material",
  "scale": "1:1",
  "outputNum": 4
}
```

## Response

[Complete response definition](../../schemas/ai-background-generator.response.json) · [Response example](../../examples/responses/ai-background-generator.json)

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
