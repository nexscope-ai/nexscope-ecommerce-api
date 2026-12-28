# Temu Store Source Query API

Filter Temu stores by multiple dimensions (store name/ID, country site, backend category, fully-managed/semi-managed, total/weekly/monthly sales and revenue, rating, reviews, followers, product count, store opening time, etc.). Trigger when users mention Temu store, Temu store analysis, Temu seller, Temu store ranking, Temu semi-managed store, Temu revenue, temu stores, Temu store query. Even if the user does not mention the tool name, trigger this skill whenever they are looking for stores on Temu, filtering store data, or analyzing store performance.

[Official API documentation](https://www.nexscope.ai/api-docs/temu-store-source-query-v2?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/temu-store-source-query-v2.json)

[Repository API reference](../../../../docs/data/temu-store-source-query-v2.md)

This demo uses the repository catalog request and endpoint. Review the payload and replace sample identifiers with valid inputs.
Commands preview the request. Add `--execute` only when you intend to send it; calls may consume credits or change account data.

Run from the repository root:

```bash
python demos/clients/python/run.py demos/temu/data-temu-data/temu-store-source-query-v2
node demos/clients/node/run.mjs demos/temu/data-temu-data/temu-store-source-query-v2
java demos/clients/java/Run.java demos/temu/data-temu-data/temu-store-source-query-v2
```

Transport: **REST**. Endpoint: `https://api.nexscope.ai/temu/storeSourceQueryV2`.
