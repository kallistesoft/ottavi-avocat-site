"""Actualités (French only): one JSON file per article in tools/actus/, newest first.

{"slug", "date": "AAAA-MM-JJ", "title", "description", "body": ["paragraph", ["list item", …], {"h": "subtitle"}],
 "sources": [["name", "https://…"]]}
Plain text only (it is escaped). Every figure must come from one of the listed official sources.
"""
import glob
import html
import json
import os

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


def body_html(blocks):
    out = ''
    for b in blocks:
        if isinstance(b, str):
            out += f'<p>{html.escape(b, quote=False)}</p>'
        elif isinstance(b, list):
            out += '<ul>' + ''.join(f'<li>{html.escape(i, quote=False)}</li>' for i in b) + '</ul>'
        else:
            out += f'<h2>{html.escape(b["h"], quote=False)}</h2>'
    return out
