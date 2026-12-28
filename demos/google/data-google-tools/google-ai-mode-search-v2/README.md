# Google AI Mode Search API

AI Overview (AI Mode) scraping via Google Search. Returns AI-summarized key points for a single keyword, ideal for deep research, technical Q&A, long-tail product selection, and cross-border consumer preference analysis using the latest web information. Single-round only; follow-ups require the agent to summarize context and issue a new request. Triggered by: Google AI, AI Overview, AI Mode, Google AI search, AI search, deep research, consumer preference analysis, web summary, long-tail product research, cross-border market insights.

[Official API documentation](https://www.nexscope.ai/api-docs/google-ai-mode-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/google-ai-mode-search-v2.json)

[Repository API reference](../../../../docs/data/google-ai-mode-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/google/data-google-tools/google-ai-mode-search-v2
node demos/clients/node/run.mjs demos/google/data-google-tools/google-ai-mode-search-v2
java demos/clients/java/Run.java demos/google/data-google-tools/google-ai-mode-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/google/aiModeSearchV2`.
