# Tiktok Shop Analytics API

Search TikTok e-commerce store leaderboards via Nexscope and query detailed information for specific stores. Supports viewing high-ranking, high-sales TikTok Shop stores by region, currency, language, and date range, and using shopId to retrieve revenue, sales volume, on-sale product count, self-operated/affiliate/shopping mall channel revenue, and creator collaboration count. Trigger when users mention TikTok store ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok Shop store ranking, Nexscope store search, Nexscope store ranking, TikTok store detail, TikTok shop profile, store revenue, store sales, TikTok shop ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok shop detail, TikTok store detail, Nexscope shop search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok store leaderboards or detailed data for a specific TikTok store.

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-shop-analytics-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-shop-analytics-v2.json)

[Repository API reference](../../../../docs/data/tiktok-shop-analytics-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-kd-tiktok/tiktok-shop-analytics-v2
node demos/clients/node/run.mjs demos/tiktok/data-kd-tiktok/tiktok-shop-analytics-v2
java demos/clients/java/Run.java demos/tiktok/data-kd-tiktok/tiktok-shop-analytics-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/shopAnalyticsV2`.
