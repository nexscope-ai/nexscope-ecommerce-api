# TikTok Product Detail API

TikTok Product Detail with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-product-detail?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_product_detail`

`POST https://api.nexscope.ai/tiktok/productDetail`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-product-detail.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `id` | string | Yes | Product ID, preserved as a string. | {"example": "1732052189676081387", "description": "Product ID, preserved as a string.", "minLength": 1, "type": "string"} |
| `include` | string | No | Comma-separated optional detail sections: core, channel. | {"example": "core,channel", "description": "Comma-separated optional detail sections: core, channel.", "pattern": "^(core\|channel)(,(core\|channel))*$", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-product-detail.json request.json
python3 examples/python/run.py tiktok-product-detail request.json --dry-run
node examples/javascript/run.mjs tiktok-product-detail request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "id": "1732052189676081387",
  "include": "core,channel"
}
```

## Response

[Complete response definition](../../schemas/tiktok-product-detail.response.json) · [Response example](../../examples/responses/tiktok-product-detail.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "product_id": null,
          "product_name": null
        }
      ],
      "core": {
        "items": [
          {
            "id": null,
            "product_gmv": null,
            "product_sold_count": null
          }
        ]
      },
      "channel": {
        "items": [
          {
            "id": null,
            "video_30d_gmv": null,
            "video_30d_sold_count": null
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
