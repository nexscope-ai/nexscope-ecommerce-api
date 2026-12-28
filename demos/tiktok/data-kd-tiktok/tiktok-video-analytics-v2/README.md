# Tiktok Video Analytics API

Search TikTok e-commerce trending promotional video leaderboards via Nexscope and query detailed data for specific videos. Supports viewing high-ranking/high-view/hot-selling promotional videos by region, currency, language, and date range, and using videoId to retrieve views, likes, comments, shares, revenue, GPM, and advertising metrics. Trigger when users mention TikTok video search, TikTok video ranking, TikTok viral video chart, TikTok video detail, video analytics, Nexscope video search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok trending promotional video leaderboards or detailed sales and engagement data for a specific TikTok video.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-video-analytics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-video-analytics-v2.json)

[Repository API reference](../../../../docs/data/tiktok-video-analytics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-kd-tiktok/tiktok-video-analytics-v2
node demos/clients/node/run.mjs demos/tiktok/data-kd-tiktok/tiktok-video-analytics-v2
java demos/clients/java/Run.java demos/tiktok/data-kd-tiktok/tiktok-video-analytics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/videoAnalyticsV2`.
