# Patent Abstract Image Data API

Retrieves patent abstract images (drawings) from the Nexscope (Nexscope) patent database by patent ID or publication number. Trigger when the user mentions patent abstract drawings, patent diagrams, patent figures, patent images, abstract drawing retrieval, patent image lookup, patent abstract images, patent drawings, patent illustrations, Nexscope, abstract image lookup. Also trigger when the user needs to view the drawings or figures in patent documents, even without explicitly mentioning Nexscope.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-abstract-image-data-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-abstract-image-data-v2.json)

[Repository API reference](../../../../docs/data/patent-abstract-image-data-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-abstract-image-data-v2
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-abstract-image-data-v2
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-abstract-image-data-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/abstractImageDataV2`.
