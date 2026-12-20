#!/usr/bin/env python3
"""OES DIGITAL (oesalgo.com) — Zero-Dependency JSON-LD Schema & Duplicate @id Validator (MIT)."""
import os, sys, ssl, re, json, urllib.request
from collections import Counter

def make_ctx():
    if os.path.exists('/etc/ssl/cert.pem'):
        return ssl.create_default_context(cafile='/etc/ssl/cert.pem')
    return ssl.create_default_context()

def validate(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
    })
    with urllib.request.urlopen(req, context=make_ctx(), timeout=15) as r:
        html = r.read().decode('utf-8', 'ignore')
    pattern = r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>'
    blocks = re.findall(pattern, html, re.S | re.I)
    print(f'=== OES DIGITAL JSON-LD Audit: {url} ===')
    print(f'JSON-LD <script> blocks found: {len(blocks)}')
    if not blocks:
        print('[FAIL] Zero JSON-LD blocks found — AI search engines & Google lack structured entity data.')
        return
    ids = Counter()
    types = Counter()
    errors = 0
    def walk(node):
        if isinstance(node, list):
            for x in node: walk(x)
        elif isinstance(node, dict):
            if '@id' in node and isinstance(node['@id'], str):
                ids[node['@id']] += 1
            t = node.get('@type')
            if isinstance(t, list):
                for x in t: types[str(x)] += 1
            elif isinstance(t, str):
                types[t] += 1
            for k, v in node.items():
                if k in ('@graph', 'mainEntity', 'itemListElement'):
                    walk(v)
    for i, b in enumerate(blocks, 1):
        try:
            data = json.loads(b.strip())
            walk(data)
        except Exception as e:
            errors += 1
            print(f'[ERROR] Block #{i} invalid JSON: {e}')
    dupes = {k: v for k, v in ids.items() if v > 1}
    print('Detected @type entities:', dict(types))
    if dupes:
        print(f'[WARN] Duplicate @id collisions detected: {dupes}')
    else:
        print('[PASS] Zero duplicate @id collisions.')
    if errors == 0 and not dupes:
        print('[OK] Schema structure is clean!')
    print('Free 3-sec HK SEO/GEO check: https://oesalgo.com/free-seo-check.html')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python3 schema_validator.py https://example.hk/')
        sys.exit(1)
    validate(sys.argv[1])
