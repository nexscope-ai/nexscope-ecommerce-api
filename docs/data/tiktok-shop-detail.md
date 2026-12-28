# TikTok Shop Detail API

TikTok Shop Detail with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-shop-detail?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_shop_detail`

`POST https://api.nexscope.ai/tiktok/shopDetail`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-shop-detail.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `id` | string | Yes | Shop ID, preserved as a string. | {"example": "7495205878591949358", "description": "Shop ID, preserved as a string.", "minLength": 1, "type": "string"} |
| `include` | string | No | Comma-separated optional detail sections: core, channel. | {"example": "core,channel", "description": "Comma-separated optional detail sections: core, channel.", "pattern": "^(core\|channel)(,(core\|channel))*$", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-shop-detail.json request.json
python3 examples/python/run.py tiktok-shop-detail request.json --dry-run
node examples/javascript/run.mjs tiktok-shop-detail request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "id": "7495205878591949358",
  "include": "core,channel"
}
```

## Response

[Complete response definition](../../schemas/tiktok-shop-detail.response.json) · [Response example](../../examples/responses/tiktok-shop-detail.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "seller_id": null,
          "shop_name": null
        }
      ],
      "core": {
        "items": [
          {
            "id": null,
            "core_seller_id": null,
            "core_region": null
          }
        ]
      },
      "channel": {
        "items": [
          {
            "id": null,
            "channel_seller_id": null,
            "channel_seller_sold_count_for_last_30_days": null
          }
        ]
      }
    }
  },
  "code": 0,
  "msg": "ok",
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
