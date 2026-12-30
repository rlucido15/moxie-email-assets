import json as _j, re as _re, html as _h
_raw = _re.sub(r'\s+', ' ', _h.unescape(_re.sub(r'<[^>]+>', '\n', open('/home/claude/build/out/moxie-heloc-mn-embed.html', encoding='utf-8').read())))
T = {k: v for k, v in _j.load(open('/home/claude/build/es/_heloc_state_auto.json', encoding='utf-8'))['t'].items() if k in _raw}
