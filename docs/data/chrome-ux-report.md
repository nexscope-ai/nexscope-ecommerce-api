# Chrome UX Report

Look up mobile real-user Core Web Vitals for a public page.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/chrome-ux-report?co-from=github-ecommerce-api)

Category: Pages & Websites · Data API

## Endpoint

MCP tool: `nexscope_chrome_ux_report`

`POST https://api.nexscope.ai/creative/chromeUxReport`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/chrome-ux-report.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `url` | string | Yes | A public HTTP or HTTPS page URL up to 2,048 characters. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/chrome-ux-report.json request.json
python3 examples/python/run.py chrome-ux-report request.json --dry-run
node examples/javascript/run.mjs chrome-ux-report request.json --dry-run
```

### Published request example

```json
{
  "url": "https://www.allbirds.com/products/mens-wool-runner-nz-natural-black-blizzard"
}
```

## Response

[Complete response definition](../../schemas/chrome-ux-report.response.json) · [Response example](../../examples/responses/chrome-ux-report.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "status": "AVAILABLE",
    "level": "URL",
    "firstDate": "2026-11-04",
    "p75": {
      "inpMs": 229,
      "cls": 0.03,
      "lcpMs": 895
    },
    "lastDate": "2026-12-01",
    "target": "https://www.allbirds.com/products/mens-wool-runner-nz-natural-black-blizzard"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
