# Tiktok Creator Analytics API

Search TikTok e-commerce creator leaderboards via Nexscope and query detailed profiles for specific creators. Supports viewing top-performing influencer-sellers by region, currency, language, and date range, and using creatorId to retrieve follower count, video/live revenue and GPM, contact information, and associated shops. Trigger when users mention TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, TikTok creator profile, creator homepage data, creator contact info, TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, creator analytics, Nexscope creator search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok creator leaderboards or detailed sales performance data for a specific TikTok creator.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-creator-analytics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-creator-analytics-v2.json)

[Repository API reference](../../../../docs/data/tiktok-creator-analytics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-kd-tiktok/tiktok-creator-analytics-v2
node demos/clients/node/run.mjs demos/tiktok/data-kd-tiktok/tiktok-creator-analytics-v2
java demos/clients/java/Run.java demos/tiktok/data-kd-tiktok/tiktok-creator-analytics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/creatorAnalyticsV2`.
