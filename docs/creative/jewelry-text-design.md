# Jewelry Text Design API

Generate linked text for jewelry or accessory designs.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/jewelry-text-design?view=api&co-from=github-ecommerce-api)

Category: Multimodal AI · Creative API

## Endpoint

MCP tool: `nexscope_jewelry_text_design`

`POST https://api.nexscope.ai/creative/jewelryTextDesign`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

Use the returned task ID to check the result without submitting another request.

`GET https://api.nexscope.ai/creative/jewelryTextDesign/tasks/{taskId}`

## Request parameters

[Complete request definition](../../schemas/jewelry-text-design.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `fontname` | string | Yes | Font name. Allowed values: Caitlyn, ItaliannoRob, Alison, ALSScript, WhiteAngelica, Milkshake, ScriptMTBold, PassionsConflictROB, Sacramento, Cervanttis, Notera 2 PERSONAL USE ONLY, UyghurMerdane, OldEnglishText, Halimun, AlexBrush, Scriptina, CounselorScript, EliannaBoldItalic, AutumnChant, MagnoliaScript. |  |
| `fontSize` | integer | Yes | Output font size. |  |
| `left` | boolean | No | Whether to add a ring on the left side. Defaults to false. |  |
| `right` | boolean | No | Whether to add a ring on the right side. Defaults to false. |  |
| `prompt` | string | Yes | Jewelry text content. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/jewelry-text-design.json request.json
python3 examples/python/run.py jewelry-text-design request.json --dry-run
node examples/javascript/run.mjs jewelry-text-design request.json --dry-run
```

Check an existing task with the same account.

```bash
python3 examples/python/run.py jewelry-text-design --task TASK_ID --dry-run
```

### Published request example

```json
{
  "fontname": "UyghurMerdane",
  "fontSize": 10,
  "left": false,
  "right": false,
  "prompt": "hello"
}
```

## Response

[Complete response definition](../../schemas/jewelry-text-design.response.json) · [Response example](../../examples/responses/jewelry-text-design.json)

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
