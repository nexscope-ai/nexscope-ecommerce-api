#!/usr/bin/env python3
"""Validate offline coverage, catalog links, definitions and attribution."""
import ast
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
WOO_ENDPOINTS = {'woocommerce-products': 'https://api.nexscope.ai/woocommerce/products', 'woocommerce-product-detail': 'https://api.nexscope.ai/woocommerce/productDetail', 'woocommerce-product-variations': 'https://api.nexscope.ai/woocommerce/productVariations', 'woocommerce-product-categories': 'https://api.nexscope.ai/woocommerce/productCategories', 'woocommerce-product-tags': 'https://api.nexscope.ai/woocommerce/productTags', 'woocommerce-product-brands': 'https://api.nexscope.ai/woocommerce/productBrands', 'woocommerce-product-attributes': 'https://api.nexscope.ai/woocommerce/productAttributes', 'woocommerce-product-attribute-detail': 'https://api.nexscope.ai/woocommerce/productAttributeDetail', 'woocommerce-product-attribute-terms': 'https://api.nexscope.ai/woocommerce/productAttributeTerms', 'woocommerce-product-reviews': 'https://api.nexscope.ai/woocommerce/productReviews', 'woocommerce-product-collection-data': 'https://api.nexscope.ai/woocommerce/productCollectionData'}

SIF_ENDPOINTS = {'design-similarity-search': 'https://api.nexscope.ai/ai/designSimilaritySearch', 'design-registration-details': 'https://api.nexscope.ai/ai/designRegistrationDetails'}

PROCUREMENT_ENDPOINTS = {'1688-authorize-url': 'https://api.nexscope.ai/alibaba1688/authorizeUrl', '1688-authorized-stores': 'https://api.nexscope.ai/alibaba1688/authorizedStores', '1688-receive-address-list': 'https://api.nexscope.ai/alibaba1688/receiveAddressList', '1688-sku': 'https://api.nexscope.ai/alibaba1688/sku', '1688-order-preview': 'https://api.nexscope.ai/alibaba1688/orderPreview', '1688-create-order': 'https://api.nexscope.ai/alibaba1688/createOrder', '1688-payment-url': 'https://api.nexscope.ai/alibaba1688/paymentUrl', '1688-order-status': 'https://api.nexscope.ai/alibaba1688/orderStatus', '1688-logistics': 'https://api.nexscope.ai/alibaba1688/logistics', '1688-logistics-trace': 'https://api.nexscope.ai/alibaba1688/logisticsTrace', '1688-confirm-receive': 'https://api.nexscope.ai/alibaba1688/confirmReceive', '1688-cancel-order': 'https://api.nexscope.ai/alibaba1688/cancelOrder', '1688-invoice-amount': 'https://api.nexscope.ai/alibaba1688/invoiceAmount', '1688-invoice-apply': 'https://api.nexscope.ai/alibaba1688/invoiceApply', '1688-order-list': 'https://api.nexscope.ai/alibaba1688/orderList', '1688-order-detail': 'https://api.nexscope.ai/alibaba1688/orderDetail'}

RESEARCH_ENDPOINTS = {
    'data-facebook-engagement-stats': 'https://api.nexscope.ai/facebook/engagementStats',
    'data-instagram-engagement-stats': 'https://api.nexscope.ai/instagram/engagementStats',
    'data-pinterest-engagement-stats': 'https://api.nexscope.ai/pinterest/engagementStats',
    'data-pinterest-pin-comments': 'https://api.nexscope.ai/pinterest/pinComments',
    'data-pinterest-profile': 'https://api.nexscope.ai/pinterest/profile',
    'data-pod-image-tro-detection': 'https://api.nexscope.ai/ai/podImageTroDetect',
    'data-reddit-engagement-stats': 'https://api.nexscope.ai/reddit/engagementStats',
    'data-reddit-user-activity': 'https://api.nexscope.ai/reddit/userActivity',
    'data-reddit-user-profile': 'https://api.nexscope.ai/reddit/userProfile',
    'data-threads-engagement-stats': 'https://api.nexscope.ai/threads/engagementStats',
    'data-tiktok-engagement-stats': 'https://api.nexscope.ai/tiktok/engagementStats',
    'data-trademark-text-detection': 'https://api.nexscope.ai/ai/trademarkTextDetect',
    'data-trademark-text-schema': 'https://api.nexscope.ai/ai/trademarkTextSchema',
    'data-trustpilot-business-profile': 'https://api.nexscope.ai/trustpilot/businessProfile',
    'data-trustpilot-business-reviews': 'https://api.nexscope.ai/trustpilot/businessReviews',
    'data-trustpilot-business-search': 'https://api.nexscope.ai/trustpilot/businessSearch',
    'data-x-engagement-stats': 'https://api.nexscope.ai/x/engagementStats',
    'data-youtube-engagement-stats': 'https://api.nexscope.ai/youtube/engagementStats',
}

def validate():
    catalog = json.loads((ROOT / 'catalog/apis.json').read_text(encoding='utf-8'))
    apis = catalog['apis']
    assert len(apis) == catalog['count'] == 451
    assert len({a['slug'] for a in apis}) == 451
    assert Counter(a['family'] for a in apis) == catalog['counts'] == {'data': 398, 'creative': 53}
    assert Counter(a['category'] for a in apis) == {c['name']: c['count'] for c in catalog['categories']}
    assert len(catalog['categories']) == 28
    scoped = [api for api in apis if 'demo' in api]
    assert len(scoped) == 41 and sum(api['asyncTask'] for api in scoped) == 14
    spapi = [api for api in apis if api['slug'].startswith('amazon-sp-api-')]
    assert len(spapi) == 159 and len({api['endpoint'] for api in spapi}) == 159
    assert sum(api['slug'].startswith('amazon-sp-api-auth-') for api in spapi) == 5
    assert all(re.fullmatch(r'https://api\.nexscope\.ai/spapi/[a-zA-Z0-9]+', api['endpoint']) for api in spapi)
    assert len({api['mcpToolName'] for api in spapi}) == 159
    assert all(len(api['mcpToolName']) <= 64 for api in spapi)
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    referenced = set()
    for api in apis:
        slug = api['slug']
        assert re.fullmatch(r'[a-z0-9-]+', slug)
        expected = (PROCUREMENT_ENDPOINTS.get(slug) or SIF_ENDPOINTS.get(slug)
                    or WOO_ENDPOINTS.get(slug) or RESEARCH_ENDPOINTS.get(slug))
        if expected:
            assert api['endpoint'] == expected
        assert re.fullmatch(r'https://api\.nexscope\.ai/[a-zA-Z0-9._/-]+', api['endpoint']), slug
        assert '/skill-api/v1/skills/' not in api['endpoint']
        if slug == 'social-github-repository-search':
            assert api['endpoint'] == 'https://api.nexscope.ai/social/github/search/repositories'
            assert api['mcpToolName'] == 'social_github_repository_search'
        else:
            assert api['mcpToolName'].startswith('nexscope_')
        doc = (ROOT / api['localDoc']).read_text(encoding='utf-8')
        assert api['endpoint'] in doc, slug
        assert api['method'] == 'POST'
        assert f'[{api["name"]}]({api["localDoc"]})' in readme
        if 'demo' not in api:
            assert api['asyncTask'] == (api['family'] == 'creative')
        if api['asyncTask']:
            assert api['taskResultEndpoint'] == api['endpoint'] + '/tasks/{taskId}'
        for field in ('localDoc', 'requestSchema', 'responseSchema', 'payload', 'responseExample'):
            path = ROOT / api[field]
            assert path.is_file(), path
            referenced.add(path)
        for kind in ('request', 'response'):
            schema = json.loads((ROOT / api[kind + 'Schema']).read_text(encoding='utf-8'))
            assert ('field-descriptors' if 'fields' in schema else 'json-schema') == api[kind + 'SchemaFormat']
    assert {a['slug'] for a in apis if a['slug'].startswith('woocommerce-')} == set(WOO_ENDPOINTS)
    actual = set((ROOT/'docs/data').glob('*.md')) | set((ROOT/'docs/creative').glob('*.md'))
    actual |= set((ROOT/'schemas').glob('*.json')) | set((ROOT/'payloads').glob('*.json')) | set((ROOT/'examples/responses').glob('*.json'))
    assert referenced == actual, 'Missing or orphaned API artifacts'
    for path in ROOT.rglob('*'):
        if not path.is_file() or any(p in ('.git','__pycache__') for p in path.parts): continue
        if path.suffix == '.json': json.loads(path.read_text(encoding='utf-8'))
        if path.suffix == '.py': ast.parse(path.read_text(encoding='utf-8'))
        if path.suffix == '.md':
            text = path.read_text(encoding='utf-8')
            for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', text):
                if link.startswith(('https://', 'http://', '#')): continue
                assert (path.parent / link.split('#')[0]).resolve().exists(), (path, link)
            for url in re.findall(r'https://www\.nexscope\.ai/[^\s)]+', text):
                attribution = 'co-from=cline' if path == ROOT / 'llms-install.md' else 'co-from=github-ecommerce-api'
                assert attribution in url, (path, url)
    print('PASS: 451 APIs, 28 categories, 451 docs, 902 definitions, 451 payloads, 451 response fixtures; links and attribution checked.')

if __name__ == '__main__':
    validate()
