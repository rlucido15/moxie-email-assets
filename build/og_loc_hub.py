import asyncio
src = open('/home/claude/build/og_new.py').read().split('\nPAGES = {')[0]
exec(src)
H = f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1>Lending in <em>51 states and&nbsp;territories</em></h1>
  <p>Local loan guides for 14 states and D.C., from our Mesa, AZ&nbsp;headquarters.</p></div>
  <div class="card"><div class="li"><span>Florida and Texas</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>California and Washington</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>Virginia, Maryland and D.C.</span><span class="no g">&#10003;</span></div>
  <div class="li"><span>+ more states and Puerto Rico</span><span class="no g">&#10003;</span></div></div>
  <div class="f">{FOOT}</div></div>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome'); pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{H}</body></html>'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/moxie-share-locations.jpg', type='jpeg', quality=88); await b.close()
asyncio.run(main())
