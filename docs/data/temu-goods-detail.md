# Nexscope Temu Product Detail API

Product Detail using Nexscope Temu data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/temu-goods-detail?view=api&co-from=github-ecommerce-api)

Category: Temu Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_temu_goods_detail`

`POST https://api.nexscope.ai/temu/goodsDetailV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/temu-goods-detail.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `goodsId` | string | Yes | Product ID returned by product search. | {"maxLength": 100, "description": "Product ID returned by product search.", "minLength": 1, "type": "string"} |
| `regionId` | integer | No | Temu region from sites[].regionId; never siteId. | {"description": "Temu region from sites[].regionId; never siteId.", "minimum": 1, "default": 211, "type": "integer"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/temu-goods-detail.json request.json
python3 examples/python/run.py temu-goods-detail request.json --dry-run
node examples/javascript/run.mjs temu-goods-detail request.json --dry-run
```

### Published request example

```json
{
  "goodsId": "601100240999226",
  "regionId": 211
}
```

## Response

[Complete response definition](../../schemas/temu-goods-detail.response.json) · [Response example](../../examples/responses/temu-goods-detail.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "columns": [],
    "goods": {},
    "history": [],
    "regionId": 211
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
