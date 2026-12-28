# Nexscope Patent Image Search API

Perform visual similarity search for design patents using an image URL, with filtering by country, legal status, date ranges, Locarno classification, and assignee. Supports design patents (type D) and utility model patents (type U). Triggered when users mention patent image search, design patent search, search patent by image, visual patent lookup, patent similarity detection, patent image matching, or design patent infringement check. Even if the user does not explicitly mention "patent image," this skill should be triggered whenever the need involves searching for similar design patents through an image. For utility model patents, use patentType U and model 3 or 4 through this API.

[Official API documentation](https://www.nexscope.ai/api-docs/patent-image-search?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/patent-image-search.json)

[Repository API reference](../../../../docs/data/patent-image-search.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/cross-platform/data-zy-patent/patent-image-search
node demos/clients/node/run.mjs demos/cross-platform/data-zy-patent/patent-image-search
java demos/clients/java/Run.java demos/cross-platform/data-zy-patent/patent-image-search
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/patent/imageSearch`.
