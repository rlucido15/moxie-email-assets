"""Share images for the state HELOC pages. python3 og_heloc.py -> out/og/"""
import asyncio
exec(open('/home/claude/build/og_new.py').read().split('\nPAGES = {')[0])
from heloc_state import S, CAP
PAGES = {}
for m in S:
    if m['st'] == 'HI': continue
    mx = '$400K' if m['st'] in CAP else '$1M'
    rows = ''.join(f'<div class="li" style="font-size:21px"><span style="color:#5b6b7d;font-weight:500">{a}</span><span>{b}</span></div>' for a, b in [('Line size', '$5K – ' + mx), ('Rate', 'Fixed'), ('Credit impact to check', 'None')])
    PAGES[m['slug']] = f'<div class="s"><img class="l" src="{LOGO}"><div class="t"><h1>{m["name"]}<br><em>HELOC</em></h1><p>Keep your mortgage rate and use your&nbsp;equity.</p></div><div class="card"><small>At a glance</small><div style="margin-top:10px">{rows}</div><span class="pill">&#10003; Check your offer online</span></div><div class="f">{FOOT}</div></div>'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for k, h in PAGES.items():
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{h}</body></html>'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(60)
            await pg.screenshot(path=f'{OUT}/moxie-share-{k}.jpg', type='jpeg', quality=86)
        await b.close(); print(len(PAGES), 'images')
asyncio.run(main())
