# Tiktok Video Search API

Search and analyze TikTok video data, filter videos by region, creator, product, category, views, duration, publish time, selling/ad/AI video flags, and return views, likes, comments, shares, favorites, video sales and GMV metrics across 16 TikTok Shop sites. Trigger when users mention TikTok video search, TikTok video list, TikTok promotional videos, TikTok video data, TikTok video views, TikTok video sales, TikTok video analytics, Nexscope video, TikTok video search, TikTok video list, TikTok video analytics, TikTok promotional videos, TikTok video views, TikTok video engagement. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching or analyzing TikTok video performance metrics by criteria.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-video-search-v2-insights?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-video-search-v2-insights.json)

[Repository API reference](../../../../docs/data/tiktok-video-search-v2-insights.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-et-tiktok/tiktok-video-search-v2-insights
node demos/clients/node/run.mjs demos/tiktok/data-et-tiktok/tiktok-video-search-v2-insights
java demos/clients/java/Run.java demos/tiktok/data-et-tiktok/tiktok-video-search-v2-insights
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/videoSearchV2Insights`.
