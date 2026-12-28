# TikTok Creator Detail API

TikTok Creator Detail with public market data.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-creator-detail?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_creator_detail`

`POST https://api.nexscope.ai/tiktok/creatorDetail`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-creator-detail.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `country` | string | Yes | Lowercase TikTok market code. | {"example": "us", "description": "Lowercase TikTok market code.", "enum": ["br", "de", "es", "fr", "gb", "id", "it", "jp", "mx", "my", "ph", "sg", "th", "us", "vn"], "type": "string"} |
| `id` | string | Yes | Creator ID, preserved as a string. | {"example": "7302162228386776110", "description": "Creator ID, preserved as a string.", "minLength": 1, "type": "string"} |
| `include` | string | No | Comma-separated optional detail sections: core, channel, portrait. | {"example": "core,channel,portrait", "description": "Comma-separated optional detail sections: core, channel, portrait.", "pattern": "^(core\|channel\|portrait)(,(core\|channel\|portrait))*$", "type": "string"} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-creator-detail.json request.json
python3 examples/python/run.py tiktok-creator-detail request.json --dry-run
node examples/javascript/run.mjs tiktok-creator-detail request.json --dry-run
```

### Published request example

```json
{
  "country": "us",
  "id": "7302162228386776110",
  "include": "core,channel,portrait"
}
```

## Response

[Complete response definition](../../schemas/tiktok-creator-detail.response.json) · [Response example](../../examples/responses/tiktok-creator-detail.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": {
      "items": [
        {
          "id": null,
          "ins_id": null,
          "nickname": null
        }
      ],
      "channel": {
        "items": [
          {
            "channel_country_code": null,
            "channel_ec_video_30d_avg_engagement_rate": null,
            "channel_ec_video_30d_avg_play_count": null
          }
        ]
      },
      "portrait": {
        "items": [
          {
            "id": null,
            "portrait_age_distribution": null,
            "portrait_follower_count": null
          }
        ]
      },
      "core": {
        "items": [
          {
            "core_author_avg_engagement_rate": null,
            "core_follower_count": null,
            "core_product_count": null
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
