# Tiktok Seller Detail API

Query TikTok Shop store (seller) details, retrieving a complete store profile by sellerId with total sales, multi-period (1d/7d/30d/90d) sales and GMV, followers, rating, review count, positive feedback rate, delivery rate, response rate, in-store product count, promoting creator count, promotional video count, livestream count, price range, product categories, and estimated listing time. Trigger when users mention TikTok store detail, TikTok seller detail, TikTok store analysis, TikTok store data, TikTok store profile, TikTok Shop store detail, TikTok seller detail, Nexscope store profile. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves querying the full detail/profile of a specific TikTok Shop store (with a known sellerId).

[Official API documentation](https://www.nexscope.ai/api-docs/tiktok-seller-detail-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/tiktok-seller-detail-v2.json)

[Repository API reference](../../../../docs/data/tiktok-seller-detail-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/tiktok/data-et-tiktok/tiktok-seller-detail-v2
node demos/clients/node/run.mjs demos/tiktok/data-et-tiktok/tiktok-seller-detail-v2
java demos/clients/java/Run.java demos/tiktok/data-et-tiktok/tiktok-seller-detail-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/tiktok/sellerDetailV2`.
