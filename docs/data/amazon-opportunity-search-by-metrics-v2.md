# Amazon Opportunity Search By Metrics API

Amazon reverse product selection: filter Amazon niches and keywords by 30+ business dimensions (market size & growth, price tiers & share, competition density & top concentration, demographics such as age/gender/income, review highlights & pain points) from a metrics pool aggregated from historical business insight reports. Trigger when users mention reverse product selection, metrics filtering, niche reverse lookup, blue ocean niche discovery, low-competition niche, newcomer-friendly niche, brand-fragmented market, pain-point entry, feature reverse lookup, pricing tier opportunity, demographic-based selection, or similar terms. Even if the user does not explicitly say "reverse product selection," trigger this skill whenever the request involves filtering Amazon niches that match specific business criteria.

[All APIs](../../README.md#complete-api-catalog) · [Official documentation](https://www.nexscope.ai/api-docs/amazon-opportunity-search-by-metrics-v2?view=api&co-from=github-ecommerce-api)

Category: Amazon Marketplace Intelligence · Data API

## Endpoint

MCP tool: `nexscope_amazon_opportunity_search_by_metrics_v2`

`POST https://api.nexscope.ai/amazon/opportunitySearchByMetricsV2`

Send `Authorization: Bearer YOUR_API_KEY` and `Content-Type: application/json`.

## Request parameters

[Complete request definition](../../schemas/amazon-opportunity-search-by-metrics-v2.request.json)

| Name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| `amazonDomain` | string | No | Amazon site code (closed enum), currently only supports US. Defaults to US only if not specified |  |
| `limit` | integer | No | Maximum number of results to return (1-200), default 25. No page parameter; returns the most recent N records sorted by collection time descending |  |
| `keyword` | string | No | Search keyword text fragment (LIKE fuzzy match) |  |
| `nicheName` | string | No | Normalized niche name fragment (LIKE, snake_case lowercase), suitable for niche time-series comparison |  |
| `nicheRevenue360dMinUsdAtLeastGte` | number | No | Minimum 360-day market revenue lower bound (USD) |  |
| `nicheRevenue360dMinUsdAtLeastLte` | number | No | Maximum 360-day market revenue lower bound (USD) |  |
| `nicheRevenue360dMaxUsdAtLeastGte` | number | No | Minimum 360-day market revenue upper bound (USD) |  |
| `nicheRevenue360dMaxUsdAtLeastLte` | number | No | Maximum 360-day market revenue upper bound (USD) |  |
| `nichePeakSearchVolumeAtLeastGte` | integer | No | Peak monthly search volume minimum (non-negative integer) |  |
| `nichePeakSearchVolumeAtLeastLte` | integer | No | Peak monthly search volume maximum (non-negative integer) |  |
| `nicheSearchVolumeYoyChangePctAtLeastGte` | number | No | Search volume YoY change rate minimum (%, signed) |  |
| `nicheSearchVolumeYoyChangePctAtLeastLte` | number | No | Search volume YoY change rate maximum (%, signed) |  |
| `nichePeakMonthGte` | integer | No | Search peak month minimum (1-12) |  |
| `nichePeakMonthLte` | integer | No | Search peak month maximum (1-12) |  |
| `nicheBrandCountGte` | integer | No | Active brand count minimum |  |
| `nicheBrandCountLte` | integer | No | Active brand count maximum |  |
| `nicheBrandCountYoyChangePctAtLeastGte` | number | No | Brand count YoY change rate minimum (%, signed) |  |
| `nicheBrandCountYoyChangePctAtLeastLte` | number | No | Brand count YoY change rate maximum (%, signed) |  |
| `nicheTop5ProductClickSharePctAtLeastGte` | number | No | Top 5 product click share minimum (0-100) |  |
| `nicheTop5ProductClickSharePctAtLeastLte` | number | No | Top 5 product click share maximum (0-100) |  |
| `featureTop5BrandSharePctAtLeastGte` | number | No | Top 5 brand combined share minimum (0-100) |  |
| `featureTop5BrandSharePctAtLeastLte` | number | No | Top 5 brand combined share maximum (0-100) |  |
| `featureTopBrandsContains` | string | No | Top 3 brand name fragment (original text LIKE, case-sensitive) |  |
| `priceMinUsdGte` | number | No | Niche minimum product price lower bound (USD) |  |
| `priceMinUsdLte` | number | No | Niche minimum product price upper bound (USD) |  |
| `priceMaxUsdGte` | number | No | Niche maximum product price lower bound (USD) |  |
| `priceMaxUsdLte` | number | No | Niche maximum product price upper bound (USD) |  |
| `priceSweetSpotMinUsdGte` | number | No | Sweet spot lower bound minimum (USD) |  |
| `priceSweetSpotMinUsdLte` | number | No | Sweet spot lower bound maximum (USD) |  |
| `priceSweetSpotMaxUsdGte` | number | No | Sweet spot upper bound minimum (USD) |  |
| `priceSweetSpotMaxUsdLte` | number | No | Sweet spot upper bound maximum (USD) |  |
| `priceEntryClickSharePctAtLeastGte` | number | No | Entry tier click share minimum (0-100) |  |
| `priceEntryClickSharePctAtLeastLte` | number | No | Entry tier click share maximum (0-100) |  |
| `priceMidClickSharePctAtLeastGte` | number | No | Mid tier click share minimum (0-100) |  |
| `priceMidClickSharePctAtLeastLte` | number | No | Mid tier click share maximum (0-100) |  |
| `priceHighClickSharePctAtLeastGte` | number | No | High tier click share minimum (0-100) |  |
| `priceHighClickSharePctAtLeastLte` | number | No | High tier click share maximum (0-100) |  |
| `demoPrimaryAgeMinGte` | integer | No | Primary audience age lower bound minimum (0-120 years) |  |
| `demoPrimaryAgeMinLte` | integer | No | Primary audience age lower bound maximum (0-120 years) |  |
| `demoPrimaryAgeMaxGte` | integer | No | Primary audience age upper bound minimum (0-120 years) |  |
| `demoPrimaryAgeMaxLte` | integer | No | Primary audience age upper bound maximum (0-120 years) |  |
| `demoGenderDominant` | string | No | Dominant gender (closed enum): female / male / mixed / unspecified |  |
| `demoPrimaryIncomeTier` | string | No | Income tier (closed enum): low / middle_low / middle / middle_upper / upper_middle / high |  |
| `demoLifeStageTagsContains` | string | No | Life stage tag fragment (snake_case, LIKE): parent, student, retiree, athlete, etc. |  |
| `featureNewAvgReviewCountAtLeastGte` | integer | No | New product average review count minimum (non-negative integer) |  |
| `featureNewAvgReviewCountAtLeastLte` | integer | No | New product average review count maximum (non-negative integer) |  |
| `featureEstablishedAvgReviewCountAtLeastGte` | integer | No | Established product average review count minimum (non-negative integer) |  |
| `featureEstablishedAvgReviewCountAtLeastLte` | integer | No | Established product average review count maximum (non-negative integer) |  |
| `featureEmergingTrendTagsContains` | string | No | Emerging trend feature tag fragment (snake_case, LIKE): cordless, portable, smart, etc. |  |
| `featureUncommonFeatureTagsContains` | string | No | Rare differentiation feature tag fragment (snake_case, LIKE): hema_free, medical_grade_silicone, etc. |  |
| `searchTopCategory1Label` | string | No | Search traffic top category 1 label fragment (snake_case, LIKE): core_product_terms, set_kit_configurations, etc. |  |
| `reviewPositiveTop1Topic` | string | No | Positive review #1 topic fragment (snake_case, LIKE): comfort, quality_overall_generic, etc. |  |
| `reviewPositiveTop1PctAtLeastGte` | number | No | Positive review #1 topic share minimum (0-100, share among positive reviews) |  |
| `reviewPositiveTop1PctAtLeastLte` | number | No | Positive review #1 topic share maximum (0-100) |  |
| `reviewNegativeTop1Topic` | string | No | Negative review #1 topic fragment (snake_case, LIKE): size, quality, durability, etc. |  |
| `reviewNegativeTop1PctAtLeastGte` | number | No | Negative review #1 topic share minimum (0-100, share among negative reviews) |  |
| `reviewNegativeTop1PctAtLeastLte` | number | No | Negative review #1 topic share maximum (0-100) |  |
| `reviewNegativeTop2Topic` | string | No | Negative review #2 topic fragment (snake_case, LIKE) |  |
| `reviewStrategicInsightTagsContains` | string | No | Review strategic insight tag fragment (snake_case, LIKE): sizing_clarity, material_transparency, etc. |  |

## Call this API

Replace illustrative values and review the payload before submitting. Running without `--dry-run` may consume credits or change account data.

```bash
cp payloads/amazon-opportunity-search-by-metrics-v2.json request.json
python3 examples/python/run.py amazon-opportunity-search-by-metrics-v2 request.json --dry-run
node examples/javascript/run.mjs amazon-opportunity-search-by-metrics-v2 request.json --dry-run
```

### Published request example

```json
{
  "keyword": "phone case",
  "limit": 10,
  "amazonDomain": "US"
}
```

## Response

[Complete response definition](../../schemas/amazon-opportunity-search-by-metrics-v2.response.json) · [Response example](../../examples/responses/amazon-opportunity-search-by-metrics-v2.json)

Check the outer `code` for success before using `data`. Check the task status and any item-level errors before taking further action. Keep the request trace when reporting errors.

```json
{
  "data": {
    "data": [
      {
        "keyword": "phone case",
        "nicheRevenue360dMinUsdAtLeast": 1,
        "nicheRevenue360dMaxUsdAtLeast": 1,
        "nichePeakSearchVolumeAtLeast": 1,
        "nichePeakMonth": 1,
        "nicheSearchVolumeYoyChangePctAtLeast": 1,
        "nicheBrandCount": 1,
        "nicheBrandCountYoyChangePctAtLeast": 1,
        "nicheTop5ProductClickSharePctAtLeast": 1,
        "featureTop5BrandSharePctAtLeast": 1,
        "featureTopBrands": [],
        "priceMinUsd": 1,
        "priceMaxUsd": 1,
        "priceSweetSpotMinUsd": 1,
        "priceSweetSpotMaxUsd": 1,
        "priceEntryClickSharePctAtLeast": 1,
        "priceMidClickSharePctAtLeast": 1,
        "priceHighClickSharePctAtLeast": 1,
        "demoPrimaryAgeMin": 1,
        "demoPrimaryAgeMax": 1,
        "demoLifeStageTags": [],
        "featureNewAvgReviewCountAtLeast": 1,
        "featureEstablishedAvgReviewCountAtLeast": 1,
        "featureEmergingTrendTags": [],
        "featureUncommonFeatureTags": [],
        "reviewPositiveTop1PctAtLeast": 1,
        "reviewNegativeTop1PctAtLeast": 1,
        "reviewStrategicInsightTags": []
      }
    ]
  },
  "code": 0,
  "msg": null,
  "ts": "0",
  "time": "2026-01-01 00:00:00",
  "cost": "-1",
  "traceId": null
}
```
