# Source and validation notes

Retrieved: 2026-09-10.

The inventory follows the rendered [official API directory](https://www.nexscope.ai/api-docs?co-from=github-ecommerce-api), preserving its API identifiers, category names, and ordering. Public parameters and samples come from the same public API-definition service used by the documentation: `GET https://api.nexscope.ai/api/skill-api/v1/api-docs`.

Coverage: 225 unique API slugs, including 172 Data APIs across 17 categories and 53 Creative APIs across 3 categories (7 image generation, 12 video generation, 34 multimodal). Supporting task, authentication, and MCP routes are documented as integration mechanisms rather than counted as extra APIs.

Only developer-facing fields are included. Internal routing metadata and trigger instructions are omitted. Human-readable text is normalized using the public documentation's presentation rules. Request values, field constraints, and response examples are preserved. Catalog descriptions may lag presentation overrides on the website; the live API view is the final reference.

The directory inventory and public definition-service slug sets were reconciled. All 225 official API detail pages were fetched successfully (HTTP 200), and each displayed its expected run endpoint and request section. All 225 request fixtures and 225 response fixtures were compared with the public source. Every entry has its own documentation, request definition, response definition, request sample, and response fixture. Client syntax, local links, catalog counts, fixture equality, and representative request-building/error-handling behavior are checked offline.

No authenticated Data or Creative execution was performed for this publication. Documentation fixtures do not prove live success, price, availability, freshness, or complete backend behavior. No pricing or service-level guarantee is inferred from sample values.

Most Data definitions use field descriptors with `jsonSchema: null`. They are retained as that format rather than converted into an invented schema. Strict schema/example compatibility is not claimed across the catalog; consult the current API definition before sending a request. The offline validator checks preservation and coverage, not every server-side business rule.

## Amazon Product Detail correction (2026-10-08)

The response instructions, field descriptors, and response fixture for `amazon-product-detail` were reconciled with the [current official API page](https://www.nexscope.ai/api-docs/amazon-product-detail?co-from=github-ecommerce-api). This endpoint uses a platform envelope: check `code` for business success, then read the result from `data`. Its fixture now matches the response example displayed on that page. This targeted correction supersedes the original direct-payload description for this endpoint; other API definitions retain their original snapshot. No authenticated execution was performed.

## Cross-document response wording review (2026-10-08)

The other 224 API pages repeated an unverified claim that the run response has no `data` wrapper. That shared wording has been removed, and their response examples are now explicitly labeled as historical definition-service fixtures awaiting reconciliation with the current HTTP envelope. The [current Amazon Search reference](https://www.nexscope.ai/api-docs/amazon-search?co-from=github-ecommerce-api) also documents a `code`/`data` envelope. Only Amazon Product Detail has had its local response definition and fixture reconciled in this change; no full current-contract audit of the other 224 APIs is claimed.

## Public copy cleanup (2026-10-09)

Supplier references in display names, descriptions and schema prose are presented as Nexscope. API slugs, tool names, endpoints, parameter names, enums, request samples and response fixtures retain their existing values for compatibility. This copy update does not change the snapshot coverage or verify live execution.

## WooCommerce production synchronization (2026-10-29)

Added only 11 production WooCommerce APIs: the repository now documents 236 entries (183 Data, 53 Creative) in 21 categories. The original 225 entries and their verification limits remain unchanged; this is not a full refresh of every current API.

WooCommerce request/response JSON Schemas, POST short paths and canonical HTTP response fixtures were read from the production public API-definition service. Editable payloads follow the reviewed public Data Example inputs. The full HTTP fixtures and paired Data Example content are separate sources; neither is a new live execution by this repository. No merchant secret is required; Nexscope API key authentication and the documented 10-credit/failure-refund policy apply.

Validation covers all 236 catalog artifacts and links, plus offline cURL-helper/JavaScript/Python request preparation for all 11 short paths. No authenticated or billable business API calls were made for this synchronization. Existing historical fixtures for other APIs were not rewritten.

## SIF incremental synchronization — 2026-11-02

Added only Design Similarity Search and Design Registration Details from the production public Catalog, reflecting the 2026-10-31 SIF source contract: 238 entries (185 Data, 53 Creative), still 21 categories. The original 236 catalog records and their schemas, payloads, response fixtures and API reference files remain unchanged. This is not a full directory refresh.

Both JSON Schemas and illustrative HTTP response fixtures are copied from production. Preferred short paths are `/ai/designSimilaritySearch` and `/ai/designRegistrationDetails`; existing aliases, slugs and MCP tool names are retained. Search documents all 29 candidate fields, exact image-source XOR, Base64 limit 20971520, filter-array constraints, tracing and error semantics. Detail retains its items structure and unchanged identifier limits. Upstream usage is not user pricing.

Offline checks cover catalog totals, local links, attribution, request preparation, image placeholder rejection, and HTTP fixture semantics for both SIF operations. No authenticated or billable business calls were made. Historical verification limits remain applicable to other APIs.

## November 30 research contract refresh

The production Catalog, OpenAPI, and MCP tools/list confirm 18 new trademark, design, and public social research tools and eight updated public IP research contracts. The new examples and two updated trademark examples match the published documentation data. The 15 social response fixtures show the no-data format. Per-API demos use the publicly listed ready endpoints and preview requests by default.

## Patent, trademark and Mercado Libre contract synchronization (2026-12-08)

Reconciled the patent search, legal status, patent image search and Mercado Libre contracts using the [production API definitions](https://api.nexscope.ai/api/skill-api/v1/api-docs) and [OpenAPI](https://api.nexscope.ai/openapi.json). The existing utility-model example uses the shared patent image search endpoint with `patentType: U`. The trademark field reference documents its free usage. Examples are illustrative production documentation fixtures.

Source snapshot SHA-256: `cfd5aa15fa56df48bb684f5618ce0d822e7062508559110e08e2efdfd66fec14` (API definitions), `e8f77ca8acfab03fc179d865e7cff8b1935c65d230028ede3196c8ed41b1de76` (OpenAPI).
