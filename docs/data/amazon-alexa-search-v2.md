# Amazon Alexa Search API

Initiate natural language Q&A through Amazon's storefront Alexa shopping assistant to get shopping guidance answers, recommended product groups, ASIN lists, and follow-up questions. Each call supports only 1 prompt; for follow-ups, the agent must summarize context and concatenate a new question for a new request. A url can be used to supplement Amazon page context. Trigger when the user mentions Amazon Alexa, Alexa shopping assistant, Amazon smart assistant, AI shopping guide, conversational product selection, natural language shopping, Amazon chat Q&A, Amazon Alexa shopping, conversational shopping, AI shopping assistant, follow-up questions, product recommendation conversation, context follow-ups. Even if the user does not explicitly mention "Alexa", if their need is to "ask for product recommendations on Amazon using natural language", this skill should also be triggered.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-alexa-search-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_alexa_search_v2`

`POST https://api.nexscope.ai/amazon/alexaSearchV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-alexa-search-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `prompts` | array | Yes | Conversation prompt array, supports only 1 entry. Each call accepts only 1 question. For follow-up questions, the agent must summarize key information from the previous response (recommended products, ASINs, key conclusions, etc.), concatenate it with the new question, and send it as a new prompts[0]. Each call is an independent new session and does not retain cross-call conversation history |  |
| `format` | string | No | Response format: markdown (default) returns a readable report; json returns a structured data array |  |
| `url` | string | No | Linked page URL, used to supplement the page context of Alexa's current response. Only pass this when the user provides a specific page (category page / search results page / product detail page, etc.); do not pass this parameter for the Amazon homepage (e.g. https://www.amazon.com/) |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-alexa-search-v2.json request.json
python3 examples/python/run.py amazon-alexa-search-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-alexa-search-v2 request.json --dry-run
```

### Published request example

```json
{
  "prompts": [
    "What are good phone cases for iPhone?"
  ],
  "format": "markdown"
}
```

## Response

[Complete response definition](../../schemas/amazon-alexa-search-v2.response.json) · [Response example](../../examples/responses/amazon-alexa-search-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "followUpQuestions": [],
        "products": [
          {
            "items": [
              {
                "asin": "B072MQ5BRX",
                "url": "https://www.amazon.com/dp/B072MQ5BRX"
              }
            ]
          }
        ]
      }
    ],
    "resultsNum": 1,
    "costTime": 1,
    "costToken": 1,
    "taskId": "example-id"
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
