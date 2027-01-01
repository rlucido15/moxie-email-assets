"""Generic Homebuyer Hacks share images, one photo per webinar page (2-5). Page 1 keeps the original."""
import asyncio, base64, sys
from playwright.async_api import async_playwright
W = '/home/user/rlucido15/moxie-email-assets/website'
OUT = sys.argv[1]
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = ''.join(f"@font-face{{font-family:Barlow;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'{W}/fonts/barlow-latin-{w}-normal.woff2')})}}" for w in (500, 600, 700, 800))
LOGO = 'data:image/svg+xml;base64,' + base64.b64encode(open(f'{W}/moxie-logo-color.svg').read().replace('#00B5CF', '#FFFFFF').encode()).decode()
PHOTOS = {2: ('buy-hero-1400.webp', '62% 30%'), 3: ('home-step-1-800.webp', '60% 40%'),
          4: ('home-step-2-800.webp', '45% 40%'), 5: ('home-step-3-800.webp', '55% 35%')}
CSS = FONTS + """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;height:630px;overflow:hidden;font-family:Barlow,sans-serif;color:#fff;background:#0E2A47}
.s{position:relative;width:1200px;height:630px;overflow:hidden;background:#0E2A47}
.ph{position:absolute;top:0;bottom:0;right:0;width:800px;background-size:cover}
.s:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0E2A47 0%,#0E2A47 36%,rgba(14,42,71,.6) 54%,rgba(14,42,71,.05) 80%)}
.l{position:absolute;left:72px;top:60px;width:210px;z-index:2}
.t{position:absolute;left:72px;top:0;bottom:0;width:620px;display:flex;flex-direction:column;justify-content:center;padding-top:24px;z-index:2}
h1{font-weight:800;font-size:66px;line-height:1.04;letter-spacing:-1px}
p{font-weight:500;font-size:24px;margin-top:26px;color:rgba(255,255,255,.92)}
.f{position:absolute;left:72px;bottom:46px;font-size:15px;font-weight:500;color:rgba(255,255,255,.78);z-index:2}
.chip{position:absolute;right:58px;bottom:52px;display:flex;align-items:center;gap:16px;background:#fff;color:#0E2A47;font-weight:600;font-size:21px;padding:8px 26px 8px 8px;border-radius:999px;box-shadow:0 12px 30px rgba(0,0,0,.28);z-index:2}
.chip b{background:#F46744;color:#fff;font-weight:800;font-size:24px;padding:12px 24px;border-radius:999px}
"""
def page(img, pos):
    src = 'data:image/webp;base64,' + b64(f'{W}/{img}')
    return f'''<div class="s"><div class="ph" style="background-image:url({src});background-position:{pos}"></div>
<img class="l" src="{LOGO}"><div class="t"><h1>Homebuyer Hacks:<br>insider secrets<br>to a great deal.</h1>
<p>A free live online workshop for homebuyers.</p></div>
<div class="chip"><b>FREE</b>live online workshop</div>
<div class="f">NMLS #1660690 · Equal Opportunity Lender</div></div>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for n, (img, pos) in PHOTOS.items():
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{page(img, pos)}</body></html>')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/moxie-share-webinar-{n}.jpg', type='jpeg', quality=88); print('ok', n)
        await b.close()
asyncio.run(main())
