# Amazon Keyword Share Of Voice API

Nexscope keyword Share of Voice analysis, returning brand visibility share across the first 3 pages of Amazon search results (organic/ad/combined), 30-day exact search volume, median PPC bid, and TOP3 ASIN click and conversion data, covering 10 marketplaces. Trigger when the user mentions brand market share, brand voice share, search result brand distribution, Share of Voice, SOV analysis, brand competitive landscape, ad slot share, organic ranking brand share, PPC bid analysis, brand monopoly analysis, keyword share of voice, brand visibility, organic vs sponsored share, brand dominance, PPC bid analysis, search result brand distribution, competitive landscape, weighted SOV, top ASIN clicks conversions. Even if the user does not explicitly mention "Share of Voice" or "SOV", if their need involves analyzing brand market share or competitive landscape in Amazon keyword search results, this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-keyword-share-of-voice-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-keyword-share-of-voice-v2.json)

[Repository API reference](../../../../docs/data/amazon-keyword-share-of-voice-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-js/amazon-keyword-share-of-voice-v2
node demos/clients/node/run.mjs demos/amazon/data-js/amazon-keyword-share-of-voice-v2
java demos/clients/java/Run.java demos/amazon/data-js/amazon-keyword-share-of-voice-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/keywordShareOfVoiceV2`.
