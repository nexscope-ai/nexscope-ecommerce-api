# Patent Title Abstract Translation API

Retrieve translated patent titles and abstracts from the Nexscope (Nexscope) patent database. Triggered when users request patent abstract translation, patent title translation, translated patent abstracts, patent content in other languages, patent abstracts in Chinese/English/Japanese, or need to look up abstracts and titles of specific patents by patent ID or publication number, patent abstract translation, patent title translation, Nexscope, patent translation, or abstract lookup. Also triggered when users mention Nexscope, Nexscope, or patent abstract queries, even if "translation" is not explicitly mentioned.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-title-abstract-translation-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-title-abstract-translation-v2.json)

[Repository API reference](../../../../docs/data/patent-title-abstract-translation-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-title-abstract-translation-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-title-abstract-translation-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-title-abstract-translation-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/titleAbstractTranslationV2`.
