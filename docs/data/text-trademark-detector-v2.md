# Text Trademark Detector API

Text trademark detection and infringement risk analysis for e-commerce product listings. Trigger when users mention trademark detection, trademark risk check, brand infringement screening, product title trademark scan, text trademark search, listing compliance check, intellectual property risk assessment, text trademark detection, trademark infringement, brand infringement screening, listing compliance, intellectual property risk, Nexscope. Even if the user does not explicitly say "trademark", trigger this skill whenever their need involves checking whether product text (titles, descriptions, bullet points) contains potentially infringing trademarks.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/text-trademark-detector-v2?view=api&co-from=github-ecommerce-api)

Category: Patent & IP Risk · Data API

## Endpoint

MCP tool: `nexscope_text_trademark_detector_v2`

`POST https://api.nexscope.ai/tools/textTrademarkDetectorV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/text-trademark-detector-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `productTitle` | string | Yes | Product title, used for trademark detection, maximum 1000 characters | {"maxLength": 1000, "minLength": 1} |
| `regions` | string | No | Country/region codes, separate multiples with commas. support `US`, `EM`, `GB`, `DE`, `FR`, `IT`, `ES`, `AU`, `CA`, `MX`, `JP`, `CN`, `WO`, `TR`, `BX` | {"maxLength": 1000} |
| `limit` | integer | Yes | Limit on the number of returned results, maximum 500 | {"maximum": 500} |
| `productText` | string | No | Other text information about the product, such as five-point description or product description, maximum 1000 characters | {"maxLength": 1000} |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/text-trademark-detector-v2.json request.json
python3 examples/python/run.py text-trademark-detector-v2 request.json --dry-run
node examples/javascript/run.mjs text-trademark-detector-v2 request.json --dry-run
```

### Published request example

```json
{
  "limit": 10,
  "productText": "Protective magnetic phone case with shockproof corners.",
  "regions": "US",
  "productTitle": "MagSafe Phone Case for iPhone"
}
```

## Response

[Complete response definition](../../schemas/text-trademark-detector-v2.response.json) · [Response example](../../examples/responses/text-trademark-detector-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "total": 1,
    "data": [
      {
        "region": "US",
        "score": 1,
        "highestModeScore": 1,
        "isFamous": false,
        "isAmazonBrand": false,
        "isActiveHolder": false,
        "isCompatibility": false,
        "isCommonSense": false,
        "niceClass": [],
        "originalTextMatches": []
      }
    ],
    "detectId": "example-id",
    "columns": [],
    "blacklistTrademarks": [
      {
        "region": "US"
      }
    ],
    "whitelistTrademarks": [
      {
        "region": "US"
      }
    ],
    "costToken": 1
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
