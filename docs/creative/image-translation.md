# Image Translation API

Translate text inside an image.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/image-translation?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_image_translation`

`POST https://api.nexscope.ai/image/translation`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/image/translation/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/image-translation.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `imageUrl` | string | Yes | Public URL of a JPG, JPEG, PNG, or WEBP image up to 4 MB and between 385 and 3000 pixels. |  |
| `translationPlatform` | string | Yes | Translation platform. Supported values: deepl (DeepL), chatgpt (ChatGPT). |  |
| `sourceLanguage` | string | Yes | Source language code. Supported values: CHS (Simplified Chinese), ENG (English), CHT (Traditional Chinese), ESP (Spanish), JPN (Japanese), KOR (Korean), PT (Portuguese), ROM (Romanian), RUS (Russian), VIN (Vietnamese), DEU (German). |  |
| `targetLanguage` | string | Yes | Target language code. Supported values: AR, BG, BN, CHS, CHT, CKB, CSY, DA, DEU, EL, ENG, ESP, ET, FA, FI, FIL, FRA, GU, HE, HI, HR, HUN, ID, ITA, JPN, JW, KOR, LO, LT, LV, MR, MS, MY, NLD, NO, PLK, PT, PTB, ROM, RUS, SK, SL, SV, SW, TA, TE, TG, TH, TL, TRK, UK, UR, VIN. |  |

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
    "maxFileSizeBytes": "4194304",
    "maxFiles": 1,
    "minWidthPixels": 385,
    "maxWidthPixels": 3000,
    "minHeightPixels": 385,
    "maxHeightPixels": 3000,
    "minAspectRatio": null,
    "maxAspectRatio": null
  }
]
```

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/image-translation.json request.json
python3 examples/python/run.py image-translation request.json --dry-run
node examples/javascript/run.mjs image-translation request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py image-translation --task TASK_ID --dry-run
```

### Published request example

```json
{
  "imageUrl": "https://example.com/product.jpg",
  "translationPlatform": "deepl",
  "sourceLanguage": "CHS",
  "targetLanguage": "ENG"
}
```

## Response

[Complete response definition](../../schemas/image-translation.response.json) · [Response example](../../examples/responses/image-translation.json)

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
