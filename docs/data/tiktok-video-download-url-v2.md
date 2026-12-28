# Tiktok Video Download Url API

Resolve TikTok video URLs to return no-watermark/watermarked download addresses, playback addresses, and cover image addresses for saving promotional video assets or offline analysis. Trigger when users mention TikTok video download, TikTok watermark-free download, TikTok video save, download TikTok promotional video, TikTok no watermark video, TikTok video download, download TikTok video, no watermark TikTok video, save TikTok video, TikTok video link resolution. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves extracting downloadable/playable video addresses from a TikTok video link.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/tiktok-video-download-url-v2?view=api&co-from=github-ecommerce-api)

Category: TikTok / Social Commerce · Data API

## Endpoint

MCP tool: `nexscope_tiktok_video_download_url_v2`

`POST https://api.nexscope.ai/tiktok/videoDownloadUrlV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/tiktok-video-download-url-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `url` | string | Yes | TikTok video URL, supports two formats: https://vt.tiktok.com/xxx short link or https://www.tiktok.com/@user/video/xxx full link. Max length 1000 |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/tiktok-video-download-url-v2.json request.json
python3 examples/python/run.py tiktok-video-download-url-v2 request.json --dry-run
node examples/javascript/run.mjs tiktok-video-download-url-v2 request.json --dry-run
```

### Published request example

```json
{
  "url": "https://www.tiktok.com/@zachking/video/6768504823336815877"
}
```

## Response

[Complete response definition](../../schemas/tiktok-video-download-url-v2.response.json) · [Response example](../../examples/responses/tiktok-video-download-url-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "noWatermarkDownloadUrl": "https://example.com/image.jpg",
    "downloadUrl": "https://example.com/image.jpg",
    "playUrl": "https://example.com/image.jpg",
    "coverUrl": "https://example.com/image.jpg",
    "dynamicCoverUrl": "https://example.com/image.jpg",
    "videoId": "example-id",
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
