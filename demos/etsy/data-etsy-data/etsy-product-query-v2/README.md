# Etsy Product Query API

Query Etsy products with multi-dimensional filters (keyword/URL, price, sales, favorites, reviews, listing date, category, handmade/vintage types, Pick/Bestseller/Raving tags). Trigger when user mentions Etsy products, Etsy listings, Etsy product sourcing, Etsy bestsellers, Etsy handmade, Etsy vintage, Etsy items, or Etsy product query — even if the tool name is not mentioned, as long as the need is to search products, view sales/price/tags, or filter items on Etsy.

[Official API documentation](https://www.nexscope.ai/api-docs/etsy-product-query-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/etsy-product-query-v2.json)

[Repository API reference](../../../../docs/data/etsy-product-query-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/etsy/data-etsy-data/etsy-product-query-v2
node demos/clients/node/run.mjs demos/etsy/data-etsy-data/etsy-product-query-v2
java demos/clients/java/Run.java demos/etsy/data-etsy-data/etsy-product-query-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/etsy/productQueryV2`.
