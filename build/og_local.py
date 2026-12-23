"""Share images for the local + self-employed state pages. python3 og_local.py -> out/og/"""
import asyncio, re
src = open('/home/claude/build/og_new.py').read().split('\nPAGES = {')[0]
exec(src)
from local import M, money
from common import HI_PHONE, PHONE
from se_state import S

def esc(s): return s.replace('&nbsp;', ' ')
def glance_card(m):
    rows = ''.join(f'<div class="li" style="font-size:20px"><span style="color:#5b6b7d;font-weight:500">{a}</span><span>{b}</span></div>' for a, b in m['glance'][:3])
    return f'<div class="card"><small>{("At a glance · " if len(m["area"]) <= 22 else "") + esc(m["area"])}</small><div style="margin-top:10px">{rows}</div><span class="pill">&#10003; {"0% down, no PMI" if m.get("doc") else "RSU and bonus income" if m.get("tech") else "Self-employed loans"}</span></div>'

PAGES = {}
for m in M:
    bg = f'<div class="ph" style="background-image:url({HAWAII})"></div>' if m['hi'] else ''
    ph = HI_PHONE if m['hi'] else PHONE
    name = m['h1a']
    card = '' if m['hi'] else glance_card(m)
    chip = f'<div class="chip">Call <span>{ph}</span></div>' if m['hi'] else ''
    PAGES['local-' + m['slug']] = f'''<div class="s">{bg}<img class="l" src="{LOGO}">
  <div class="t"><h1>{("<em>Doctor loans</em> " + m["h1b"]) if m.get("doc") else ("<em>" + name + "</em> mortgage&nbsp;lender")}</h1>
  <p>{"0% down to $1.5M, no PMI, and close up to 150 days before your start&nbsp;date." if m.get("doc") else "We count your RSUs and bonus. Jumbo, high-balance and self-employed loans too." if m.get("tech") else "Conventional, FHA, VA and jumbo loans, plus self-employed loans without tax&nbsp;returns."}</p></div>
  {card}{chip}<div class="f">{FOOT}</div></div>'''
for s in S:
    PAGES[s['slug']] = f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1>Self-employed in <em>{s["name"]}?</em></h1>
  <p>Buy a home without tax returns. Qualify on bank statements, 1099s, a P&amp;L or your&nbsp;assets.</p></div>
  <div class="card"><div class="li"><span class="x">Tax returns</span><span class="no r">&#10005;</span></div>
  <div class="li"><span>Bank statements</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>1099s or a P&amp;L</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>Your assets</span><span class="no g">&#10003;</span></div></div>
  <div class="f">{FOOT}</div></div>'''

PAGES['tech-employee-mortgage'] = f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1>Home loans that count your&nbsp;<em>RSUs</em></h1>
  <p>Qualify with vested RSUs, bonuses and stock. Jumbo loans and H-1B buyers&nbsp;welcome.</p></div>
  <div class="card"><div class="li"><span>Vested RSUs</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>Annual bonus</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>Stock and ESPP</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>H-1B visa holders</span><span class="no g">&#10003;</span></div></div>
  <div class="f">{FOOT}</div></div>'''
ONLY = __import__('os').environ.get('ONLY')
if ONLY: PAGES = {k: v for k, v in PAGES.items() if any(x in k for x in ONLY.split(','))}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for k, h in PAGES.items():
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{h}</body></html>')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{OUT}/moxie-share-{k}.jpg', type='jpeg', quality=88)
        await b.close()
    print(len(PAGES), 'images')
asyncio.run(main())
