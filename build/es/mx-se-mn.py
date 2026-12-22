exec(open('/home/claude/build/es/_local.py', encoding='utf-8').read())
exec(open('/home/claude/build/es/_se.py', encoding='utf-8').read())
exec(open('/home/claude/build/es/_mnoh.py', encoding='utf-8').read())
exec(open('/home/claude/build/es/_nat.py', encoding='utf-8').read())
import html as _h, re as _re
_raw = _h.unescape(open('/home/claude/build/out/moxie-se-mn-embed.html', encoding='utf-8').read()); _txt = _re.sub(r'\s+', ' ', _re.sub(r'<[^>]+>', ' ', _raw)) + ' ' + _re.sub(r'\s+', ' ', _raw)
T = {k: v for k, v in T.items() if k in _txt}
