# Patent Description Data Translation API

Retrieve translated patent description (specification) text from Nexscope. Triggered when users request patent specification translation, patent full text in other languages, translated patent full text, or want to view patent specifications in Chinese, English, or Japanese, patent specification translation, patent description translation, Nexscope, or patent translation. Also triggered when users provide a patent ID or publication number and request specification/description content in another language, or mention "patent specification translation," "description translation," "translated full text," or similar intent.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-description-data-translation-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-description-data-translation-v2.json)

[Repository API reference](../../../../docs/data/patent-description-data-translation-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-description-data-translation-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-description-data-translation-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-description-data-translation-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/descriptionDataTranslationV2`.
