# Amazon Alexa Search API

Initiate natural language Q&A through Amazon's storefront Alexa shopping assistant to get shopping guidance answers, recommended product groups, ASIN lists, and follow-up questions. Each call supports only 1 prompt; for follow-ups, the agent must summarize context and concatenate a new question for a new request. A url can be used to supplement Amazon page context. Trigger when the user mentions Amazon Alexa, Alexa shopping assistant, Amazon smart assistant, AI shopping guide, conversational product selection, natural language shopping, Amazon chat Q&A, Amazon Alexa shopping, conversational shopping, AI shopping assistant, follow-up questions, product recommendation conversation, context follow-ups. Even if the user does not explicitly mention "Alexa", if their need is to "ask for product recommendations on Amazon using natural language", this skill should also be triggered.

[Official API documentation](https://www.nexscope.ai/api-docs/amazon-alexa-search-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/amazon-alexa-search-v2.json)

[Repository API reference](../../../../docs/data/amazon-alexa-search-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/amazon/data-amazon-front-data/amazon-alexa-search-v2
node demos/clients/node/run.mjs demos/amazon/data-amazon-front-data/amazon-alexa-search-v2
java demos/clients/java/Run.java demos/amazon/data-amazon-front-data/amazon-alexa-search-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/amazon/alexaSearchV2`.
