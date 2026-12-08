# Chrome UX Report

Read mobile real-user Core Web Vitals for a product page or its origin.

[Official API documentation](https://www.nexscope.ai/api-docs/chrome-ux-report?co-from=github-ecommerce-api) · [Request payload](../../../../payloads/chrome-ux-report.json) · [Response fixture](../../../../examples/responses/chrome-ux-report.json)

[Repository API reference](../../../../docs/data/chrome-ux-report.md)

Run from the repository root. These commands preview the REST request without credentials or credits:

```bash
python demos/clients/python/run.py demos/seo/pages-websites/chrome-ux-report
node demos/clients/node/run.mjs demos/seo/pages-websites/chrome-ux-report
java demos/clients/java/Run.java demos/seo/pages-websites/chrome-ux-report
```

To execute, configure a Nexscope API key and add the client's execution flag. A page or origin result costs 10 credits once. When both lookups have no mobile sample, the API returns NO_DATA for 0 credits.

Data source [Google Chrome UX Report](https://developer.chrome.com/docs/crux), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
