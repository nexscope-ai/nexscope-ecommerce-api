# Patent Fulltext Images API

Retrieve fulltext images (drawings, diagrams, charts) from patent documents by patent ID or publication number. Triggered when users ask about patent images, patent drawings, patent diagrams, patent illustrations, fulltext drawings, patent charts, patent technical drawings, or want to view/download embedded images in patent documents, patent fulltext drawings, patent diagrams, technical drawings, patent images, or Nexscope. Even if the user does not explicitly mention "fulltext drawings," this skill should be triggered whenever their need involves obtaining visual content (drawings, diagrams, charts) from specific patents.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-fulltext-images-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-fulltext-images-v2.json)

[Repository API reference](../../../../docs/data/patent-fulltext-images-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-fulltext-images-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-fulltext-images-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-fulltext-images-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/fulltextImagesV2`.
