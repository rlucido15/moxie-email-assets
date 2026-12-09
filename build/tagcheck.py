"""Fail loudly if an embed's tags don't balance (Lofty renders unbalanced markup differently from browsers)."""
import sys
from html.parser import HTMLParser
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr','path','rect','circle','line','polyline','polygon','stop','ellipse','use'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.st=[]; s.err=[]
    def handle_starttag(s, tag, a):
        if tag not in VOID: s.st.append((tag, s.getpos()))
    def handle_endtag(s, tag):
        if tag in VOID: return
        if not s.st or s.st[-1][0] != tag: s.err.append((tag, s.getpos(), s.st[-1] if s.st else None))
        else: s.st.pop()
bad = 0
for f in sys.argv[1:]:
    p = P(); p.feed(open(f, encoding='utf-8').read())
    ok = not p.err and not p.st
    bad += not ok
    print(('OK  ' if ok else 'BAD ') + f, '' if ok else (p.err[:3], p.st[:3]))
sys.exit(1 if bad else 0)
