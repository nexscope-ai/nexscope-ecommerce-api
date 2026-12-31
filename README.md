# Nexscope Ecommerce API

Connect ecommerce workflows to marketplace data, product research, and AI image and video creation through Nexscope APIs.

<p align="center">
  <a href="https://www.nexscope.ai/?co-from=github-ecommerce-api&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=nexscope-ecommerce-api&amp;utm_content=official_website_button"><img src="./.github/visit-nexscope.svg" width="232" height="48" alt="Visit Nexscope.ai"></a>
</p>

**Repository snapshot: 451 APIs · 398 Data APIs · 53 Creative APIs · 28 categories**

[Get an API key](https://www.nexscope.ai/seller/api-access?co-from=github-ecommerce-api) · [Official API docs](https://www.nexscope.ai/api-docs?co-from=github-ecommerce-api) · [Complete catalog](#complete-api-catalog) · [Integration guide](docs/calling-apis.md)

This repository includes the documented API snapshots listed below, with request/response definitions, editable request samples, and cURL, JavaScript, and Python clients. Use it to connect marketplace research, sourcing, keyword analysis, product imagery, and video creation to your application.

For a linkable walkthrough for one API, open the [per-API integration demo directory](demos/README.md). It provides Python, Node.js, and Java preview commands. Demos reuse this repository's reviewed catalog and payloads where available; newly published APIs use the current API Docs contract. The demos and the catalog have different snapshot dates and coverage counts.

For website API detail pages, link to the stable path `demos/{platform}/{category}/{slug}/README.md` on the `main` branch. For example: [Amazon Alexa Search demo](demos/amazon/data-amazon-front-data/amazon-alexa-search-v2/README.md).

The counts above describe the files included in this repository, not the complete live Nexscope catalog. [Explore MCP tools →](https://www.nexscope.ai/mcp?co-from=github-ecommerce-api&utm_source=github&utm_medium=referral&utm_campaign=github_mcp_launch&utm_content=nexscope-ecommerce-api_readme_mcp) · [View API docs →](https://www.nexscope.ai/api-docs?co-from=github-ecommerce-api&utm_source=github&utm_medium=referral&utm_campaign=github_mcp_launch&utm_content=nexscope-ecommerce-api_readme_api)

## Quick start

### 1. Get and configure your API key

Open [API Access](https://www.nexscope.ai/seller/api-access?co-from=github-ecommerce-api), sign in, and create or copy your user API key. Send it in the `Authorization` header as a bearer token.

Creative API access requires an active subscription. Trial credits do not enable Creative API key access. Review your account access and [current plans](https://www.nexscope.ai/pricing?co-from=github-ecommerce-api) before submitting generation requests.

Keep the key on your server. Do not commit it or expose it in a browser application. In Bash or Zsh, enter it without displaying it or putting its value into shell history:

```bash
printf 'Nexscope API key: '
read -r -s NEXSCOPE_API_KEY
printf '\n'
export NEXSCOPE_API_KEY
```

All API Keys of one user share an entitlement-dependent request-rate allowance in any rolling 1-second window. A Skill operation may send multiple public API requests. Follow `Retry-After` on HTTP 429 / outer code `13012`; outer code `13013` is a separate concurrent-request limit. See the [request-rate and retry guidance](docs/calling-apis.md#api-key-request-rate) before automating calls.

All run requests use:

```http
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

### 2. Make your first Data API request

This example calls [Amazon Search API](docs/data/amazon-search-v2.md) for `phone case` results. It sends a real API request when you execute it with your key.

```bash
curl --silent --show-error --fail-with-body --max-time 120 \
  -X POST 'https://api.nexscope.ai/amazon/searchV3' \
  -H "Authorization: Bearer $NEXSCOPE_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"keyword":"phone case","page":1}'
```

Response shapes vary by API; follow its current official reference. For [Amazon Product Detail](docs/data/amazon-product-detail-v2.md#response), check `code === 0` and read business fields from `data` (for example, `data.products` and `data.total`); `data` may be null. The Amazon Search fixture below uses the current documented Nexscope response envelope. [Documented response fixture](examples/responses/amazon-search-v2.json).

### 3. Use JavaScript, Python, or reusable cURL commands

Clone this repository and run commands from its root. The examples require Node.js 22+, Python 3.10+, or cURL 7.76+; the cURL helper also uses Python 3.10+ to look up and check the request. JavaScript and Python use only standard libraries.

```bash
git clone https://github.com/nexscope-ai/nexscope-ecommerce-api.git
cd nexscope-ecommerce-api

# Choose ONE client to submit a request:
node examples/javascript/run.mjs amazon-search-v2 payloads/amazon-search-v2.json
# Alternatively:
python3 examples/python/run.py amazon-search-v2 payloads/amazon-search-v2.json
# Alternatively:
bash examples/curl/run.sh amazon-search-v2 payloads/amazon-search-v2.json
```

Each command above independently submits a request. To inspect the method, endpoint, and JSON without sending or using credits:

```bash
python3 examples/python/run.py amazon-search-v2 payloads/amazon-search-v2.json --dry-run
node examples/javascript/run.mjs amazon-search-v2 payloads/amazon-search-v2.json --dry-run
```

[JavaScript source](examples/javascript/run.mjs) · [Python source](examples/python/run.py) · [cURL source](examples/curl/run.sh)

### 4. Call a Creative API and retrieve its result

All 53 Creative APIs in this snapshot use asynchronous tasks. This example uses [Background Remover API](docs/creative/background-remover.md).

Create a request with **your real, publicly accessible image URL**. The input image must meet the API's documented limits, including 385–8192 pixels on both dimensions and a maximum size of 20 MB.

```bash
cp payloads/background-remover.json creative-request.json
# Edit creative-request.json: replace the example.com image URL with your asset URL.
# subType: 1 = general, 2 = portrait, 3 = product, 9 = apparel, 12 = hair, 13 = face.

python3 examples/python/run.py background-remover creative-request.json > creative-task.json
cat creative-task.json
```

The submission returns a receipt resembling this **illustrative documentation sample**:

```json
{
  "taskId": "6b3f1c61-1b7d-4a59-8a7d-3b23e4b0c9e2",
  "status": "PENDING",
  "message": "The task has been created. Use taskId to query the result."
}
```

Use the task ID returned by **your own request** to query the result; do not rerun the POST to check progress:

```bash
TASK_ID=$(python3 -c 'import json; print(json.load(open("creative-task.json"))["taskId"])')
python3 examples/python/run.py background-remover --task "$TASK_ID"
# Alternatively: node examples/javascript/run.mjs background-remover --task "$TASK_ID"
# Alternatively: bash examples/curl/run.sh background-remover --task "$TASK_ID"
```

The query endpoint is:

```http
GET https://api.nexscope.ai/creative/backgroundRemover/tasks/{taskId}
Authorization: Bearer YOUR_API_KEY
```

- `PENDING` or `RUNNING`: the task is not complete. Query the same task later; a 5-second starting interval is an application recommendation, not an API rate-limit guarantee.
- `SUCCESS`: inspect the returned payload for generated outputs and the actual credits charged.
- `FAILED` or `TIMEOUT`: stop polling and inspect the error. A new submission is a separate request.

The included clients perform one submission or one status check per command. They do not automatically resubmit or poll indefinitely. See [asynchronous integration details](docs/calling-apis.md#asynchronous-creative-apis).

### 5. Switch to any API in the catalog

Open its documentation below, copy `payloads/<slug>.json` into your own request file, and replace illustrative inputs. Pass the slug and your file to the same client:

```bash
cp payloads/seedance-2-5-video-generation.json request.json
# Edit request.json with your real reference image and desired prompt.
python3 examples/python/run.py seedance-2-5-video-generation request.json
```

Parameter names, media requirements, conditional fields, and response shapes vary by API. The clients reject reserved example-domain asset URLs; you must also review sample product IDs, search terms, and other values for your intended use.

## Errors and response handling

| HTTP status | What to do |
|---|---|
| 200 | Follow the current response contract; when `code` is present, only `0` indicates business success or acceptance. For asynchronous work, also inspect the documented task status. |
| 400 | Check required fields, types, allowed values, conditional inputs, and media constraints. |
| 401 | Check the bearer header and API key. |
| 403 | Check account permissions, API access, and subscription requirements. |
| 429 | Respect `Retry-After` when present and back off. |
| 5xx | Inspect the service error. Before resubmitting a generation request, check whether a task was created. |

The helpers surface non-2xx responses and print the returned JSON. They do not currently reject nonzero platform `code` values; application code must perform that check when the endpoint uses the platform envelope. The Python and JavaScript helpers also exit with an error for `FAILED` or `TIMEOUT` task states; cURL reports HTTP status only. Do not blindly retry POST requests: the documentation does not establish an idempotency guarantee.

## Repository contents

| Path | Contents |
|---|---|
| [docs/data/](docs/data/) | 399 Data API references |
| [docs/creative/](docs/creative/) | 53 Creative API references |
| [catalog/apis.json](catalog/apis.json) | Complete inventory, categories, links, endpoints, and definition formats |
| [schemas/](schemas/) | 451 request and 451 response definitions |
| [payloads/](payloads/) | 451 published request samples |
| [examples/responses/](examples/responses/) | 451 published response fixtures |
| [examples/](examples/) | cURL, JavaScript, and Python clients for every catalog entry |
| [docs/calling-apis.md](docs/calling-apis.md) | Authentication, tasks, media, and MCP guidance |

## Complete API catalog

This catalog retains the original 225 entries and adds 11 WooCommerce production APIs (2026-10-29). It also adds two SIF production APIs (2026-11-02, reflecting the 2026-10-31 source contract). Other entries keep their documented snapshot dates. Each entry links to its definitions, sample payload and official reference.

### Data APIs — 237

#### Amazon Marketplace Intelligence (25)

| API | Purpose |
|---|---|
| [Amazon Asin Traffic Summary API](docs/data/amazon-asin-traffic-summary-v2.md) | Use Nexscope (Search Intelligence Framework) data to analyze ASIN traffic source composition and exposure distribution, covering current period/previous period/newly entered/exited period comparisons. Trigger when the user mentions ASIN traffic sources, traffic structure analysis, organic traffic vs paid traffic share, exposure score breakdown, period comparison, new/exited traffic keywords, competitor traffic analysis, SP ad keyword count, brand ad exposure, Amazon's Choice exposure, editorial recommendation exposure, Top Rated exposure, video ad exposure, organic search exposure ratio, PPC traffic sources, promotional deal traffic sources, recommendation slot structure breakdown, ASIN traffic analysis, traffic sources, organic traffic share, ad traffic share, exposure analysis, traffic structure, period-over-period comparison, keyword churn, Nexscope. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing an ASIN's traffic sources, exposure channel distribution, cross-period comparison, or competitor traffic structure comparison, this skill should also be triggered. |
| [Amazon Broad Product Search API](docs/data/amazon-broad-product-search-v2.md) | Use Nexscope data to search and filter Amazon products, supporting multi-dimensional criteria including price, monthly sales, BSR ranking, gross margin, ratings, fulfillment method, badges, seller origin, and more across multiple Amazon marketplaces. Trigger when the user mentions Amazon product selection research, product filtering, sales filtering, product discovery, BSR analysis, niche product discovery, competitor analysis, market opportunity assessment, product-level market size estimation, gross margin screening, Nexscope product selection, Amazon product selection, sales filtering, BSR analysis, profit screening, market analysis, product selection tool. Even if the user does not explicitly mention "Nexscope", if their need involves filtering and analyzing Amazon product-level data for product selection, this skill should also be triggered. |
| [Amazon Category Lookup API](docs/data/amazon-category-lookup-v2.md) | Browse Amazon category nodes or search category metadata by name. |
| [Amazon Competitor Lookup API](docs/data/amazon-competitor-lookup-v2.md) | Use Nexscope data to find and analyze competitors on Amazon, covering 12 marketplaces, with product metrics including sales, BSR, pricing, ratings, and growth trends. Trigger when the user mentions competitor lookup, competitor analysis, ASIN reverse lookup, competitive product research, finding similar products, market competitor discovery, product benchmarking, competitor sales estimation, analyzing competitor listings, competitor analysis, ASIN reverse lookup, competitor sales, competitor research, Nexscope, market competitor discovery, competitor trends. Even if the user does not explicitly mention "Nexscope" or "competitor lookup", if their need involves discovering and analyzing Amazon competitors by ASIN, keyword, seller name, brand, or category, this skill should also be triggered. |
| [Amazon Market Product Detail API](docs/data/amazon-market-product-detail-v2.md) | Query Amazon product detail and historical trends by ASIN using Nexscope data, covering 14 marketplaces. Trigger when the user mentions Nexscope product detail, ASIN detail query, sales trends, price curves, price history, BSR ranking history, BSR trends, profit analysis, FBA fee analysis, gross margin, product trend analysis, daily/monthly sales, revenue trends, Deal promotion history, product detail, sales trend, price history, BSR ranking, profit analysis, FBA fees. Even if the user does not explicitly mention "Nexscope", if their need involves querying Amazon product detail or historical trend data by ASIN, this skill should also be triggered. |
| [Amazon Market Product Search API](docs/data/amazon-market-product-search-v2.md) | Multi-dimensional Amazon product search and filtering based on Nexscope data, covering 14 marketplaces, with support for historical monthly snapshot lookback. Trigger when the user mentions Nexscope product search, Amazon product filtering, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot review, product search, monthly sales/revenue, ABA keyword product discovery, price range filtering, new product discovery, multi-condition combined filtering, product search, competitor research, category analysis, brand bestsellers, seller analysis, seasonal products, historical snapshot. Even if the user does not explicitly mention "Nexscope", if their need involves Amazon product search, filtering, comparison, or product exploration by category/brand/seller dimensions, this skill should also be triggered. |
| [Amazon Market Research API](docs/data/amazon-market-research-v2.md) | Use Nexscope market list capability to filter Amazon niche markets by category dimensions, supporting market size, competition, top concentration, seller structure, new product share, price/rating/margin ranges, and many other criteria for discovering viable markets and evaluating product selection directions. Trigger when the user mentions Amazon market research, niche category research, market opportunity screening, market concentration analysis, new product opportunities, market selection, Nexscope market research, category market research. Even if the user does not explicitly mention "Nexscope", if the need is to screen and evaluate Amazon markets by category dimensions, this skill should also be triggered. |
| [Amazon Market Statistics API](docs/data/amazon-market-statistics-v2.md) | Use Nexscope market statistics capability to output a market statistics dashboard by category node, including top listing average rating, average price, BSR, sales, seller count, and new product related metrics, suitable for quickly assessing the market quality and competitive landscape of a category. Trigger when the user mentions category market statistics, market selection dashboard, market fundamentals assessment, node market quality, top product statistics, Nexscope market statistics, category statistics. Even if the user does not explicitly mention "Nexscope", if the need is to view aggregated statistical results by category node, this skill should also be triggered. |
| [Amazon Niche Info API](docs/data/amazon-niche-info-v2.md) | Query and analyze Nexscope data for Amazon niche market insights, including market metrics, buyer reviews, competitive landscape, price trends, and growth trends. Trigger when the user mentions niche market analysis, market insights, niche market data, market competition analysis, brand concentration, new product launch success rate, out-of-stock rate, price trends, review insights, market demand score, niche market insights, market metrics, competition analysis, price trends, growth trends, Nexscope data, market intelligence, out-of-stock rate. Even if the user does not explicitly mention "Nexscope" or "niche market", if their need involves querying market-level intelligence for a specific Amazon niche market by market ID, this skill should also be triggered. |
| [Amazon Niche Info By Asin API](docs/data/amazon-niche-info-by-asin-v2.md) | Deep analysis of Amazon niche markets by product ASIN, covering monopoly level, brand concentration, new product success rate, and market opportunity score. Trigger when the user mentions niche market analysis by ASIN, ASIN market research, ASIN niche lookup, monopoly assessment, brand concentration analysis, new product success rate, market demand score, competitive landscape, Amazon sub-market exploration, ASIN niche analysis, niche by ASIN, monopoly level, brand concentration, new product success rate, market opportunity score, competitive landscape, Nexscope data. Even if the user does not explicitly mention "niche market" or "ASIN", if their need involves evaluating the competitive landscape, brand density, or opportunity potential of the niche segment a specific product ASIN belongs to, this skill should also be triggered. |
| [Amazon Opportunity Search By Metrics API](docs/data/amazon-opportunity-search-by-metrics-v2.md) | Amazon reverse product selection: filter Amazon niches and keywords by 30+ business dimensions (market size & growth, price tiers & share, competition density & top concentration, demographics such as age/gender/income, review highlights & pain points) from a metrics pool aggregated from historical business insight reports. Trigger when users mention reverse product selection, metrics filtering, niche reverse lookup, blue ocean niche discovery, low-competition niche, newcomer-friendly niche, brand-fragmented market, pain-point entry, feature reverse lookup, pricing tier opportunity, demographic-based selection, or similar terms. Even if the user does not explicitly say "reverse product selection," trigger this skill whenever the request involves filtering Amazon niches that match specific business criteria. |
| [Amazon Policy Feed API](docs/data/amazon-policy-feed-v2.md) | Query Amazon is latest policy, regulation, and compliance feed. Supports paginated browsing by marketplace and time range (with AI-generated Chinese summaries), and fetching full article body by record ID. Trigger when users mention Amazon policies & regulations, seller compliance announcements, platform rule changes, policy alerts, FBA/fee policy updates, multi-marketplace policy tracking, policy original text, news details, or similar terms. Even if the user does not explicitly mention "policy feed," trigger this skill whenever the request involves Amazon is officially published policies, regulations, and news for sellers, including their full text. |
| [Amazon Product Database API](docs/data/amazon-product-database-v2.md) | Nexscope Product Database multi-condition filtering. Filter Amazon products by category, price, sales volume, revenue, reviews, rating, weight, BSR rank, LQS, seller type, and more across 10 marketplaces. Trigger when users mention Amazon product selection, product database filtering, BSR rank filtering, category-based product discovery, high-rating low-competition products, FBA product search, Amazon product discovery, or similar terms. Even if the user does not explicitly mention "Nexscope" or "product database," trigger this skill whenever the request involves filtering Amazon products by multiple criteria or discovering potential products. |
| [Amazon Product Database Search API](docs/data/amazon-product-database-search-v2.md) | Advanced Amazon product search and filtering powered by Nexscope data, supporting multi-dimensional criteria including category, price, monthly sales, keywords, BSR rank, review count, rating, package dimensions, weight, fulfillment type, and more. Trigger when users mention Nexscope product selection, Amazon product search, advanced product selection, BSR filtering, sales rank filtering, keyword-based product discovery, category search, competitor screening, niche product discovery, historical rank filtering, or similar terms. Even if the user does not explicitly mention "Nexscope," trigger this skill whenever the request involves multi-criteria Amazon product search, sales-metric-based filtering, or advanced product selection beyond simple keyword search. |
| [Amazon Product Detail API](docs/data/amazon-product-detail-v2.md) | Retrieve detailed Amazon product information by ASIN, including title, Item Highlights when extractable from raw HTML, images, bullet points, specifications, A+ content, pricing, ratings & reviews, variants, and more. Trigger when users mention Amazon product details, ASIN lookup, Item Highlights, product page data, listing analysis, bullet point extraction, product image retrieval, variant inspection, competitor listing research, price lookup, review breakdown, product specification query, or similar terms. Even if the user does not explicitly say "product details," trigger this skill whenever the request involves retrieving structured data from Amazon product pages via ASIN. |
| [Amazon Product Discovery API](docs/data/amazon-product-discovery-v2.md) | Amazon product discovery and potential bestseller mining via Nexscope data. Triggered when users mention product mining, potential bestsellers, high-conversion product selection, click growth analysis, market growth opportunities, keyword-based product selection, FBA profit screening, niche market product discovery, seller origin filtering, Nexscope data, FBA profitability screening, keyword-based product selection. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves keyword-driven Amazon product selection based on conversion rates, click volume, and profitability metrics. |
| [Amazon Product History API](docs/data/amazon-product-history-v2.md) | Retrieve Amazon product details by ASIN, including price, title, Item Highlights when available, main image, listing date, material, weight, variant monthly sales, and up to 12 months of monthly sales history. Triggered when users query Amazon product details, ASIN lookup, product pricing, sales rank history, monthly sales trends, product dimensions, FBA fees, product specifications, batch ASIN query, Nexscope product details, ASIN detail lookup, monthly sales data, pricing info, product specifications, FBA fees, batch ASIN query. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves obtaining structured product data for one or more Amazon ASINs. |
| [Amazon Product Price Series API](docs/data/amazon-product-price-series-v2.md) | Query Amazon product historical time-series data, including price trends, BSR (Best Sellers Rank) trends, rating changes, seller counts, and monthly sales, supporting any ASIN across multiple Amazon marketplaces. Triggered when users mention price history, price tracking, BSR history, BSR trends, historical pricing, price fluctuations, Nexscope data, rank history, price drop alerts, lightning deal historical prices, Buy Box price trends, coupon prices, FBA/FBM price comparison, seller count changes, rating trends, sales history. Even if users do not explicitly mention "Nexscope" or "time-series data", this skill should be triggered whenever the task involves analyzing Amazon product-level historical data (such as price, rank, or sales trends over time). |
| [Amazon Product Research API](docs/data/amazon-product-research.md) | Browse the complete set of independently callable Amazon product-research APIs. |
| [Amazon Related Asins API](docs/data/amazon-related-asins-v2.md) | Find Amazon same-niche competitors by ASIN, with multi-dimensional filtering by click conversion rate, composite conversion rate, click volume, sales volume, reviews, ratings, price, and gross margin to identify potential competitors. Triggered when users mention same-niche competitors, ASIN competitor mining, niche competitor analysis, similar product benchmarking, ASIN benchmarking, niche market competitor list, high-conversion competitor screening, Nexscope product mining, niche competitor by ASIN, ASIN competitor analysis, same niche products, similar products discovery, conversion rate comparison, potential competitor screening, Nexscope ASIN mining. Even if users do not explicitly mention "niche" or "same niche", this skill should be triggered whenever the task involves discovering competitor lists or screening potential competitors based on a specific ASIN within the same market segment. |
| [Amazon Reviews List API](docs/data/amazon-reviews-list-v2.md) | Fetch and analyze Amazon product reviews by ASIN, supporting 15 marketplaces (including US) with star rating filtering. Triggered when users mention Amazon reviews, US reviews, product reviews, buyer complaints, negative reviews, positive reviews, star ratings, review analysis, review sentiment, product improvement suggestions, Vine reviews, verified purchase reviews, competitor review research, Amazon reviews, US reviews, Amazon.com reviews, product feedback, negative review analysis, positive review analysis, star rating filter, review sentiment analysis, product improvement insights, Vine reviews, competitor reviews, customer feedback. Even if users do not explicitly say "reviews", this skill should be triggered whenever the task involves reading, filtering, or analyzing Amazon product customer reviews. |
| [Amazon Sales Estimates API](docs/data/amazon-sales-estimates-v2.md) | Nexscope ASIN sales estimates query, returning daily estimated sales and latest known price for a specified ASIN over a given time period, covering 10 marketplaces including US, UK, Germany, and Japan. Triggered when users mention ASIN sales estimates, ASIN daily sales, sales estimation, competitor sales monitoring, average daily sales, sales trends, product sales tracking, Nexscope sales data, sales estimates, daily sales, estimated units sold, ASIN sales tracking, competitor sales monitoring, product sales trend, daily unit sales. Even if users do not explicitly mention "Nexscope", this skill should be triggered whenever the task involves viewing daily estimated sales data for an Amazon ASIN over a time period. |
| [Amazon Search API](docs/data/amazon-search-v2.md) | Simulates a real user searching on Amazon's storefront to get real-time keyword ranking and search results page data. Use when the user mentions Amazon product search, search result scraping, keyword ranking on search pages, ASIN ranking position check, competitor discovery, search page price comparison, sponsored product analysis, new product monitoring, or storefront search simulation. Even if the user does not explicitly mention "search simulation", trigger this skill whenever their need involves real-time Amazon search results, product ranking data, or storefront SERP analysis. |
| [Amazon Search By Image API](docs/data/amazon-search-by-image-v2.md) | Perform image-based visual product search on Amazon across 8 marketplaces. Use an image URL to find visually similar products, with optional Nexscope enrichment for sales data. Triggered when users mention Amazon image search, Amazon visual search, find similar products on Amazon, reverse image lookup Amazon, Amazon search by photo, or competitor image search. Even if the user does not explicitly mention "image search," this skill should be triggered whenever a user provides an image URL and wants to find visually matching or similar products on Amazon. |
| [Amazon Alexa Search API](docs/data/amazon-alexa-search-v2.md) | Initiate natural language Q&A through Amazon's storefront Alexa shopping assistant to get shopping guidance answers, recommended product groups, ASIN lists, and follow-up questions. Each call supports only 1 prompt; for follow-ups, the agent must summarize context and concatenate a new question for a new request. A url can be used to supplement Amazon page context. Trigger when the user mentions Amazon Alexa, Alexa shopping assistant, Amazon smart assistant, AI shopping guide, conversational product selection, natural language shopping, Amazon chat Q&A, Amazon Alexa shopping, conversational shopping, AI shopping assistant, follow-up questions, product recommendation conversation, context follow-ups. Even if the user does not explicitly mention "Alexa", if their need is to "ask for product recommendations on Amazon using natural language", this skill should also be triggered. |

#### Walmart Marketplace Intelligence (5)

| API | Purpose |
|---|---|
| [Walmart Category Market API](docs/data/walmart-category-market-v2.md) | Walmart Category Market public data API. |
| [Walmart Keyword Research API](docs/data/walmart-keyword-research-v2.md) | Walmart Keyword Research public data API. |
| [Walmart Product Analysis API](docs/data/walmart-product-analysis-v2.md) | Walmart Product Analysis public data API. |
| [Walmart Product Detail API](docs/data/walmart-product-detail-v2.md) | Query Walmart product details via Nexscope, including pricing history and sales trends. Trigger when users mention Walmart product detail, Walmart product data, Nexscope, Walmart price trends, Walmart sales trends, Walmart product detail, Walmart price history, Walmart sales trend, Nexscope product. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing detailed information, historical price changes, or sales trends for a single Walmart product. |
| [Walmart Search API](docs/data/walmart-search-v2.md) | Search and browse Walmart product listings by keyword, category, price range, and other conditions. Trigger when users mention Walmart product search, Walmart product listing, Walmart price comparison, Walmart competitor analysis, Walmart product research, Walmart market data, find products on Walmart, Walmart search, Walmart products, Walmart product selection, Walmart pricing, Walmart competitors, Walmart market. Even if the user does not explicitly mention "Walmart search", trigger this skill whenever their need involves searching for products on Walmart, checking product availability, comparing Walmart prices, or analyzing Walmart product listings. |

#### Keyword & Search Demand (15)

| API | Purpose |
|---|---|
| [Amazon Asin Keywords API](docs/data/amazon-asin-keywords-v2.md) | Use Nexscope data to reverse-lookup traffic keywords for any Amazon ASIN, including organic ranking, ad ranking, search volume, traffic share, organic/paid scores, ABA TOP3 click concentration, click conversion rate, year-over-year search volume changes, and weekly/monthly time windows. Trigger when the user mentions ASIN keyword analysis, ASIN reverse lookup, traffic keyword research, organic ranking query, ad ranking query, keyword position tracking, Nexscope keyword data, competitor keyword peeking, viewing which keywords drive traffic to a product, analyzing keyword performance for a specific ASIN, time windows by week/month/recent N days, ASIN reverse keyword lookup, traffic keywords, organic ranking, ad ranking, search volume, Nexscope keywords, competitor keyword reverse lookup, click concentration, click-to-purchase conversion, week-over-week search volume. Even if the user does not explicitly mention "Nexscope", if their need involves finding keywords associated with a specific Amazon product (ASIN), this skill should also be triggered. |
| [Amazon Keyword Expansion API](docs/data/amazon-keyword-expansion-v2.md) | Nexscope keyword expansion tool that expands a seed keyword into a list of related keywords with search volume, trends, PPC bids, ranking difficulty, and other metrics, covering 10 Amazon marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword expansion, keyword mining, long-tail keyword mining, related keywords, keyword suggestions, keyword discovery, PPC bid research, keyword competition, keyword discovery, Nexscope keywords, keyword expansion, keyword discovery, keyword scout, related keywords, long-tail keywords, keyword suggestions, PPC bid research, keyword competition, seed keyword expansion, keyword mining. Even if the user does not explicitly mention "Nexscope", if their need involves finding more related keywords and their search volume, competition, and other metrics starting from a seed keyword, this skill should also be triggered. |
| [Amazon Keyword Intelligence API](docs/data/amazon-keyword-intelligence-v2.md) | Query and analyze Amazon ABA (Brand Analytics) search term data, covering 15 marketplaces with nearly 3 years of weekly data. Trigger when the user mentions ABA data, Amazon search term analysis, keyword mining, search ranking trends, market opportunity analysis, seasonal keywords, high-click low-conversion analysis, blue ocean keyword discovery, competitor keyword analysis, ABA data, search term report, keyword mining, search ranking trends, blue ocean keywords, click share, conversion share, seasonal keywords, market opportunity analysis, competitor keywords. Even if the user does not explicitly mention "ABA", if their need involves Amazon search term data and ranking analysis, this skill should also be triggered. |
| [Amazon Keyword Overview API](docs/data/amazon-keyword-overview-v2.md) | Nexscope overview analysis of Amazon keyword market competition. Trigger when the user mentions keyword competition, supply-demand ratio, competitor count, keyword search volume estimation, market competitiveness assessment, keyword popularity ranking, ad competition analysis, number of products under a keyword, keyword competition, supply-demand ratio, competitor count, search popularity, market competition analysis, Nexscope, keyword overview. Even if the user does not explicitly say "Nexscope", if their need involves assessing keyword-level competition intensity, supply-demand balance, or search result product count on Amazon, this skill should also be triggered. |
| [Amazon Keyword Search History API](docs/data/amazon-keyword-search-history-v2.md) | Nexscope keyword historical search volume query, returning Amazon keyword exact search volume trends in 7-day periods, covering 10 marketplaces including US, UK, DE, JP, etc. Trigger when the user mentions keyword search volume trends, historical search volume, search popularity changes, keyword seasonality, search volume fluctuations, Nexscope search volume, keyword search volume history, keyword trend, search volume over time, seasonal search volume, keyword popularity trend. Even if the user does not explicitly mention "Nexscope", if their need involves viewing the search volume trend of an Amazon keyword over time, this skill should also be triggered. |
| [Amazon Keyword Share Of Voice API](docs/data/amazon-keyword-share-of-voice-v2.md) | Nexscope keyword Share of Voice analysis, returning brand visibility share across the first 3 pages of Amazon search results (organic/ad/combined), 30-day exact search volume, median PPC bid, and TOP3 ASIN click and conversion data, covering 10 marketplaces. Trigger when the user mentions brand market share, brand voice share, search result brand distribution, Share of Voice, SOV analysis, brand competitive landscape, ad slot share, organic ranking brand share, PPC bid analysis, brand monopoly analysis, keyword share of voice, brand visibility, organic vs sponsored share, brand dominance, PPC bid analysis, search result brand distribution, competitive landscape, weighted SOV, top ASIN clicks conversions. Even if the user does not explicitly mention "Share of Voice" or "SOV", if their need involves analyzing brand market share or competitive landscape in Amazon keyword search results, this skill should also be triggered. |
| [Amazon Keyword Summary API](docs/data/amazon-keyword-summary-v2.md) | Break down all competitor ASIN traffic sources under a given keyword -- organic search, SP ads, SB brand ads, SBV video ads, SP recommendations, AC/ER/TR recommendation slots, with support for ASIN filtering, custom date ranges, and new traffic keyword filters. Trigger when the user mentions keyword traffic sources, which competitors are grabbing traffic under this keyword, organic traffic vs paid traffic share, SP ad exposure, brand ad share, SP recommendation slots, recommendation ad/non-ad split, search display analysis, Amazon's Choice or editorial recommendation exposure, keyword competitive landscape, ASIN traffic composition, keyword traffic, traffic structure analysis, search share, ad share, traffic source distribution, Nexscope, traffic analysis, SP recommendation, recommend position breakdown. Even if the user does not explicitly mention "Nexscope", if their need involves analyzing competitor ASIN traffic source distribution under a keyword, this skill should also be triggered. |
| [Amazon Niche Info By Keyword API](docs/data/amazon-niche-info-by-keyword-v2.md) | Deep analysis of Amazon niche markets by keyword, covering monopoly level, brand concentration, new product success rate, and market opportunity score. Trigger when the user mentions niche market analysis, keyword market research, monopoly assessment, brand concentration analysis, new product success rate, market demand score, competitive landscape, Amazon sub-market exploration, niche market analysis, keyword market, monopoly level, brand concentration, new product success rate, market opportunity score, competitive landscape, Nexscope data. Even if the user does not explicitly mention "niche market", if their need involves evaluating the competitive landscape, brand density, or opportunity potential of the Amazon market at the keyword dimension level, this skill should also be triggered. |
| [Amazon Niche Reviews By Keyword API](docs/data/amazon-niche-reviews-by-keyword-v2.md) | Amazon niche market review analysis and consumer sentiment insights. Trigger when the user mentions niche market review analysis, consumer sentiment, user pain points, customer feedback insights, review topic analysis, positive/negative review breakdown, niche market opinion mining, product review sentiment analysis, niche market reviews, consumer sentiment, customer pain points, review topic analysis, positive/negative reviews, opinion mining, Nexscope data. Even if the user does not explicitly mention "niche market reviews", if their need involves analyzing consumer reviews within Amazon niche markets or understanding customer sentiment at the niche market level, this skill should also be triggered. |
| [Amazon Opportunity Report By Keyword API](docs/data/amazon-opportunity-report-by-keyword-v2.md) | Query Amazon business insight reports by keyword, covering six dimensions: market potential, product characteristics, user reviews, customer profiles, search trends, and pricing analysis with AI-powered comprehensive analysis. Trigger when users mention Amazon business insights, market opportunity reports, product selection reports, competitive landscape, consumer profiles, pricing analysis, niche market research, or similar terms. Even if the user does not explicitly say "business insights," trigger this skill whenever their request involves a comprehensive market opportunity assessment or report generation for an Amazon keyword. |
| [Amazon Traffic Keywords API](docs/data/amazon-traffic-keywords-v2.md) | Query traffic keyword lists for an Amazon ASIN via Nexscope, including traffic source type, conversion type, organic rank, and ad rank with historical month and multi-dimensional sorting. Trigger when user mentions ASIN reverse traffic keywords, traffic keyword list, keyword traffic structure, organic/ad keyword analysis, keyword conversion type, Nexscope traffic keyword, Amazon traffic keywords, reverse ASIN keywords — even if "Nexscope" is not explicitly mentioned, as long as the need involves viewing keyword traffic sources and keyword lists for a specific ASIN. |
| [Google Trends By Keywords API](docs/data/google-trends-by-keywords-v2.md) | Google Trends keyword search popularity comparison and trend analysis, supporting global regions and custom time ranges. Triggered by: Google Trends, keyword popularity over time, search interest comparison, keyword trend analysis, seasonal trend detection, regional search popularity, keyword heatmap, multi-keyword comparison on Google, keyword research, market trend analysis, search trends, seasonal analysis, regional popularity. |
| [Ozon Keyword Back Search API](docs/data/ozon-keyword-back-search-v2.md) | Nexscope Ozon keyword reverse lookup: reverse-looks up Ozon (and Wildberries) search keywords by a list of product SKUs (up to 20), returning which search terms those products appear under (organic/ad search terms), with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, natural rank, ad rank, exposure, conversion, cart-add conversion, etc. Each keyword carries monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products, and organic/ad channel, rank, exposure, and conversion (dimension) market profiles. Use for Ozon keyword reverse lookup, listing keyword optimization, competitor traffic word mining, and ad keyword analysis. Trigger when the user mentions Ozon keyword reverse lookup, Ozon reverse keyword search, Ozon SKU keyword reverse, Ozon product traffic keywords, Ozon competitor ranking keywords, Ozon organic/ad keyword reverse lookup, Nexscope Ozon, Ozon keyword back search, Ozon reverse keyword lookup, Ozon SKU keyword reverse. Also trigger when the intent is to reverse-lookup Ozon search keywords by product SKU and view market profiles, even without explicitly mentioning Nexscope. |
| [Ozon Keyword Mining API](docs/data/ozon-keyword-mining-v2.md) | Nexscope Ozon keyword mining: mines Ozon (and Wildberries) related keywords around a seed keyword with multi-dimensional filtering by search volume, growth, product count, seller count, competitor count, price, relevancy, title density, cart-add conversion, etc. Each mined keyword carries a full market profile (monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products). Use for Ozon keyword expansion, long-tail keyword mining, and seed keyword opportunity analysis. Trigger when the user mentions Ozon keyword mining, Ozon keyword expansion, Ozon long-tail keyword mining, find related keywords around a term, Ozon blue-ocean keyword mining, Nexscope Ozon, Ozon keyword mining, Ozon keyword expansion, Ozon related keywords, mine Ozon keywords. Also trigger when the intent is to mine Ozon related keywords around a seed term and view market profiles, even without explicitly mentioning Nexscope. |
| [Ozon Market Keyword Search API](docs/data/ozon-market-keyword-search-v2.md) | Nexscope Ozon market hot keyword search: filters Ozon (and Wildberries) market keywords by multi-dimensional metrics including search volume, growth, product count, seller count, competitor count, price, sales, conversion concentration, etc. Each keyword carries monthly search volume, growth, market space, competitor/seller counts, average price, cart-add conversion, top products, and market profile. Use for Ozon keyword selection, blue-ocean keyword mining, and market opportunity analysis. Trigger when the user mentions Ozon hot keywords, Ozon keyword market analysis, Ozon keyword selection, Ozon blue-ocean keywords, Ozon search volume, Wildberries keywords, Nexscope Ozon, Ozon market keyword search, Ozon keyword research, blue ocean keywords Ozon. Also trigger when the intent is to filter Ozon market keywords by metrics and view market profiles, even without explicitly mentioning Nexscope. |

#### TikTok / Social Commerce (54)

| API | Purpose |
|---|---|
| [TikTok Product Market Search API](docs/data/tiktok-product-search-v2.md) | TikTok Product Market Search with public market data. |
| [TikTok Product Detail API](docs/data/tiktok-product-detail.md) | TikTok Product Detail with public market data. |
| [TikTok Shop Detail API](docs/data/tiktok-shop-detail.md) | TikTok Shop Detail with public market data. |
| [TikTok Creator Detail API](docs/data/tiktok-creator-detail.md) | TikTok Creator Detail with public market data. |
| [TikTok Product Related Creators API](docs/data/tiktok-product-related-creators.md) | TikTok Product Related Creators with public market data. |
| [TikTok Product Related Lives API](docs/data/tiktok-product-related-lives.md) | TikTok Product Related Lives with public market data. |
| [TikTok Product Reviews API](docs/data/tiktok-product-reviews.md) | TikTok Product Reviews with public market data. |
| [TikTok Product Related Videos API](docs/data/tiktok-product-related-videos.md) | TikTok Product Related Videos with public market data. |
| [TikTok Shop Related Creators API](docs/data/tiktok-shop-related-creators.md) | TikTok Shop Related Creators with public market data. |
| [TikTok Shop Related Products API](docs/data/tiktok-shop-related-products.md) | TikTok Shop Related Products with public market data. |
| [TikTok Shop Related Videos API](docs/data/tiktok-shop-related-videos.md) | TikTok Shop Related Videos with public market data. |
| [TikTok Creator Related Lives API](docs/data/tiktok-creator-related-lives.md) | TikTok Creator Related Lives with public market data. |
| [TikTok Creator Related Products API](docs/data/tiktok-creator-related-products.md) | TikTok Creator Related Products with public market data. |
| [TikTok Creator Related Videos API](docs/data/tiktok-creator-related-videos.md) | TikTok Creator Related Videos with public market data. |
| [TikTok Product Most Promoted API](docs/data/tiktok-product-rankings-most-promoted.md) | TikTok Product Most Promoted with public market data. |
| [TikTok Product Top Selling API](docs/data/tiktok-product-rankings-top-selling.md) | TikTok Product Top Selling with public market data. |
| [TikTok Product New Arrivals API](docs/data/tiktok-product-rankings-new-arrivals.md) | TikTok Product New Arrivals with public market data. |
| [TikTok Product Image Search API](docs/data/tiktok-product-image-search.md) | TikTok Product Image Search with public market data. |
| [TikTok Shop Search API](docs/data/tiktok-shop-search.md) | TikTok Shop Search with public market data. |
| [TikTok Shop Most Promoted API](docs/data/tiktok-shop-rankings-most-promoted.md) | TikTok Shop Most Promoted with public market data. |
| [TikTok Shop Top Selling API](docs/data/tiktok-shop-rankings-top-selling.md) | TikTok Shop Top Selling with public market data. |
| [TikTok Creator Search API](docs/data/tiktok-creator-search-v2.md) | TikTok Creator Search with public market data. |
| [TikTok Creator Agencies API](docs/data/tiktok-creator-rankings-agencies.md) | TikTok Creator Agencies with public market data. |
| [TikTok Creator Commercial API](docs/data/tiktok-creator-rankings-commercial.md) | TikTok Creator Commercial with public market data. |
| [TikTok Creator Growth API](docs/data/tiktok-creator-rankings-growth.md) | TikTok Creator Growth with public market data. |
| [TikTok Live Search API](docs/data/tiktok-live-search.md) | TikTok Live Search |
| [TikTok Live Detail API](docs/data/tiktok-live-detail.md) | TikTok Live Detail |
| [TikTok Live Related Products API](docs/data/tiktok-live-related-products.md) | TikTok Live Related Products |
| [TikTok Video Keyword Search API](docs/data/tiktok-video-search-v2.md) | TikTok Video Keyword Search |
| [TikTok Video Detail API](docs/data/tiktok-video-detail.md) | TikTok Video Detail |
| [TikTok Video Related Products API](docs/data/tiktok-video-related-products.md) | TikTok Video Related Products |
| [TikTok Video Reviews API](docs/data/tiktok-video-reviews.md) | TikTok Video Reviews |
| [TikTok Ad Search API](docs/data/tiktok-ad-search.md) | TikTok Ad Search |
| [TikTok Ad Detail API](docs/data/tiktok-ad-detail.md) | TikTok Ad Detail |
| [TikTok Ad Related Products API](docs/data/tiktok-ad-related-products.md) | TikTok Ad Related Products |
| [TikTok Creative Search API](docs/data/tiktok-creative-search.md) | TikTok Creative Search |
| [TikTok Creative Detail API](docs/data/tiktok-creative-detail.md) | TikTok Creative Detail |
| [TikTok Video Rank API](docs/data/tiktok-video-rank-v2.md) | TikTok Video Rank public data API. |
| [TikTok Shop Product Detail API](docs/data/tiktok-shop-product-detail-v2.md) | TikTok Shop Product Detail public data API. |
| [Tiktok Batch Product Detail API](docs/data/tiktok-batch-product-detail-v2.md) | Batch query TikTok product detail data, including multi-period sales and GMV (1d/7d/15d/30d/60d/90d/cumulative), live sales and live GMV, promoting video and creator data, views, price, rating, review count, commission rate, and delisted/fully-managed status. Supports batch retrieval by product ID or TikTok Shop product URL. Trigger when users mention TikTok product detail, batch query TikTok products, TikTok product sales analysis, TikTok product GMV, TikTok live sales, TikTok influencer sales data, TikTok product price rating, batch get TikTok product info, Nexscope product detail, TikTok product detail, batch product lookup, TikTok sales analysis, TikTok GMV, TikTok live sales, TikTok influencer data. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves batch retrieval of detailed TikTok product sales and marketing data by product ID or product URL. |
| [Tiktok Creator Analytics API](docs/data/tiktok-creator-analytics-v2.md) | Search TikTok e-commerce creator leaderboards via Nexscope and query detailed profiles for specific creators. Supports viewing top-performing influencer-sellers by region, currency, language, and date range, and using creatorId to retrieve follower count, video/live revenue and GPM, contact information, and associated shops. Trigger when users mention TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, TikTok creator profile, creator homepage data, creator contact info, TikTok creator search, TikTok creator ranking, TikTok influencer leaderboard, TikTok creator detail, creator analytics, Nexscope creator search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok creator leaderboards or detailed sales performance data for a specific TikTok creator. |
| [TikTok Creator Rankings API](docs/data/tiktok-creator-search-v2-insights.md) | Search TikTok ecommerce creator rankings. |
| [Tiktok Livestream Analytics API](docs/data/tiktok-livestream-analytics-v2.md) | Search TikTok e-commerce livestream leaderboards via Nexscope and query detailed data for specific livestreams. Supports viewing high-ranking, high-sales TikTok shopping livestreams by region, currency, language, and date range, and using livestreamId to retrieve revenue, viewers, duration, GPM, and number of products sold. Trigger when users mention TikTok livestream ranking, TikTok live ranking, TikTok top livestreams, TikTok live shopping ranking, TikTok livestream detail, TikTok live data, live viewers, Nexscope livestream search, Nexscope livestream ranking, TikTok livestream ranking, TikTok live ranking, TikTok top livestreams, TikTok live shopping ranking, TikTok livestream detail, Nexscope livestream search/detail, live analytics. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok livestream leaderboards or detailed data for a specific TikTok livestream. |
| [Tiktok New Product Rank API](docs/data/tiktok-new-product-rank-v2.md) | Discover trending new products across 16 TikTok Shop regional markets via Nexscope new product ranking data. Trigger when users mention TikTok new product rankings, TikTok hot-selling products, TikTok Shop bestsellers, short-video e-commerce product selection, TikTok new product discovery, cross-border TikTok product selection, TikTok new product rankings, TikTok bestsellers, short-video product selection, TikTok viral products, new product ranking, TikTok product trends. Even if the user does not explicitly mention "Nexscope" or "new product ranking", trigger this skill whenever their need involves discovering hot-selling new products or emerging product trends on TikTok Shop. |
| [Tiktok Product Analytics API](docs/data/tiktok-product-analytics-v2.md) | Query TikTok e-commerce product leaderboards via Nexscope and query detailed data for specific products. Supports viewing high-ranking/hot-selling products by region, currency, language, and date range, and using productId to retrieve price range, sales, revenue, commission rate, listing/delisting time, and owning shop. Trigger when users mention TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, TikTok product profile, product price, product sales, TikTok product ranking, TikTok bestseller chart, TikTok top products, Nexscope product rank, TikTok product detail, Nexscope product detail, product analytics. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok product leaderboards or detailed data for a specific TikTok product. |
| [TikTok Product Analytics API](docs/data/tiktok-product-analytics-api-v2.md) | Retrieve detailed performance data for a TikTok product. |
| [Tiktok Product Discovery API](docs/data/tiktok-product-discovery-v2.md) | Search and filter TikTok global e-commerce products based on Nexscope data, supporting keyword search, multi-dimensional filtering (category, shop type, commission rate, sales, creator count, etc.) and sorting. Trigger when users mention TikTok product selection, TikTok product search, TikTok product data, TikTok creator sales, TikTok commission rate, TikTok bestseller tracking, TikTok GMV analysis, TikTok product search, TikTok product research, TikTok creator sales, TikTok commission rate, TikTok GMV analysis, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves searching product data or analyzing product performance on TikTok. |
| [Tiktok Product Search API](docs/data/tiktok-product-search-v2-insights.md) | Search and analyze TikTok product data including sales, influencer sales data, pricing, and commission rates across 16 TikTok Shop sites. Trigger when users mention TikTok product search, TikTok Shop product analysis, TikTok sales data, influencer sales, TikTok product selection, TikTok commission rate, TikTok product ranking, Nexscope data query, TikTok product search, TikTok sales, influencer sales, TikTok commission, TikTok product selection, short-video e-commerce, TikTok data. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching products on TikTok Shop or analyzing TikTok product performance metrics. |
| [Tiktok Seller Detail API](docs/data/tiktok-seller-detail-v2.md) | Query TikTok Shop store (seller) details, retrieving a complete store profile by sellerId with total sales, multi-period (1d/7d/30d/90d) sales and GMV, followers, rating, review count, positive feedback rate, delivery rate, response rate, in-store product count, promoting creator count, promotional video count, livestream count, price range, product categories, and estimated listing time. Trigger when users mention TikTok store detail, TikTok seller detail, TikTok store analysis, TikTok store data, TikTok store profile, TikTok Shop store detail, TikTok seller detail, Nexscope store profile. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves querying the full detail/profile of a specific TikTok Shop store (with a known sellerId). |
| [Tiktok Shop Analytics API](docs/data/tiktok-shop-analytics-v2.md) | Search TikTok e-commerce store leaderboards via Nexscope and query detailed information for specific stores. Supports viewing high-ranking, high-sales TikTok Shop stores by region, currency, language, and date range, and using shopId to retrieve revenue, sales volume, on-sale product count, self-operated/affiliate/shopping mall channel revenue, and creator collaboration count. Trigger when users mention TikTok store ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok Shop store ranking, Nexscope store search, Nexscope store ranking, TikTok store detail, TikTok shop profile, store revenue, store sales, TikTok shop ranking, TikTok shop leaderboard, TikTok top shops, TikTok store ranking, TikTok shop detail, TikTok store detail, Nexscope shop search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok store leaderboards or detailed data for a specific TikTok store. |
| [Tiktok Top Selling Products API](docs/data/tiktok-top-selling-products-v2.md) | Query TikTok global e-commerce market top-selling product rankings via Nexscope data, supporting daily/weekly/monthly dimensions and category-level analysis. Trigger when users mention TikTok bestseller chart, TikTok hot product ranking, TikTok sales ranking, TikTok GMV ranking, TikTok category bestsellers, TikTok weekly product report, TikTok top-selling rankings, TikTok bestseller charts, TikTok GMV ranking, TikTok category hot sellers, TikTok weekly product report, Nexscope. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok platform bestseller rankings or sales rankings by time dimension. |
| [Tiktok Video Analytics API](docs/data/tiktok-video-analytics-v2.md) | Search TikTok e-commerce trending promotional video leaderboards via Nexscope and query detailed data for specific videos. Supports viewing high-ranking/high-view/hot-selling promotional videos by region, currency, language, and date range, and using videoId to retrieve views, likes, comments, shares, revenue, GPM, and advertising metrics. Trigger when users mention TikTok video search, TikTok video ranking, TikTok viral video chart, TikTok video detail, video analytics, Nexscope video search/detail. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves viewing TikTok trending promotional video leaderboards or detailed sales and engagement data for a specific TikTok video. |
| [Tiktok Video Download Url API](docs/data/tiktok-video-download-url-v2.md) | Resolve TikTok video URLs to return no-watermark/watermarked download addresses, playback addresses, and cover image addresses for saving promotional video assets or offline analysis. Trigger when users mention TikTok video download, TikTok watermark-free download, TikTok video save, download TikTok promotional video, TikTok no watermark video, TikTok video download, download TikTok video, no watermark TikTok video, save TikTok video, TikTok video link resolution. Even if the user does not explicitly mention "Nexscope", trigger this skill whenever their need involves extracting downloadable/playable video addresses from a TikTok video link. |
| [Tiktok Video Search API](docs/data/tiktok-video-search-v2-insights.md) | Search and analyze TikTok video data, filter videos by region, creator, product, category, views, duration, publish time, selling/ad/AI video flags, and return views, likes, comments, shares, favorites, video sales and GMV metrics across 16 TikTok Shop sites. Trigger when users mention TikTok video search, TikTok video list, TikTok promotional videos, TikTok video data, TikTok video views, TikTok video sales, TikTok video analytics, Nexscope video, TikTok video search, TikTok video list, TikTok video analytics, TikTok promotional videos, TikTok video views, TikTok video engagement. Even if the user does not explicitly mention "Nexscope" or "TikTok", trigger this skill whenever their need involves searching or analyzing TikTok video performance metrics by criteria. |

#### Temu Marketplace Intelligence (11)

| API | Purpose |
|---|---|
| [Nexscope Temu Site List API](docs/data/temu-site-list.md) | List Temu site records. |
| [Nexscope Temu Category Research API](docs/data/temu-category-search-v2.md) | Category Research using Nexscope Temu data. |
| [Nexscope Temu Keyword Research API](docs/data/temu-keyword-search.md) | Keyword Research using Nexscope Temu data. |
| [Nexscope Temu Product Search API](docs/data/temu-goods-search.md) | Product Search using Nexscope Temu data. |
| [Nexscope Temu Product Detail API](docs/data/temu-goods-detail.md) | Product Detail using Nexscope Temu data. |
| [Nexscope Temu Shop Search API](docs/data/temu-mall-search.md) | Shop Search using Nexscope Temu data. |
| [Nexscope Temu Image Search API](docs/data/temu-goods-image-search.md) | Image Search using Nexscope Temu data. |
| [Nexscope Temu Category List API](docs/data/temu-category-list.md) | List Temu category records. |
| [Temu Category Search API](docs/data/temu-category-search-v2-insights.md) | Search synced Temu category data in the local database by keyword to find category Chinese names, English names, and category IDs for use in product/store filtering. Triggered when users mention Temu categories, Temu category ID, Temu category tree, Temu backend categories, temu categories, syncTemuCategory (Temu category sync) followed by category queries, or Temu category search. Even if the user does not mention the tool name, this skill should be triggered whenever searching for category IDs by keyword in the locally synced Temu category database. |
| [Temu Product Source Query API](docs/data/temu-product-source-query-v2.md) | Filter Temu products by multiple dimensions (keyword/product ID/store ID, front/backend categories, price, rating, reviews, total/weekly/daily sales, listing date, fully-managed/semi-managed, semi-managed regions, tags, etc.). Triggered when users mention Temu products, Temu product selection, Pinduoduo cross-border, Temu bestsellers, Temu semi-managed, fully-managed products, Temu product query, or temu items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing sales/ratings/prices, or filtering products on Temu. |
| [Temu Store Source Query API](docs/data/temu-store-source-query-v2.md) | Filter Temu stores by multiple dimensions (store name/ID, country site, backend category, fully-managed/semi-managed, total/weekly/monthly sales and revenue, rating, reviews, followers, product count, store opening time, etc.). Trigger when users mention Temu store, Temu store analysis, Temu seller, Temu store ranking, Temu semi-managed store, Temu revenue, temu stores, Temu store query. Even if the user does not mention the tool name, trigger this skill whenever they are looking for stores on Temu, filtering store data, or analyzing store performance. |

#### 1688 Sourcing (4)

| API | Purpose |
|---|---|
| [1688 Product Detail API](docs/data/1688-product-detail-v2.md) | 1688 Product Detail public data API. |
| [1688 Product Billboard API](docs/data/1688-product-billboard-v2.md) | Query 1688 product bestseller billboard data for sourcing discovery and wholesale product research. Trigger when the user mentions 1688 product rankings, 1688 bestseller lists, wholesale hot products, domestic sourcing rankings, dropshipping product selection, 1688 trending products, bulk purchase popular items, supplier product rankings, 1688 billboard, 1688 bestsellers, sourcing rankings, wholesale hot products, trending product rankings, supplier rankings, 1688 trends. Even if the user does not explicitly mention "1688 billboard", if their need involves discovering hot-selling wholesale products or sourcing opportunities on the 1688 platform, this skill should also be triggered. |
| [1688 Product Search API](docs/data/1688-product-search-v2.md) | Search and analyze products on the Chinese 1688 wholesale platform (Alibaba domestic B2B market) for sourcing, supplier discovery, and product selection. Trigger when the user mentions 1688 product search, finding suppliers on 1688, wholesale product queries, factory sourcing, dropshipping supplier search, 1688 keyword product selection, wholesale price comparison, filtering by sales volume, any product research on the 1688 platform, 1688 search, 1688 product selection, find suppliers, factory lookup, wholesale pricing, supplier search, domestic sourcing, 1688 products. Even if the user does not explicitly say "1688", if their need involves searching for wholesale products, finding domestic suppliers, or sourcing from the domestic Chinese market, this skill should also be triggered. |
| [1688 Search By Image API](docs/data/1688-search-by-image-v2.md) | Perform image-based product search on the 1688 platform. Use an image URL to find visually similar supplier products, returning title, price, minimum order quantity, monthly sales, repurchase rate, trade score, and seller identity. Triggered when users mention 1688 image search, 1688 visual search, find supplier by image, reverse image search 1688, 1688 product sourcing by image, or Alibaba 1688 image search. Even if the user does not explicitly mention "image search," this skill should be triggered whenever a user provides an image URL and wants to find matching or similar products on the 1688 wholesale platform. |

#### 1688 Procurement (16)

[Authorization, English reference image, placeholder IDs and confirmation guide](docs/1688-procurement-guide.md).

| API | Purpose |
|---|---|
| [1688 Authorize URL API](docs/data/1688-authorize-url.md) | Authorize URL for the currently authenticated Nexscope user. Use your Nexscope API key. Complete authorization manually, then verify ACTIVE and expired=false. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Authorized Stores API](docs/data/1688-authorized-stores.md) | Authorized Stores for the currently authenticated Nexscope user. Use your Nexscope API key. Complete authorization manually, then verify ACTIVE and expired=false. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Receive Address List API](docs/data/1688-receive-address-list.md) | Receive Address List for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 SKU API](docs/data/1688-sku.md) | SKU for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Order Preview API](docs/data/1688-order-preview.md) | Order Preview for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. Stop on status=false even if the envelope succeeds. Totals are cents; cargo prices are CNY yuan. |
| [1688 Create Order API](docs/data/1688-create-order.md) | Create Order for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Payment URL API](docs/data/1688-payment-url.md) | Payment URL for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. Returns a payment link only; never opens it or pays automatically. |
| [1688 Order Status API](docs/data/1688-order-status.md) | Order Status for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Logistics API](docs/data/1688-logistics.md) | Logistics for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Logistics Trace API](docs/data/1688-logistics-trace.md) | Logistics Trace for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Confirm Receive API](docs/data/1688-confirm-receive.md) | Confirm Receive for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Cancel Order API](docs/data/1688-cancel-order.md) | Cancel Order for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. Cancellation is not a refund. Eligibility depends on the current 1688 order state. |
| [1688 Invoice Amount API](docs/data/1688-invoice-amount.md) | Invoice Amount for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. |
| [1688 Invoice Apply API](docs/data/1688-invoice-apply.md) | Invoice Apply for the currently authenticated Nexscope user. Use your Nexscope API key. Requires an ACTIVE, unexpired 1688 authorization owned by the current user. Procurement responses are live; do not cache or automatically retry writes. Inspect every successList and failedList item. INVOICE_ALREADY_APPLIED means already invoiced. Issued invoices cannot be rolled back here. |

| [1688 Order List API](docs/data/1688-order-list.md) | List one page of the current buyer's 1688 orders. Current and historical tables are paged separately. Uses the currently authenticated Nexscope user's 1688 buyer authorization. Orders are read live through the existing 1688 connection. The buyer identity comes from the server, and results are not cached. Optional buyerAccountId selects one authorized buyer. Omit it for the original default buyer; never pass accountName or multiple IDs as a selector. sellerLoginId and sellerMemberId filter sellers within the selected buyer only. |
| [1688 Order Detail API](docs/data/1688-order-detail.md) | Read an order belonging to the current 1688 buyer, including orders placed directly on 1688. Uses the currently authenticated Nexscope user's 1688 buyer authorization. Orders are read live through the existing 1688 connection. The buyer identity comes from the server, and results are not cached. Optional buyerAccountId selects one authorized buyer. Omit it for the original default buyer; never pass accountName or multiple IDs as a selector. |

#### Shopify Commerce (2)

| API | Purpose |
|---|---|
| [Shopify Product Query API](docs/data/shopify-product-query-v2.md) | Filter Shopify standalone store products by multiple dimensions (keyword/URL, price, weekly sales, listing date, Facebook ads, competitiveness, supplier availability, shipping country, etc.). Triggered when users mention Shopify products, Shopify product selection, standalone store product selection, Shopify bestsellers, Shopify dropshipping, standalone store sourcing, Facebook ad products, Shopify product query, or shopify items. Even if the user does not mention the tool name, this skill should be triggered whenever searching for products, viewing weekly sales/revenue/competitiveness, or filtering products on Shopify standalone stores. |
| [Shopify Store Query API](docs/data/shopify-store-query-v2.md) | Filter Shopify standalone stores by multiple dimensions (store name/domain, country, years since creation, product count, ad count, monthly visits, monthly orders, social media followers, etc.). Triggered when users mention Shopify stores, Shopify store analysis, standalone stores, Shopify sellers, competitor standalone stores, Shopify monthly visits, standalone store ad library, shopify stores, or Shopify store query. Even if the user does not mention the tool name, this skill should be triggered whenever searching for stores, filtering store data, or analyzing store performance on Shopify standalone stores. |

#### WooCommerce Public Store Data (11)

| API | Purpose |
|---|---|
| [WooCommerce Products API](docs/data/woocommerce-products.md) | Read public products from a specified WooCommerce store. |
| [WooCommerce Product Detail API](docs/data/woocommerce-product-detail.md) | Read public products from a specified WooCommerce store. |
| [WooCommerce Product Variations API](docs/data/woocommerce-product-variations.md) | Read public products from a specified WooCommerce store. |
| [WooCommerce Product Categories API](docs/data/woocommerce-product-categories.md) | Read public categories from a specified WooCommerce store. |
| [WooCommerce Product Tags API](docs/data/woocommerce-product-tags.md) | Read public tags from a specified WooCommerce store. |
| [WooCommerce Product Brands API](docs/data/woocommerce-product-brands.md) | Read public brands from a specified WooCommerce store. |
| [WooCommerce Product Attributes API](docs/data/woocommerce-product-attributes.md) | Read public attributes from a specified WooCommerce store. |
| [WooCommerce Product Attribute Detail API](docs/data/woocommerce-product-attribute-detail.md) | Read public attribute from a specified WooCommerce store. |
| [WooCommerce Product Attribute Terms API](docs/data/woocommerce-product-attribute-terms.md) | Read public terms from a specified WooCommerce store. |
| [WooCommerce Product Reviews API](docs/data/woocommerce-product-reviews.md) | Read public reviews from a specified WooCommerce store. |
| [WooCommerce Product Collection Data API](docs/data/woocommerce-product-collection-data.md) | Read public collection from a specified WooCommerce store. |

#### Etsy Marketplace (4)

| API | Purpose |
|---|---|
| [Etsy Product Detail API](docs/data/etsy-product-detail-v2.md) | Etsy Product Detail public data API. |
| [Etsy Category Search API](docs/data/etsy-category-search-v2.md) | Search Etsy category data by name, ID, or parent IDs to find category identifiers for product/store filtering. Trigger when user mentions Etsy category, Etsy category ID, Etsy category tree, Etsy category lookup, syncEtsyCategory, or category search — even if the tool name is not mentioned, as long as the need is to find a category ID by keyword in a locally synced Etsy category library. |
| [Etsy Product Query API](docs/data/etsy-product-query-v2.md) | Query Etsy products with multi-dimensional filters (keyword/URL, price, sales, favorites, reviews, listing date, category, handmade/vintage types, Pick/Bestseller/Raving tags). Trigger when user mentions Etsy products, Etsy listings, Etsy product sourcing, Etsy bestsellers, Etsy handmade, Etsy vintage, Etsy items, or Etsy product query — even if the tool name is not mentioned, as long as the need is to search products, view sales/price/tags, or filter items on Etsy. |
| [Etsy Store Query API](docs/data/etsy-store-query-v2.md) | Search Etsy stores using keyword, category, country, status, performance, and date filters. |

#### Ozon Marketplace (10)

| API | Purpose |
|---|---|
| [Ozon Brand Products API](docs/data/ozon-brand-products-v2.md) | Nexscope Ozon Russia brand drill-down product list. Returns all products under an Ozon brand display name (Russian/Latin) with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for brand benchmarking, competitor analysis, brand product structure research, SKU-level bestseller analysis. Trigger when the user mentions Ozon brand drill-down, Ozon brand products, Ozon competitor brand analysis, brand structure, brand SKUs, brand bestsellers, Ozon brand sales, Nexscope brand, Ozon brand products, brand drill-down, brand competitor analysis, Russian marketplace brand SKUs, brand revenue share. Also trigger when the intent is to view all products and their sales/price/rating performance under an Ozon brand, even without explicitly mentioning Nexscope. |
| [Ozon Category Products API](docs/data/ozon-category-products-v2.md) | Nexscope Ozon Russia category drill-down product list by Russian category path. Returns all products in a category with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for category bestseller mining, blue-ocean insight discovery, category ranking analysis, brand landscape observation. Trigger when the user mentions Ozon category drill-down, Ozon category products, Ozon blue-ocean mining, Ozon category bestsellers, Ozon category ranking, Ozon subcategory structure, Ozon niche SKUs, Nexscope category, Ozon category drill-down, Russian marketplace niche, Ozon niche mining, Ozon subcategory bestseller. Also trigger when the intent is to view all products and their sales/price/ranking performance under an Ozon category path, even without explicitly mentioning Nexscope. |
| [Ozon Category Search API](docs/data/ozon-category-search-v2.md) | Nexscope Ozon category product search: fetches the product list for a given Ozon category ID, returning category-level aggregates (total sales, total revenue, average price, average rating, seasonality) and per-product sales, price, rating, review count, brand, seller, and fulfillment method. Use for category selection analysis, category bestseller mining, category capacity and price band analysis, seasonality assessment. Trigger when the user mentions Ozon category products, Ozon category analysis, Ozon category selection, Ozon category bestsellers, Ozon category total sales, Ozon category average price, Ozon category search, Ozon category products, category best-sellers, category analysis. Also trigger when the intent is to view products and category-level summary data within an Ozon category, even without explicitly mentioning Nexscope. |
| [Ozon Product Detail API](docs/data/ozon-product-detail-v2.md) | Nexscope Ozon Russia SKU full detail query for one product ID per call, returning price, discount, Ozon Card price, rating, review count, stock, sales, revenue, revenue potential/lost revenue, listing date, images, and the complete product card. |
| [Ozon Product Detail Search API](docs/data/ozon-product-detail-search-v2.md) | Nexscope Ozon product detail query: fetches the complete detail of a single Ozon product by SKU, returning title, price (RUB), rating, review count, QA count, total and daily average sales within the stats window, revenue, stock, category ranking, daily sales trend, brand, seller, fulfillment method (FBO/FBS/OZON), weight, and listing time/days/months. Use for single product deep analysis, competitor product teardown, Ozon product selection assessment, listing diagnosis, sales trend and category ranking tracking. Trigger when the user mentions Ozon product detail, Ozon single product analysis, Ozon SKU query, competitor product data, Ozon sales trend, Ozon category ranking, Ozon stock, Ozon listing time, Nexscope Ozon product search, Ozon product detail, Ozon SKU lookup, single product analysis, competitor product teardown, Ozon sales trend, category rank. Also trigger when the intent is to view detailed data of an Ozon product, even without explicitly mentioning Nexscope. |
| [Ozon Product Report Search API](docs/data/ozon-product-report-search-v2.md) | Nexscope Ozon product report search: filters Ozon products by multi-dimensional metrics including sales, revenue, sales/revenue growth rate, cart conversion rate, order conversion rate, price, rating, review count, QA count, variant count, page views, gross margin, return/cancellation rate, ad spend share, weight/volume, listing time, brand, seller, fulfillment method, and labels. Returns each product's SKU, title, price (RUB), sales, revenue, lost revenue, conversion rate, rating, reviews, brand, seller, fulfillment method, listing days/months, and complete product report fields. Use for Ozon product selection, competitor product analysis, best-seller mining, price/conversion band filtering. Trigger when the user mentions Ozon product report, Ozon product selection, Ozon product filtering, Ozon product analysis, Ozon best-selling products, Ozon competitor product analysis, Ozon product report, Ozon product screener, filter Ozon products by sales, Ozon best-seller mining, Nexscope Ozon product report. Also trigger when the intent is to filter Ozon products by multiple metrics and view product-level reports, even without explicitly mentioning Nexscope. |
| [Ozon Product Search API](docs/data/ozon-product-search-v2.md) | Nexscope Ozon Russia product search and reverse lookup. Searches Ozon products in the Nexscope database by Russian keyword or SKU, returning product ID, title, brand, and seller information. The entry point for Ozon product discovery and competitor analysis chains. Trigger when the user mentions Ozon product selection, Ozon product search, Russian e-commerce product selection, Ozon keyword search, Ozon SKU query, Nexscope Ozon, Ozon product search, Nexscope Ozon, Russian marketplace, Ozon SKU lookup, Ozon keyword search. Also trigger when the intent is to discover or reverse-lookup products on Ozon Russia by keyword or SKU, even without explicitly mentioning Nexscope. |
| [Ozon Product Trend API](docs/data/ozon-product-trend-v2.md) | Nexscope Ozon Russia single SKU daily time-series performance. Returns daily sales units, price, stock, rating, and optionally search position/visibility data for one Ozon product by date granularity. Use for validating growth trends, seasonality, and anomaly detection. Trigger when the user mentions Ozon trend, Ozon sales trend, Ozon price trend, Ozon daily data, Ozon stock trend, Ozon search ranking, Ozon product history, Nexscope trend, Ozon daily performance, Ozon time series, Ozon search visibility, Russian marketplace product history. Also trigger when the intent is to view the daily/period trend of an Ozon product, even without explicitly mentioning Nexscope. |
| [Ozon Seller Products API](docs/data/ozon-seller-products-v2.md) | Nexscope Ozon Russia seller drill-down product list by seller ID. Returns all SKUs under a seller with complete metrics: sales, revenue, price, rating, stock, turnover, lost revenue, supporting multi-dimensional numeric filters, sorting, and currency conversion. Use for store structure analysis, seller bestseller analysis, competitor store benchmarking. Trigger when the user mentions Ozon seller products, Ozon store analysis, Ozon seller drill-down, Ozon seller SKUs, Ozon store bestsellers, Ozon competitor store, Nexscope seller, Ozon seller drill-down, Ozon shop audit, Russian marketplace seller SKUs, Ozon store structure. Also trigger when the intent is to view all products and their sales performance under an Ozon seller ID, even without explicitly mentioning Nexscope. |
| [Ozon Shop Search API](docs/data/ozon-shop-search-v2.md) | Nexscope Ozon shop product search: fetches the product list of an Ozon shop (seller) by shop ID, returning each product's 30-day sales, price, rating, weight, fulfillment method (FBO/FBS), seller type (local/cross-border), return/cancellation rate, and the shop's total 30-day sales. Use for competitor shop product analysis, shop bestseller mining, seller product structure analysis. Trigger when the user mentions Ozon shop products, Ozon seller product list, competitor shop analysis, Ozon shop bestsellers, Ozon seller analysis, Nexscope Ozon shop search, Ozon shop search, Ozon seller products, competitor shop analysis, Ozon store products. Also trigger when the intent is to view an Ozon shop/seller's products and sales data, even without explicitly mentioning Nexscope. |

#### eBay Marketplace (1)

| API | Purpose |
|---|---|
| [Ebay Search API](docs/data/ebay-search-v2.md) | Search and browse product listings across multiple eBay international sites. Trigger when user mentions eBay product search, eBay listing query, eBay price comparison, eBay market browsing, eBay sold items, eBay auction search, eBay product research, eBay products, eBay pricing, eBay competitors, eBay auctions, eBay market analysis — even if "eBay" is not explicitly mentioned, as long as the need involves searching products on eBay, comparing eBay prices, finding sold listings, or analyzing eBay market data. |

#### Shopee Marketplace (2)

| API | Purpose |
|---|---|
| [Shopee Product Detail API](docs/data/shopee-product-detail-v2.md) | Shopee Product Detail public data API. |
| [Shopee Product Search API](docs/data/shopee-product-search-v2.md) | Search and filter Shopee products with Nexscope across 11 marketplaces, including Malaysia, Taiwan (China), Indonesia, Thailand, Philippines, Singapore, Vietnam, Brazil, Mexico, Chile, and Colombia. |

#### Search & Trend Intelligence (3)

| API | Purpose |
|---|---|
| [Google AI Mode Search API](docs/data/google-ai-mode-search-v2.md) | AI Overview (AI Mode) scraping via Google Search. Returns AI-summarized key points for a single keyword, ideal for deep research, technical Q&A, long-tail product selection, and cross-border consumer preference analysis using the latest web information. Single-round only; follow-ups require the agent to summarize context and issue a new request. Triggered by: Google AI, AI Overview, AI Mode, Google AI search, AI search, deep research, consumer preference analysis, web summary, long-tail product research, cross-border market insights. |
| [Google Trends By Time API](docs/data/google-trends-by-time-v2.md) | Query and analyze Google Trends real-time hot topics and trending searches for a specified time range and country/region. Triggered by: Google Trends, hot topics, real-time trending, popular trends, current hot searches, recent trending, viral topics, trending searches, trend discovery, market trends, what's popular, trending now, breakout topics. |
| [Web Search API](docs/data/web-search-v2.md) | Web search, online retrieval, real-time information query, search engine search, Reddit and other community platform discussions, external site posts and trending topics. Trigger when users need to search for the latest information online, look up recent news or trends, query real-time data, research topics via search engines, browse Reddit or community discussions, discover external site posts and trending topics, obtain any online content, web search, online lookup, real-time information, news search, Reddit, trending topics, search engine. Even if the user does not explicitly say "search", trigger this skill whenever their intent involves obtaining real-time web information or verifying current facts. |

#### AI Content Generation (1)

| API | Purpose |
|---|---|
| [Product Description Generator API](docs/data/product-description-generator.md) | Create or query asynchronous product-description generation tasks. |

#### Patent & IP Risk (27)

| API | Purpose |
|---|---|
| [Google Patent Search API](docs/data/google-patent-search-v2.md) | Google Patent Search public data API. |
| [Product TRO Detection API](docs/data/product-tro-detection.md) | Assess product imagery for TRO, trademark, patent, and copyright infringement risk. |
| [Patent Abstract Image Data API](docs/data/patent-abstract-image-data-v2.md) | Retrieves patent abstract images (drawings) from the Nexscope (Nexscope) patent database by patent ID or publication number. Trigger when the user mentions patent abstract drawings, patent diagrams, patent figures, patent images, abstract drawing retrieval, patent image lookup, patent abstract images, patent drawings, patent illustrations, Nexscope, abstract image lookup. Also trigger when the user needs to view the drawings or figures in patent documents, even without explicitly mentioning Nexscope. |
| [Patent Cited By API](docs/data/patent-cited-by-v2.md) | Retrieve patents that cite one or more Nexscope patents. |
| [Patent Claims API](docs/data/patent-claims-v2.md) | Retrieves patent claims data from Nexscope (Nexscope). Trigger when the user mentions patent claims, claim text, independent claims, dependent claims, claim count, claims tree, claims analysis, claim scope, claim language, viewing the claims section of a specific patent, patent claims, independent claims, dependent claims, claims text, Nexscope. Also trigger when the user requests patent claims information by patent ID or publication number, even without explicitly mentioning Nexscope or Nexscope. |
| [Patent Claims Translation API](docs/data/patent-claims-translation-v2.md) | Retrieves translated patent claims from the Nexscope (Nexscope) patent database. Trigger when the user asks about patent claims, claims translation, viewing claims in specific languages (Chinese, English, or Japanese), querying patent claims by patent ID or publication number, analyzing claim text, claim translation, patent claim translation, Nexscope, patent translation. Also trigger when the user needs patent claim content in a specific language, even without explicitly mentioning translated claims. |
| [Patent Core Bibliography API](docs/data/patent-core-bibliography-v2.md) | Retrieve core bibliographic records for one or more patents. |
| [Patent Description Data API](docs/data/patent-description-data-v2.md) | Retrieve patent description (specification) data from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent specification, patent full text, patent technical description, patent embodiment details, Nexscope specification data, patent specification, patent full text, technical description, embodiment details, Nexscope, or patent detailed description. Even if the user does not explicitly say "Nexscope," this skill should be triggered whenever they need to view the complete specification/description content of one or more patents. |
| [Patent Description Data Translation API](docs/data/patent-description-data-translation-v2.md) | Retrieve translated patent description (specification) text from Nexscope. Triggered when users request patent specification translation, patent full text in other languages, translated patent full text, or want to view patent specifications in Chinese, English, or Japanese, patent specification translation, patent description translation, Nexscope, or patent translation. Also triggered when users provide a patent ID or publication number and request specification/description content in another language, or mention "patent specification translation," "description translation," "translated full text," or similar intent. |
| [Patent Detailed Bibliography API](docs/data/patent-detailed-bibliography-v2.md) | Query patent bibliographic (catalog) information from the Nexscope patent database by patent ID or publication number. Triggered when users mention patent bibliographic info queries, patent catalog information, patent applicant queries, patent inventor queries, patent classification codes, patent abstract retrieval, patent citation analysis, patent priority claims, patent application citations, patent examiner information, patent bibliographic data, inventor lookup, applicant lookup, patent classification, patent metadata, Nexscope, or patent citations. Even if the user does not explicitly mention "bibliographic info," this skill should be triggered whenever their need involves querying detailed metadata for a specific patent by patent ID or publication number. |
| [Patent Fulltext Images API](docs/data/patent-fulltext-images-v2.md) | Retrieve fulltext images (drawings, diagrams, charts) from patent documents by patent ID or publication number. Triggered when users ask about patent images, patent drawings, patent diagrams, patent illustrations, fulltext drawings, patent charts, patent technical drawings, or want to view/download embedded images in patent documents, patent fulltext drawings, patent diagrams, technical drawings, patent images, or Nexscope. Even if the user does not explicitly mention "fulltext drawings," this skill should be triggered whenever their need involves obtaining visual content (drawings, diagrams, charts) from specific patents. |
| [Patent Family Data API](docs/data/patent-family-data-v2.md) | Retrieve simple, INPADOC, and Nexscope patent family records. |
| [Patent Legal Status Data API](docs/data/patent-legal-status-data-v2.md) | Query patent legal status information from the Nexscope (Nexscope) database. Triggered when users mention patent legal status, patent validity check, patent status query, patent event history, simple legal status, legal events such as transfer, license, pledge, opposition, litigation, re-examination, patent legal status, patent validity, patent events, transfer/license/pledge, Nexscope, or patent status lookup. Also triggered when users ask whether a patent is active, inactive, pending, expired, granted, withdrawn, or revoked, or want to look up legal status by patent ID or publication number. |
| [Patent References API](docs/data/patent-references-v2.md) | Retrieve patent and non-patent references cited by one or more patents. |
| [Patent Title Abstract Translation API](docs/data/patent-title-abstract-translation-v2.md) | Retrieve translated patent titles and abstracts from the Nexscope (Nexscope) patent database. Triggered when users request patent abstract translation, patent title translation, translated patent abstracts, patent content in other languages, patent abstracts in Chinese/English/Japanese, or need to look up abstracts and titles of specific patents by patent ID or publication number, patent abstract translation, patent title translation, Nexscope, patent translation, or abstract lookup. Also triggered when users mention Nexscope, Nexscope, or patent abstract queries, even if "translation" is not explicitly mentioned. |
| [Nexscope Copyright Detection API](docs/data/copyright-detection.md) | Detect image copyright infringement risks by comparing against a database of registered copyrighted works with similarity scoring, TRO litigation history, and radar-based infringement assessment. Triggered when users mention copyright detection, image infringement check, copyright risk analysis, TRO risk, copyright similarity search, rights owner lookup, or copyright compliance verification. Even if the user does not explicitly say "copyright," this skill should be triggered whenever the need involves checking whether an image may infringe registered copyright works. |
| [Nexscope Detection Patent Design API](docs/data/detection-patent-design.md) | Detect design patent infringement risks by comparing a product image against a global design patent database across 25+ jurisdictions. Triggered when users mention design patent detection, patent infringement check, patent risk analysis, TRO case lookup, design patent search, product design patent screen, or visual patent similarity. Even if the user does not explicitly say "design patent," this skill should be triggered whenever the need involves checking whether a product image may infringe existing design patents. |
| [Nexscope Gun Parts Search API](docs/data/gun-parts-search.md) | Check product images against a database of policy-violating items using visual similarity matching. Triggered when users mention policy compliance check, product image compliance review, violation detection, prohibited product screening, image-based compliance audit, pre-listing risk screening, or product image risk check. Even if the user does not explicitly say "compliance," this skill should be triggered whenever the need involves comparing product images against a violation database. |
| [Nexscope Trademark Graphic Detection API](docs/data/trademark-graphic-detection.md) | Detect graphic trademarks in product images by comparing against registered trademark databases across 15 major trademark offices using YOLO-based object detection and visual similarity. Triggered when users mention graphic trademark detection, logo infringement check, trademark similarity analysis, image trademark risk assessment, product image trademark screening, or logo detection. Even if the user does not explicitly say "trademark detection," this skill should be triggered whenever the need involves comparing a product image against registered graphic trademarks or assessing trademark infringement risk. |
| [Text Trademark Detector API](docs/data/text-trademark-detector-v2.md) | Text trademark detection and infringement risk analysis for e-commerce product listings. Trigger when users mention trademark detection, trademark risk check, brand infringement screening, product title trademark scan, text trademark search, listing compliance check, intellectual property risk assessment, text trademark detection, trademark infringement, brand infringement screening, listing compliance, intellectual property risk, Nexscope. Even if the user does not explicitly say "trademark", trigger this skill whenever their need involves checking whether product text (titles, descriptions, bullet points) contains potentially infringing trademarks. |
| [Utility Patent Detector API](docs/data/utility-patent-detector-v2.md) | Detect and search for similar utility/invention patents based on product information. Trigger when users mention utility patent detection, patent infringement risk, patent similarity search, patent screening, invention patent search, patent risk assessment, TRO (Temporary Restraining Order) risk analysis, utility patent, invention patent detection, patent infringement risk, patent search, TRO risk, Nexscope. Even if the user does not explicitly say "utility patent", trigger this skill whenever their need involves checking whether a product may infringe existing utility/invention patents before selling in a target market. |
| [Nexscope Patent Image Search API](docs/data/patent-image-search.md) | Perform visual similarity search for design patents using an image URL, with filtering by country, legal status, date ranges, Locarno classification, and assignee. Supports design patents (type D) and utility model patents (type U). Triggered when users mention patent image search, design patent search, search patent by image, visual patent lookup, patent similarity detection, patent image matching, or design patent infringement check. Even if the user does not explicitly mention "patent image," this skill should be triggered whenever the need involves searching for similar design patents through an image. For utility model patents, use patentType U and model 3 or 4 through this API. |
| [Design Similarity Search API](docs/data/design-similarity-search.md) | Find similar design-registration candidates from a product image. |
| [Design Registration Details API](docs/data/design-registration-details.md) | Look up design-registration details by ID or primary number. |
| [Trademark Text Detection API](docs/data/data-trademark-text-detection.md) | Screen product titles or descriptions for trademark matches, risk-ranked candidates, jurisdiction coverage and registration evidence. |
| [Trademark Detection Field Reference API](docs/data/data-trademark-text-schema.md) | Retrieve supported jurisdictions, field definitions, detection limits and the current trademark data version at no credit cost. |
| [Print-on-Demand Image IP Search API](docs/data/data-pod-image-tro-detection.md) | Find similar IP for print-on-demand artwork and review similarity scores and any available temporary restraining order case details. |

#### Product & Market Research (2)

| API | Purpose |
|---|---|
| [Mercado Market Intelligence API](docs/data/mercado-market-intelligence-v2.md) | Mercado Market Intelligence public data API. |
| [Mercado Product Selection API](docs/data/mercado-product-selection-v2.md) | Run one of 23 documented Mercado Libre product, category, trend, seller, review, or exchange rate tools. |

#### Amazon Advertising (7)

| API | Purpose |
|---|---|
| [Amazon Ads SP Audience Report API](docs/data/amazon-ads-sp-audience-report.md) | Amazon Ads SP Audience Report using an owned Amazon Ads connection. |
| [Amazon Ads SP Search Impression Share Report API](docs/data/amazon-ads-sp-search-impression-share-report.md) | Amazon Ads SP Search Impression Share Report using an owned Amazon Ads connection. |
| [Amazon Ads SP Insights Report Status API](docs/data/amazon-ads-sp-insights-report-status.md) | Amazon Ads SP Insights Report Status using an owned Amazon Ads connection. |
| [Amazon Ads SP Insights Report Download API](docs/data/amazon-ads-sp-insights-report-download.md) | Amazon Ads SP Insights Report Download using an owned Amazon Ads connection. |
| [Amazon Ads API Access](docs/data/amazon-ads-api-access.md) | Authorize Amazon Ads and inspect owned connections and profiles. |
| [Amazon Ads Reporting API](docs/data/amazon-ads-reporting.md) | Create, poll, and download governed Amazon Ads reports. |
| [Amazon Advertising API](docs/data/amazon-advertising.md) | Run a catalogued Amazon Ads entity operation. |

#### Patent Intelligence (1)

| API | Purpose |
|---|---|
| [Patent Search API](docs/data/patent-search-v2.md) | Search patent publications with a required Analytics query expression. |

#### Reviews & Reputation (11)

| API | Description |
| --- | --- |
| [Trustpilot Business Search API](docs/data/seo-trustpilot-search-v2.md) | Search Trustpilot business profiles with bounded rating and review-count observations. |
| [Trustpilot Business Reviews API](docs/data/seo-trustpilot-reviews-v2.md) | Recent Trustpilot reviews for one business domain, with observed text, rating and time. |
| [Google Business Reviews API](docs/data/seo-google-business-reviews-v2.md) | Bounded Google business review observations. |
| [Google Business Extended Reviews API](docs/data/seo-google-business-extended-reviews-v2.md) | Bounded Google extended business review observations. |
| [Google Shopping Reviews API](docs/data/seo-shopping-reviews-v2.md) | Bounded reviews for a product selected from your Shopping Products result. |
| [Google Business Info API](docs/data/seo-google-business-info-v2.md) | Bounded Google business info observations. |
| [Google Business Updates API](docs/data/seo-google-business-updates-v2.md) | Bounded Google business updates observations. |
| [Tripadvisor Search API](docs/data/seo-tripadvisor-search-v2.md) | Retrieve bounded Nexscope Tripadvisor Search results. |
| [Tripadvisor Reviews API](docs/data/seo-tripadvisor-reviews-v2.md) | Retrieve bounded Nexscope Tripadvisor Reviews results. |
| [Google Hotels Search API](docs/data/seo-google-hotels-search-v2.md) | Retrieve bounded Nexscope Google Hotels Search results. |
| [Google Hotel Info API](docs/data/seo-google-hotel-info-v2.md) | Retrieve bounded Nexscope Google Hotel Info results. |

#### Search Results & Rankings (6)

| API | Description |
| --- | --- |
| [BING Organic SERP API](docs/data/seo-bing-serp-v2.md) | Bounded bing organic search results with observed ranking and source URLs. |
| [BAIDU Organic SERP API](docs/data/seo-baidu-serp-v2.md) | Bounded baidu organic search results with observed ranking and source URLs. |
| [YAHOO Organic SERP API](docs/data/seo-yahoo-serp-v2.md) | Bounded yahoo organic search results with observed ranking and source URLs. |
| [NAVER Organic SERP API](docs/data/seo-naver-serp-v2.md) | Bounded naver organic search results with observed ranking and source URLs. |
| [SEZNAM Organic SERP API](docs/data/seo-seznam-serp-v2.md) | Bounded seznam organic search results with observed ranking and source URLs. |
| [SERP AI Summary API](docs/data/seo-serp-ai-summary-v2.md) | Retrieve bounded Nexscope SERP AI Summary results. |

#### Pages & Websites (5)

| API | Description |
| --- | --- |
| [Chrome UX Report](docs/data/chrome-ux-report.md) | Look up mobile real-user Core Web Vitals for a public page. |
| [Domain Technologies API](docs/data/seo-domain-technologies-v2.md) | Bounded technology observations for one public domain. |
| [Web Brand Mentions API](docs/data/seo-web-brand-mentions-v2.md) | Bounded Web Brand Mentions observations. |
| [Domains by Technology API](docs/data/seo-domains-by-technology-v2.md) | Bounded Domains by Technology observations. |
| [Domain Whois Overview API](docs/data/seo-domain-whois-v2.md) | Bounded Domain Whois Overview observations. |

#### Social Media Data (1)

| API | Description |
| --- | --- |
| [GitHub Repository Search](docs/data/social-github-repository-search.md) | GitHub Repository Search |

#### Public Social Media Research (15)

| API | Purpose |
|---|---|
| [Facebook Engagement Statistics API](docs/data/data-facebook-engagement-stats.md) | Read engagement metrics for a public Facebook item. The provider typically meters one valid statistics object. |
| [Instagram Engagement Statistics API](docs/data/data-instagram-engagement-stats.md) | Read engagement metrics for a public Instagram item. The provider typically meters one valid statistics object. |
| [Pinterest Pin Comments API](docs/data/data-pinterest-pin-comments.md) | Read comments and their continuation cursor for a public Pin. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge. |
| [Pinterest Profile Details API](docs/data/data-pinterest-profile.md) | Read the profile of a public Pinterest account. The provider typically meters one valid profile. See the receipt for any included records. |
| [Pinterest Engagement Statistics API](docs/data/data-pinterest-engagement-stats.md) | Read engagement metrics for a public Pinterest item. The provider typically meters one valid statistics object. |
| [Reddit User Profile API](docs/data/data-reddit-user-profile.md) | Look up public Reddit account details and activity metadata. The provider typically meters one valid profile. See the receipt for any included records. |
| [Reddit Engagement Statistics API](docs/data/data-reddit-engagement-stats.md) | Read engagement metrics for a public Reddit item. The provider typically meters one valid statistics object. |
| [Reddit User Activity API](docs/data/data-reddit-user-activity.md) | Read public submissions or comments from a Reddit account. The provider meters the valid records returned for this request. Each continuation is a separate query. |
| [Threads Engagement Statistics API](docs/data/data-threads-engagement-stats.md) | Read engagement metrics for a public Threads item. The provider typically meters one valid statistics object. |
| [TikTok Engagement Statistics API](docs/data/data-tiktok-engagement-stats.md) | Read engagement metrics for a public TikTok item. The provider typically meters one valid statistics object. |
| [Trustpilot Business Reviews API](docs/data/data-trustpilot-business-reviews.md) | Read public business reviews with rating, language, date and topic filters. The provider meters returned reviews or comments and eligible replies. Total comment count does not determine the current charge. |
| [Trustpilot Business Profile API](docs/data/data-trustpilot-business-profile.md) | Look up a business profile, rating and review topics. The provider typically meters one valid profile. See the receipt for any included records. |
| [Trustpilot Business Search API](docs/data/data-trustpilot-business-search.md) | Find reviewed businesses by keyword. The provider meters the valid records returned for this request. Each continuation is a separate query. |
| [X Engagement Statistics API](docs/data/data-x-engagement-stats.md) | Read engagement metrics for a public X item. The provider typically meters one valid statistics object. |
| [YouTube Engagement Statistics API](docs/data/data-youtube-engagement-stats.md) | Read engagement metrics for a public YouTube item. The provider typically meters one valid statistics object. |

### Creative APIs — 53

#### Image Generation Models (7)

| API | Purpose |
|---|---|
| [Nano Banana Image Generation](docs/creative/banana-image-generation.md) | Generate ecommerce images with the BANANA model. |
| [Nano Banana Pro Image Generation](docs/creative/banana-pro-image-generation.md) | Generate ecommerce images with the BANANA_PRO model. |
| [Nano Banana 2 Image Generation](docs/creative/banana-2-image-generation.md) | Generate ecommerce images with the BANANA_2 model. |
| [Nano Banana 2 Lite Image Generation](docs/creative/banana-2-lite-image-generation.md) | Generate ecommerce images with the BANANA_2_LITE model. |
| [Wan 2.7 Image Generation](docs/creative/wan-2-7-image-generation.md) | Generate ecommerce images with the WAN2_7 model. |
| [Seedream 5 Pro Image Generation](docs/creative/seedream-5-pro-image-generation.md) | Generate ecommerce images with the SEEDREAM5_PRO model. |
| [GPT Image 2 Generation](docs/creative/gpt-image-2-generation.md) | Generate ecommerce images with the GPT_2_IMAGE model. |

#### Video Generation Models (12)

| API | Purpose |
|---|---|
| [Seedance 2.0 Video Generation](docs/creative/seedance-2-0-video-generation.md) | Generate ecommerce videos with the seedance-2-0 model. |
| [Seedance 2.0 Fast Video Generation](docs/creative/seedance-2-0-fast-video-generation.md) | Generate ecommerce videos with the seedance-2-0-fast model. |
| [Seedance 2.0 Mini Video Generation](docs/creative/seedance-2-0-mini-video-generation.md) | Generate ecommerce videos with the seedance-2-0-mini model. |
| [Seedance 2.5 Video Generation](docs/creative/seedance-2-5-video-generation.md) | Generate ecommerce videos with the seedance-2-5 model. |
| [Kling 2.6 Video Generation](docs/creative/kling-2-6-video-generation.md) | Generate ecommerce videos with the kling-v2-6 model. |
| [Kling 3 Omni Video Generation](docs/creative/kling-3-omni-video-generation.md) | Generate ecommerce videos with the kling-v3-omni model. |
| [Wan 2.6 Video Generation](docs/creative/wan-2-6-video-generation.md) | Generate ecommerce videos with the wan-2-6 model. |
| [Hailuo 2.3 Video Generation](docs/creative/hailuo-2-3-video-generation.md) | Generate ecommerce videos with the hailuo-2-3 model. |
| [Happy Horse 2 Video Generation](docs/creative/happy-horse-2-video-generation.md) | Generate ecommerce videos with the happyhorse-v2 model. |
| [Wan 3 Video Generation](docs/creative/wan-3-video-generation.md) | Generate ecommerce videos with the wan3 model. |
| [MiniMax H3 Video Generation](docs/creative/minimax-h3-video-generation.md) | Generate ecommerce videos with the minimax-h3 model. |
| [MiniMax H3 Lite Video Generation](docs/creative/minimax-h3-lite-video-generation.md) | Generate ecommerce videos with the minimax-h3-lite model. |

#### Multimodal AI (34)

| API | Purpose |
|---|---|
| [AI Model Swap API](docs/creative/ai-model-swap.md) | Swap an ecommerce product image onto a target model. |
| [AI Model Swap API 2.0](docs/creative/ai-model-swap-2-0.md) | Swap a product image onto a fixed model reference. |
| [AI Model Scene & Background Replacement API](docs/creative/ai-model-scene-background-replacement.md) | Place a model image into a new scene. |
| [AI Clothes Changer API for Tops & Bottoms](docs/creative/ai-clothes-changer-for-tops-bottoms.md) | Generate try-on images for separate upper and lower garments. |
| [AI Suit Virtual Try-On API](docs/creative/ai-suit-virtual-try-on.md) | Generate try-on images for one-piece outfits. |
| [Virtual Try-On API](docs/creative/virtual-try-on.md) | Place a product naturally onto a person or model image. |
| [Product Replacement API](docs/creative/product-replacement.md) | Replace a product region in an ecommerce image. |
| [Product Scene Variations API](docs/creative/product-scene-variations.md) | Create scene variations from an image. |
| [AI Background Generator API](docs/creative/ai-background-generator.md) | Generate an ecommerce scene image from a prompt. |
| [Similar Image Variations API](docs/creative/similar-image-variations.md) | Create similar image variations. |
| [Background Remover API](docs/creative/background-remover.md) | Automatically remove image background. |
| [Fine Cutout Image Segmentation API](docs/creative/fine-cutout-image-segmentation.md) | Create a fine cutout task and return the completed result. |
| [Image Upscale API](docs/creative/image-upscale.md) | Upscale and enhance an image. |
| [Smart Image Outpainting API](docs/creative/smart-image-outpainting.md) | Expand an image canvas with AI. |
| [Image Translation API](docs/creative/image-translation.md) | Translate text inside an image. |
| [AI Hand Repair API](docs/creative/ai-hand-repair.md) | Repair distorted hands in an image. |
| [Image Inpainting API](docs/creative/image-inpainting.md) | Redraw a masked image area. |
| [Print & Pattern Extraction API](docs/creative/print-pattern-extraction.md) | Extract printed artwork from an image. |
| [Object Eraser & Image Object Removal API](docs/creative/object-eraser-image-object-removal.md) | Erase masked objects from an image. |
| [Jewelry Text Design API](docs/creative/jewelry-text-design.md) | Generate linked text for jewelry or accessory designs. |
| [Handheld Product Mockup API](docs/creative/handheld-product-mockup.md) | Place a product in a hand-held scene. |
| [Image Captioning API](docs/creative/image-captioning.md) | Create an image prompt extraction task and return the completed result. |
| [Product Image Enhancement API](docs/creative/product-image-enhancement.md) | Retouch a product image. |
| [Image Text Editing API](docs/creative/image-text-editing.md) | Remove or edit text from an image. |
| [Smart Image Edit & Manipulation API v3](docs/creative/smart-image-edit-manipulation-v3.md) | Edit an image using an instruction prompt. |
| [Smart Multi-Image Editing API v3](docs/creative/smart-multi-image-editing-v3.md) | Fuse multiple images with an instruction prompt. |
| [White Background Product Image API](docs/creative/whitebg-image.md) | Generate a square white-background product image from reference photos. |
| [AI Video Reclone API](docs/creative/ai-video-reclone.md) | Recreate a product marketing video from references. |
| [AI Product Marketing Image Set API v4](docs/creative/ai-product-marketing-image-set-v4.md) | Generate product marketing image sets. |
| [AI Apparel Image Set & Photography API v3](docs/creative/ai-apparel-image-set-photography-v3.md) | Generate apparel marketing image sets. |
| [AI Model Pose Generation API](docs/creative/ai-model-pose-generation.md) | Create new pose variants for a model image. |
| [Sales Talking Video API](docs/creative/sales-talking-video.md) | Generate a talking sales video. |
| [Product Logo Detection & Removal API](docs/creative/product-logo-detection-removal.md) | Detect and remove product logos. |
| [One-Click Image Recoloring API v2](docs/creative/one-click-image-recoloring-v2.md) | Change product colors in an image. |

### Amazon Selling Partner API (159)

These tools use an owned Seller Central connection where required. The JSON examples use fictional values, and each successful call costs 10 credits.

| API | Endpoint |
|---|---|
| [Amazon SP-API POST /aplus/2020-11-01/media](docs/data/amazon-sp-api-aplus-create-media.md) | `POST /spapi/createMedia` |
| [Amazon SP-API POST /aplus/2020-11-01/contentDocuments](docs/data/amazon-sp-api-aplus-createcontentdocument.md) | `POST /spapi/createContentDocument` |
| [Amazon SP-API GET /aplus/2020-11-01/media/{mediaId}](docs/data/amazon-sp-api-aplus-get-media.md) | `POST /spapi/getMedia` |
| [Amazon SP-API GET /aplus/2020-11-01/contentDocuments/{contentReferenceKey}](docs/data/amazon-sp-api-aplus-getcontentdocument.md) | `POST /spapi/getContentDocument` |
| [Amazon SP-API GET /aplus/2020-11-01/contentDocuments/{contentReferenceKey}/asins](docs/data/amazon-sp-api-aplus-listcontentdocumentasinrelations.md) | `POST /spapi/listContentDocumentAsinRelations` |
| [Amazon SP-API POST /aplus/2020-11-01/contentDocuments/{contentReferenceKey}/approvalSubmissions](docs/data/amazon-sp-api-aplus-postcontentdocumentapprovalsubmission.md) | `POST /spapi/postContentDocumentApprovalSubmission` |
| [Amazon SP-API POST /aplus/2020-11-01/contentDocuments/{contentReferenceKey}/asins](docs/data/amazon-sp-api-aplus-postcontentdocumentasinrelations.md) | `POST /spapi/postContentDocumentAsinRelations` |
| [Amazon SP-API POST /aplus/2020-11-01/contentDocuments/{contentReferenceKey}/suspendSubmissions](docs/data/amazon-sp-api-aplus-postcontentdocumentsuspendsubmission.md) | `POST /spapi/postContentDocumentSuspendSubmission` |
| [Amazon SP-API GET /aplus/2020-11-01/contentDocuments](docs/data/amazon-sp-api-aplus-searchcontentdocuments.md) | `POST /spapi/searchContentDocuments` |
| [Amazon SP-API GET /aplus/2020-11-01/contentPublishRecords](docs/data/amazon-sp-api-aplus-searchcontentpublishrecords.md) | `POST /spapi/searchContentPublishRecords` |
| [Amazon SP-API POST /aplus/2020-11-01/contentDocuments/{contentReferenceKey}](docs/data/amazon-sp-api-aplus-updatecontentdocument.md) | `POST /spapi/updateContentDocument` |
| [Amazon SP-API POST /aplus/2020-11-01/contentAsinValidations](docs/data/amazon-sp-api-aplus-validatecontentdocumentasinrelations.md) | `POST /spapi/validateContentDocumentAsinRelations` |
| [Amazon Seller: authorize](docs/data/amazon-sp-api-auth-authorize.md) | `POST /spapi/authorize` |
| [Amazon Seller: connection status](docs/data/amazon-sp-api-auth-connection-status.md) | `POST /spapi/connectionStatus` |
| [Amazon Seller: disconnect](docs/data/amazon-sp-api-auth-disconnect.md) | `POST /spapi/disconnect` |
| [Amazon Seller: list connections](docs/data/amazon-sp-api-auth-list-connections.md) | `POST /spapi/listConnections` |
| [Amazon Seller: refresh connection](docs/data/amazon-sp-api-auth-refresh-connection.md) | `POST /spapi/refreshConnection` |
| [Amazon SP-API GET /catalog/2020-12-01/items/{asin}](docs/data/amazon-sp-api-catalog-getcatalogitem-2020-12-01.md) | `POST /spapi/getCatalogItemV20201201` |
| [Amazon SP-API GET /catalog/2022-04-01/items/{asin}](docs/data/amazon-sp-api-catalog-getcatalogitem-2022-04-01.md) | `POST /spapi/getCatalogItemV20220401` |
| [Amazon SP-API GET /catalog/v0/categories](docs/data/amazon-sp-api-catalog-listcatalogcategories.md) | `POST /spapi/listCatalogCategories` |
| [Amazon SP-API GET /catalog/2020-12-01/items](docs/data/amazon-sp-api-catalog-searchcatalogitems-2020-12-01.md) | `POST /spapi/searchCatalogItemsV20201201` |
| [Amazon SP-API GET /catalog/2022-04-01/items](docs/data/amazon-sp-api-catalog-searchcatalogitems-2022-04-01.md) | `POST /spapi/searchCatalogItemsV20220401` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/browseNodes/{browseNodeId}/returns/topics](docs/data/amazon-sp-api-customer-feedback-getbrowsenodereturntopics.md) | `POST /spapi/getBrowseNodeReturnTopics` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/browseNodes/{browseNodeId}/returns/trends](docs/data/amazon-sp-api-customer-feedback-getbrowsenodereturntrends.md) | `POST /spapi/getBrowseNodeReturnTrends` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/browseNodes/{browseNodeId}/reviews/topics](docs/data/amazon-sp-api-customer-feedback-getbrowsenodereviewtopics.md) | `POST /spapi/getBrowseNodeReviewTopics` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/browseNodes/{browseNodeId}/reviews/trends](docs/data/amazon-sp-api-customer-feedback-getbrowsenodereviewtrends.md) | `POST /spapi/getBrowseNodeReviewTrends` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/items/{asin}/browseNode](docs/data/amazon-sp-api-customer-feedback-getitembrowsenode.md) | `POST /spapi/getItemBrowseNode` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/items/{asin}/reviews/topics](docs/data/amazon-sp-api-customer-feedback-getitemreviewtopics.md) | `POST /spapi/getItemReviewTopics` |
| [Amazon SP-API GET /customerFeedback/2024-06-01/items/{asin}/reviews/trends](docs/data/amazon-sp-api-customer-feedback-getitemreviewtrends.md) | `POST /spapi/getItemReviewTrends` |
| [Amazon SP-API GET /fba/inbound/v1/eligibility/itemPreview](docs/data/amazon-sp-api-eligibility-get-item-eligibility-preview.md) | `POST /spapi/getItemEligibilityPreview` |
| [Amazon SP-API POST /externalFulfillment/inventory/2024-09-11/inventories](docs/data/amazon-sp-api-external-fulfillment-batch-inventory.md) | `POST /spapi/batchInventory` |
| [Amazon SP-API POST /externalFulfillment/2024-09-11/shipments/{shipmentId}/packages](docs/data/amazon-sp-api-external-fulfillment-create-packages.md) | `POST /spapi/createPackages` |
| [Amazon SP-API POST /externalFulfillment/2024-09-11/shipments/{shipmentId}/invoice](docs/data/amazon-sp-api-external-fulfillment-generate-invoice.md) | `POST /spapi/generateInvoice` |
| [Amazon SP-API PUT /externalFulfillment/2024-09-11/shipments/{shipmentId}/shipLabels](docs/data/amazon-sp-api-external-fulfillment-generate-ship-labels.md) | `POST /spapi/generateShipLabels` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/returns/{returnId}](docs/data/amazon-sp-api-external-fulfillment-get-return.md) | `POST /spapi/getReturn` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/shipments/{shipmentId}](docs/data/amazon-sp-api-external-fulfillment-get-shipment.md) | `POST /spapi/externalFulfillmentGetShipment` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/shipments](docs/data/amazon-sp-api-external-fulfillment-get-shipments.md) | `POST /spapi/getShipments` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/returns](docs/data/amazon-sp-api-external-fulfillment-list-returns.md) | `POST /spapi/listReturns` |
| [Amazon SP-API POST /externalFulfillment/2024-09-11/shipments/{shipmentId}](docs/data/amazon-sp-api-external-fulfillment-process-shipment.md) | `POST /spapi/processShipment` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/shipments/{shipmentId}/invoice](docs/data/amazon-sp-api-external-fulfillment-retrieve-invoice.md) | `POST /spapi/retrieveInvoice` |
| [Amazon SP-API GET /externalFulfillment/2024-09-11/shipments/{shipmentId}/shippingOptions](docs/data/amazon-sp-api-external-fulfillment-retrieve-shipping-options.md) | `POST /spapi/retrieveShippingOptions` |
| [Amazon SP-API PUT /externalFulfillment/2024-09-11/shipments/{shipmentId}/packages/{packageId}](docs/data/amazon-sp-api-external-fulfillment-update-package.md) | `POST /spapi/externalFulfillmentUpdatePackage` |
| [Amazon SP-API PATCH /externalFulfillment/2024-09-11/shipments/{shipmentId}/packages/{packageId}](docs/data/amazon-sp-api-external-fulfillment-update-package-status.md) | `POST /spapi/updatePackageStatus` |
| [Amazon SP-API DELETE /feeds/2021-06-30/feeds/{feedId}](docs/data/amazon-sp-api-feeds-cancelfeed.md) | `POST /spapi/cancelFeed` |
| [Amazon SP-API POST /feeds/2021-06-30/feeds](docs/data/amazon-sp-api-feeds-createfeed.md) | `POST /spapi/createFeed` |
| [Amazon SP-API POST /feeds/2021-06-30/documents](docs/data/amazon-sp-api-feeds-createfeeddocument.md) | `POST /spapi/createFeedDocument` |
| [Amazon SP-API GET /feeds/2021-06-30/feeds/{feedId}](docs/data/amazon-sp-api-feeds-getfeed.md) | `POST /spapi/getFeed` |
| [Amazon SP-API GET /feeds/2021-06-30/documents/{feedDocumentId}](docs/data/amazon-sp-api-feeds-getfeeddocument.md) | `POST /spapi/getFeedDocument` |
| [Amazon SP-API GET /feeds/2021-06-30/feeds](docs/data/amazon-sp-api-feeds-getfeeds.md) | `POST /spapi/getFeeds` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/cancellation](docs/data/amazon-sp-api-inbound-cancel-inbound-plan.md) | `POST /spapi/cancelInboundPlan` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/selfShipAppointmentCancellation](docs/data/amazon-sp-api-inbound-cancel-self-ship-appointment.md) | `POST /spapi/cancelSelfShipAppointment` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/deliveryWindowOptions/{deliveryWindowOptionId}/confirmation](docs/data/amazon-sp-api-inbound-confirm-delivery-window-options.md) | `POST /spapi/confirmDeliveryWindowOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingOptions/{packingOptionId}/confirmation](docs/data/amazon-sp-api-inbound-confirm-packing-option.md) | `POST /spapi/confirmPackingOption` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/placementOptions/{placementOptionId}/confirmation](docs/data/amazon-sp-api-inbound-confirm-placement-option.md) | `POST /spapi/confirmPlacementOption` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/contentUpdatePreviews/{contentUpdatePreviewId}/confirmation](docs/data/amazon-sp-api-inbound-confirm-shipment-content-update-preview.md) | `POST /spapi/confirmShipmentContentUpdatePreview` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/transportationOptions/confirmation](docs/data/amazon-sp-api-inbound-confirm-transportation-options.md) | `POST /spapi/confirmTransportationOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans](docs/data/amazon-sp-api-inbound-create-inbound-plan.md) | `POST /spapi/createInboundPlan` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/items/labels](docs/data/amazon-sp-api-inbound-create-marketplace-item-labels.md) | `POST /spapi/createMarketplaceItemLabels` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/deliveryWindowOptions](docs/data/amazon-sp-api-inbound-generate-delivery-window-options.md) | `POST /spapi/generateDeliveryWindowOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingOptions](docs/data/amazon-sp-api-inbound-generate-packing-options.md) | `POST /spapi/generatePackingOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/placementOptions](docs/data/amazon-sp-api-inbound-generate-placement-options.md) | `POST /spapi/generatePlacementOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/selfShipAppointmentSlots](docs/data/amazon-sp-api-inbound-generate-self-ship-appointment-slots.md) | `POST /spapi/generateSelfShipAppointmentSlots` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/contentUpdatePreviews](docs/data/amazon-sp-api-inbound-generate-shipment-content-update-previews.md) | `POST /spapi/generateShipmentContentUpdatePreviews` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/transportationOptions](docs/data/amazon-sp-api-inbound-generate-transportation-options.md) | `POST /spapi/generateTransportationOptions` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/deliveryChallanDocument](docs/data/amazon-sp-api-inbound-get-delivery-challan-document.md) | `POST /spapi/getDeliveryChallanDocument` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/operations/{operationId}](docs/data/amazon-sp-api-inbound-get-inbound-operation-status.md) | `POST /spapi/getInboundOperationStatus` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}](docs/data/amazon-sp-api-inbound-get-inbound-plan.md) | `POST /spapi/getInboundPlan` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/selfShipAppointmentSlots](docs/data/amazon-sp-api-inbound-get-self-ship-appointment-slots.md) | `POST /spapi/getSelfShipAppointmentSlots` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}](docs/data/amazon-sp-api-inbound-get-shipment.md) | `POST /spapi/inboundGetShipment` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/contentUpdatePreviews/{contentUpdatePreviewId}](docs/data/amazon-sp-api-inbound-get-shipment-content-update-preview.md) | `POST /spapi/getShipmentContentUpdatePreview` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/deliveryWindowOptions](docs/data/amazon-sp-api-inbound-list-delivery-window-options.md) | `POST /spapi/listDeliveryWindowOptions` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/boxes](docs/data/amazon-sp-api-inbound-list-inbound-plan-boxes.md) | `POST /spapi/listInboundPlanBoxes` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/items](docs/data/amazon-sp-api-inbound-list-inbound-plan-items.md) | `POST /spapi/listInboundPlanItems` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/pallets](docs/data/amazon-sp-api-inbound-list-inbound-plan-pallets.md) | `POST /spapi/listInboundPlanPallets` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans](docs/data/amazon-sp-api-inbound-list-inbound-plans.md) | `POST /spapi/listInboundPlans` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/items/compliance](docs/data/amazon-sp-api-inbound-list-item-compliance-details.md) | `POST /spapi/listItemComplianceDetails` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingGroups/{packingGroupId}/boxes](docs/data/amazon-sp-api-inbound-list-packing-group-boxes.md) | `POST /spapi/listPackingGroupBoxes` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingGroups/{packingGroupId}/items](docs/data/amazon-sp-api-inbound-list-packing-group-items.md) | `POST /spapi/listPackingGroupItems` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingOptions](docs/data/amazon-sp-api-inbound-list-packing-options.md) | `POST /spapi/listPackingOptions` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/placementOptions](docs/data/amazon-sp-api-inbound-list-placement-options.md) | `POST /spapi/listPlacementOptions` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/items/prepDetails](docs/data/amazon-sp-api-inbound-list-prep-details.md) | `POST /spapi/listPrepDetails` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/boxes](docs/data/amazon-sp-api-inbound-list-shipment-boxes.md) | `POST /spapi/listShipmentBoxes` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/contentUpdatePreviews](docs/data/amazon-sp-api-inbound-list-shipment-content-update-previews.md) | `POST /spapi/listShipmentContentUpdatePreviews` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/items](docs/data/amazon-sp-api-inbound-list-shipment-items.md) | `POST /spapi/listShipmentItems` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/pallets](docs/data/amazon-sp-api-inbound-list-shipment-pallets.md) | `POST /spapi/listShipmentPallets` |
| [Amazon SP-API GET /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/transportationOptions](docs/data/amazon-sp-api-inbound-list-transportation-options.md) | `POST /spapi/listTransportationOptions` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/selfShipAppointmentSlots/{slotId}/schedule](docs/data/amazon-sp-api-inbound-schedule-self-ship-appointment.md) | `POST /spapi/scheduleSelfShipAppointment` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/packingInformation](docs/data/amazon-sp-api-inbound-set-packing-information.md) | `POST /spapi/setPackingInformation` |
| [Amazon SP-API POST /inbound/fba/2024-03-20/items/prepDetails](docs/data/amazon-sp-api-inbound-set-prep-details.md) | `POST /spapi/setPrepDetails` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/name](docs/data/amazon-sp-api-inbound-update-inbound-plan-name.md) | `POST /spapi/updateInboundPlanName` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/items/compliance](docs/data/amazon-sp-api-inbound-update-item-compliance-details.md) | `POST /spapi/updateItemComplianceDetails` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/name](docs/data/amazon-sp-api-inbound-update-shipment-name.md) | `POST /spapi/updateShipmentName` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/sourceAddress](docs/data/amazon-sp-api-inbound-update-shipment-source-address.md) | `POST /spapi/updateShipmentSourceAddress` |
| [Amazon SP-API PUT /inbound/fba/2024-03-20/inboundPlans/{inboundPlanId}/shipments/{shipmentId}/trackingDetails](docs/data/amazon-sp-api-inbound-update-shipment-tracking-details.md) | `POST /spapi/updateShipmentTrackingDetails` |
| [Amazon SP-API GET /fba/inbound/v0/shipments/{shipmentId}/billOfLading](docs/data/amazon-sp-api-inbound-v0-get-bill-of-lading.md) | `POST /spapi/getBillOfLading` |
| [Amazon SP-API GET /fba/inbound/v0/shipments/{shipmentId}/labels](docs/data/amazon-sp-api-inbound-v0-get-labels.md) | `POST /spapi/getLabels` |
| [Amazon SP-API GET /fba/inbound/v0/prepInstructions](docs/data/amazon-sp-api-inbound-v0-get-prep-instructions.md) | `POST /spapi/getPrepInstructions` |
| [Amazon SP-API GET /fba/inbound/v0/shipmentItems](docs/data/amazon-sp-api-inbound-v0-get-shipment-items.md) | `POST /spapi/getShipmentItems` |
| [Amazon SP-API GET /fba/inbound/v0/shipments/{shipmentId}/items](docs/data/amazon-sp-api-inbound-v0-get-shipment-items-by-shipment-id.md) | `POST /spapi/getShipmentItemsByShipmentId` |
| [Amazon SP-API GET /fba/inbound/v0/shipments](docs/data/amazon-sp-api-inbound-v0-get-shipments-v0.md) | `POST /spapi/getShipmentsV0` |
| [Amazon SP-API POST /fba/inventory/v1/items/inventory](docs/data/amazon-sp-api-inventory-add-inventory.md) | `POST /spapi/addInventory` |
| [Amazon SP-API POST /fba/inventory/v1/items](docs/data/amazon-sp-api-inventory-create-inventory-item.md) | `POST /spapi/createInventoryItem` |
| [Amazon SP-API DELETE /fba/inventory/v1/items/{sellerSku}](docs/data/amazon-sp-api-inventory-delete-inventory-item.md) | `POST /spapi/deleteInventoryItem` |
| [Amazon SP-API GET /fba/inventory/v1/summaries](docs/data/amazon-sp-api-inventory-get-inventory-summaries.md) | `POST /spapi/getInventorySummaries` |
| [Amazon SP-API GET /finances/invoices/2026-06-25/invoices](docs/data/amazon-sp-api-invoices-get-invoice-headers.md) | `POST /spapi/getInvoiceHeaders` |
| [Amazon SP-API DELETE /listings/2021-08-01/items/{sellerId}/{sku}](docs/data/amazon-sp-api-listings-deletelistingsitem.md) | `POST /spapi/deleteListingsItem` |
| [Amazon SP-API GET /listings/2021-08-01/items/{sellerId}/{sku}](docs/data/amazon-sp-api-listings-getlistingsitem.md) | `POST /spapi/getListingsItem` |
| [Amazon SP-API GET /listings/2021-08-01/restrictions](docs/data/amazon-sp-api-listings-getlistingsrestrictions.md) | `POST /spapi/getListingsRestrictions` |
| [Amazon SP-API PATCH /listings/2021-08-01/items/{sellerId}/{sku}](docs/data/amazon-sp-api-listings-patchlistingsitem.md) | `POST /spapi/patchListingsItem` |
| [Amazon SP-API PUT /listings/2021-08-01/items/{sellerId}/{sku}](docs/data/amazon-sp-api-listings-putlistingsitem.md) | `POST /spapi/putListingsItem` |
| [Amazon SP-API GET /listings/2021-08-01/items/{sellerId}](docs/data/amazon-sp-api-listings-searchlistingsitems.md) | `POST /spapi/searchListingsItems` |
| [Amazon SP-API POST /orders/v0/orders/{orderId}/shipmentConfirmation](docs/data/amazon-sp-api-orders-confirmshipment.md) | `POST /spapi/confirmShipment` |
| [Amazon SP-API GET /orders/2026-01-01/orders/{orderId}](docs/data/amazon-sp-api-orders-getorder-3.md) | `POST /spapi/getorder3` |
| [Amazon SP-API GET /orders/v0/orders/{orderId}/address](docs/data/amazon-sp-api-orders-getorderaddress.md) | `POST /spapi/getOrderAddress` |
| [Amazon SP-API GET /orders/v0/orders/{orderId}/buyerInfo](docs/data/amazon-sp-api-orders-getorderbuyerinfo.md) | `POST /spapi/getOrderBuyerInfo` |
| [Amazon SP-API GET /orders/v0/orders/{orderId}/orderItems](docs/data/amazon-sp-api-orders-getorderitems.md) | `POST /spapi/getOrderItems` |
| [Amazon SP-API GET /orders/v0/orders/{orderId}/orderItems/buyerInfo](docs/data/amazon-sp-api-orders-getorderitemsbuyerinfo.md) | `POST /spapi/getOrderItemsBuyerInfo` |
| [Amazon SP-API GET /orders/v0/orders/{orderId}/regulatedInfo](docs/data/amazon-sp-api-orders-getorderregulatedinfo.md) | `POST /spapi/getOrderRegulatedInfo` |
| [Amazon SP-API GET /orders/2026-01-01/orders](docs/data/amazon-sp-api-orders-searchorders.md) | `POST /spapi/searchOrders` |
| [Amazon SP-API POST /orders/v0/orders/{orderId}/shipment](docs/data/amazon-sp-api-orders-updateshipmentstatus.md) | `POST /spapi/updateShipmentStatus` |
| [Amazon SP-API PATCH /orders/v0/orders/{orderId}/regulatedInfo](docs/data/amazon-sp-api-orders-updateverificationstatus.md) | `POST /spapi/updateVerificationStatus` |
| [Amazon SP-API PUT /fulfillment/outbound/2026-07-04/orders/{orderId}/cancel](docs/data/amazon-sp-api-outbound-2026-cancel-order.md) | `POST /spapi/cancelOrder` |
| [Amazon SP-API POST /fulfillment/outbound/2026-07-04/orders](docs/data/amazon-sp-api-outbound-2026-create-order.md) | `POST /spapi/createOrder` |
| [Amazon SP-API POST /fulfillment/outbound/2026-07-04/offers](docs/data/amazon-sp-api-outbound-2026-get-offers.md) | `POST /spapi/getOffers` |
| [Amazon SP-API GET /fulfillment/outbound/2026-07-04/orders/{orderId}](docs/data/amazon-sp-api-outbound-2026-get-order.md) | `POST /spapi/getOrder` |
| [Amazon SP-API POST /fulfillment/outbound/2026-07-04/previews](docs/data/amazon-sp-api-outbound-2026-get-order-preview.md) | `POST /spapi/getOrderPreview` |
| [Amazon SP-API GET /fulfillment/outbound/2026-07-04/orders](docs/data/amazon-sp-api-outbound-2026-list-orders.md) | `POST /spapi/listOrders` |
| [Amazon SP-API PUT /fulfillment/outbound/2026-07-04/orders/{orderId}](docs/data/amazon-sp-api-outbound-2026-update-order.md) | `POST /spapi/updateOrder` |
| [Amazon SP-API PUT /fulfillment/outbound/2026-07-04/orders/{orderId}/status](docs/data/amazon-sp-api-outbound-2026-update-order-status.md) | `POST /spapi/updateOrderStatus` |
| [Amazon SP-API PUT /fulfillment/outbound/2026-07-04/orders/{orderId}/packages/{packageId}](docs/data/amazon-sp-api-outbound-2026-update-package.md) | `POST /spapi/outbound2026UpdatePackage` |
| [Amazon SP-API PUT /fba/outbound/2020-07-01/fulfillmentOrders/{sellerFulfillmentOrderId}/cancel](docs/data/amazon-sp-api-outbound-cancel-fulfillment-order.md) | `POST /spapi/cancelFulfillmentOrder` |
| [Amazon SP-API POST /fba/outbound/2020-07-01/fulfillmentOrders](docs/data/amazon-sp-api-outbound-create-fulfillment-order.md) | `POST /spapi/createFulfillmentOrder` |
| [Amazon SP-API PUT /fba/outbound/2020-07-01/fulfillmentOrders/{sellerFulfillmentOrderId}/return](docs/data/amazon-sp-api-outbound-create-fulfillment-return.md) | `POST /spapi/createFulfillmentReturn` |
| [Amazon SP-API POST /fba/outbound/2020-07-01/deliveryOffers](docs/data/amazon-sp-api-outbound-delivery-offers.md) | `POST /spapi/deliveryOffers` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/features/inventory/{featureName}](docs/data/amazon-sp-api-outbound-get-feature-inventory.md) | `POST /spapi/getFeatureInventory` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/features/inventory/{featureName}/{sellerSku}](docs/data/amazon-sp-api-outbound-get-feature-sku.md) | `POST /spapi/getFeatureSKU` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/features](docs/data/amazon-sp-api-outbound-get-features.md) | `POST /spapi/getFeatures` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/fulfillmentOrders/{sellerFulfillmentOrderId}](docs/data/amazon-sp-api-outbound-get-fulfillment-order.md) | `POST /spapi/getFulfillmentOrder` |
| [Amazon SP-API POST /fba/outbound/2020-07-01/fulfillmentOrders/preview](docs/data/amazon-sp-api-outbound-get-fulfillment-preview.md) | `POST /spapi/getFulfillmentPreview` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/tracking](docs/data/amazon-sp-api-outbound-get-package-tracking-details.md) | `POST /spapi/getPackageTrackingDetails` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/fulfillmentOrders](docs/data/amazon-sp-api-outbound-list-all-fulfillment-orders.md) | `POST /spapi/listAllFulfillmentOrders` |
| [Amazon SP-API GET /fba/outbound/2020-07-01/returnReasonCodes](docs/data/amazon-sp-api-outbound-list-return-reason-codes.md) | `POST /spapi/listReturnReasonCodes` |
| [Amazon SP-API PUT /fba/outbound/2020-07-01/fulfillmentOrders/{sellerFulfillmentOrderId}/status](docs/data/amazon-sp-api-outbound-submit-fulfillment-order-status-update.md) | `POST /spapi/submitFulfillmentOrderStatusUpdate` |
| [Amazon SP-API PUT /fba/outbound/2020-07-01/fulfillmentOrders/{sellerFulfillmentOrderId}](docs/data/amazon-sp-api-outbound-update-fulfillment-order.md) | `POST /spapi/updateFulfillmentOrder` |
| [Amazon SP-API GET /products/pricing/v0/competitivePrice](docs/data/amazon-sp-api-pricing-getcompetitivepricing.md) | `POST /spapi/getCompetitivePricing` |
| [Amazon SP-API POST /batches/products/pricing/2022-05-01/items/competitiveSummary](docs/data/amazon-sp-api-pricing-getcompetitivesummary.md) | `POST /spapi/getCompetitiveSummary` |
| [Amazon SP-API POST /batches/products/pricing/2022-05-01/offer/featuredOfferExpectedPrice](docs/data/amazon-sp-api-pricing-getfeaturedofferexpectedpricebatch.md) | `POST /spapi/getFeaturedOfferExpectedPriceBatch` |
| [Amazon SP-API GET /products/pricing/v0/items/{Asin}/offers](docs/data/amazon-sp-api-pricing-getitemoffers.md) | `POST /spapi/getItemOffers` |
| [Amazon SP-API POST /batches/products/pricing/v0/itemOffers](docs/data/amazon-sp-api-pricing-getitemoffersbatch.md) | `POST /spapi/getItemOffersBatch` |
| [Amazon SP-API GET /products/pricing/v0/listings/{SellerSKU}/offers](docs/data/amazon-sp-api-pricing-getlistingoffers.md) | `POST /spapi/getListingOffers` |
| [Amazon SP-API POST /batches/products/pricing/v0/listingOffers](docs/data/amazon-sp-api-pricing-getlistingoffersbatch.md) | `POST /spapi/getListingOffersBatch` |
| [Amazon SP-API GET /products/pricing/v0/price](docs/data/amazon-sp-api-pricing-getpricing.md) | `POST /spapi/getPricing` |
| [Amazon SP-API GET /definitions/2020-09-01/productTypes/{productType}](docs/data/amazon-sp-api-product-types-getdefinitionsproducttype.md) | `POST /spapi/getDefinitionsProductType` |
| [Amazon SP-API GET /definitions/2020-09-01/productTypes](docs/data/amazon-sp-api-product-types-searchdefinitionsproducttypes.md) | `POST /spapi/searchDefinitionsProductTypes` |
| [Amazon SP-API POST /reports/2021-06-30/reports](docs/data/amazon-sp-api-reports-createreport.md) | `POST /spapi/createReport` |
| [Amazon SP-API GET /reports/2021-06-30/reports/{reportId}](docs/data/amazon-sp-api-reports-getreport.md) | `POST /spapi/getReport` |
| [Amazon SP-API GET /reports/2021-06-30/documents/{reportDocumentId}](docs/data/amazon-sp-api-reports-getreportdocument.md) | `POST /spapi/getReportDocument` |
| [Amazon SP-API GET /reports/2021-06-30/reports](docs/data/amazon-sp-api-reports-getreports.md) | `POST /spapi/getReports` |
| [Amazon SP-API POST /uploads/2020-11-01/uploadDestinations/{resource}](docs/data/amazon-sp-api-uploads-createuploaddestinationforresource.md) | `POST /spapi/createUploadDestinationForResource` |

## Source, coverage, and validation

Chrome UX Report was synced on 2026-12-08 from [production API Docs](https://api.nexscope.ai/api/skill-api/v1/api-docs), the published examples, and production MCP discovery.

Snapshot: **2026-09-10**, from the [official API directory](https://www.nexscope.ai/api-docs?co-from=github-ecommerce-api) and its public definition service. Counts refer to documented API entries, not every supporting HTTP route. The original 225-entry inventory plus the scoped WooCommerce and SIF additions is included; live documentation can change after each recorded snapshot.

Some definitions use field descriptors rather than standard JSON Schema. Each format is labeled in the catalog. Published request and response samples are illustrative fixtures, not evidence of successful live calls. No authenticated or billable API requests were executed to prepare this repository. See [source notes](docs/source-notes.md) for the precise validation scope.

Run the offline consistency checks:

```bash
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
node --check examples/javascript/run.mjs
bash -n examples/curl/run.sh
```

## Contributing and license

For a documentation correction, include the API slug and relevant official documentation link. Never include API keys, account data, or private request logs.

Example code, validation scripts, tests, and workflow configuration are provided under the MIT terms in [LICENSE](LICENSE). API documentation, catalog content, definitions, and sample data remain copyright Nexscope; no separate open-content license is granted here. API service use remains subject to Nexscope's applicable terms and account access requirements.
