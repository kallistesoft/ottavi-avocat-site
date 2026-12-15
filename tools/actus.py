"""Actualités (French only): one JSON file per article in tools/actus/, newest first.

{"slug", "date": "AAAA-MM-JJ", "seoTitle" (optional, ≤ 46 characters: the <title> and search-result title; defaults to "title"), "title", "description", "body": ["paragraph", ["list item", …], {"h": "subtitle"}],
 "sources": [["name", "https://…"]]}
Plain text (it is escaped); [label](https://…) makes a link. Every figure must come from one of the listed official sources.
"""
import glob
import html
import json
import os
import re

MONTHS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()


def load():
    items = []
    for path in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'actus', '*.json')):
        with open(path, encoding='utf-8') as f:
            items.append(json.load(f))
    return sorted(items, key=lambda a: (a['date'], a['slug']), reverse=True)


ARTICLES = load()


def date_fr(iso):
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{"1er" if d == 1 else d} {MONTHS[m - 1]} {y}'


def rich(text):
    return re.sub(r'\[([^\]]+)\]\((https://[^)\s"]+)\)', r'<a href="\2" rel="noopener">\1</a>', html.escape(text, quote=False))


def body_html(blocks):
    out = ''
    for b in blocks:
        if isinstance(b, str):
            out += f'<p>{rich(b)}</p>'
        elif isinstance(b, list):
            out += '<ul>' + ''.join(f'<li>{rich(i)}</li>' for i in b) + '</ul>'
        else:
            out += f'<h2>{html.escape(b["h"], quote=False)}</h2>'
    return out
