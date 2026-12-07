"""Write one page's Spanish dictionary: build/es/<root>.json from es/<root>.py (+ any es/common.py strings the page uses).
Headings (h1-h3) get a non-breaking space before their last word so the Spanish never leaves an orphan.
usage: python3 es_page.py <root id> <embed file in out/>"""
import json, re, sys, os
sys.path.insert(0, '/home/claude/build')
from extract import P
root, embed = sys.argv[1], sys.argv[2]
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
load = lambda n: (lambda ns: (exec(open(f'/home/claude/build/es/{n}.py', encoding='utf-8').read(), ns), ns)[1])({})
own, com = load(root), load('common')
h = open('/home/claude/build/out/' + embed, encoding='utf-8').read()
p = P(); p.feed(h); strings = []
[strings.append(norm(x)) for x in p.out if norm(x) not in strings]
heads = {norm(re.sub('<[^>]+>', '', m).replace('&nbsp;', ' ')) for m in re.findall(r'<h[123][^>]*>(.*?)</h[123]>', h, re.S)}
t = {norm(k): v for k, v in com['T'].items() if norm(k) in strings}
t.update({norm(k): v for k, v in own['T'].items()})
for k in list(t):
    if k in heads and ' ' in t[k]:
        a, b = t[k].rsplit(' ', 1)
        if len(a.rsplit(' ', 1)[-1] + b) <= 16: t[k] = a + ' ' + b   # a long pair could overflow a phone screen
SAME = re.compile(r'^(Oahu|Kauai|Maui, Molokai, Lanai|VA|Jumbo|\[CONFIRM.*)$')
missing = [s for s in strings if s not in t and not SAME.match(s)]
json.dump({'t': t, 'r': own.get('R', [])}, open(f'/home/claude/build/es/{root}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'{root}: {len(t)} strings, {os.path.getsize(f"/home/claude/build/es/{root}.json")//1024} KB, missing {len(missing)}')
for m in missing: print('  MISSING |', m)
bad = [v for v in t.values() if re.search(r'mayorista|minorista', v, re.I)]
if bad: print('  WORDING (use al por mayor/menor):', bad)
