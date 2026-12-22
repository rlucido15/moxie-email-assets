# Pair English and Spanish text where it is written, so the new national pages carry their own translations.
# tr(en, es) returns en and records each text segment (split on HTML tags) -> its Spanish counterpart.
import re, html, json

ES = {}
META = {'pages': [], 'se': []}

def _segs(s):
    return [re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in re.split(r'<[^>]+>', s) if html.unescape(x).strip()]

def tr(en, es):
    a, b = _segs(en), _segs(es)
    if len(a) != len(b):
        raise ValueError(f'tr segment mismatch ({len(a)} vs {len(b)}): {en[:80]}')
    for x, y in zip(a, b):
        ES[x] = y
    return en

def trs(pairs):
    return [tr(a, b) for a, b in pairs]

def dump(name):
    json.dump({'t': ES, 'meta': META}, open(f'/home/claude/build/es/{name}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
