"""Share (Open Graph) images, 1200x630, in the style of website/og/moxie-share-*.jpg.
python3 og_new.py  -> out/og/*.jpg"""
import asyncio, os, base64
from playwright.async_api import async_playwright

W = '/home/claude/moxie-email-assets/website'
OUT = '/home/claude/build/out/og'
os.makedirs(OUT, exist_ok=True)
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = ''.join(f"@font-face{{font-family:Barlow;font-weight:{w};src:url(data:font/woff2;base64,{b64(f'{W}/fonts/barlow-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800))
LOGO = 'data:image/svg+xml;base64,' + base64.b64encode(open(f'{W}/moxie-logo-color.svg').read().replace('#00B5CF', '#FFFFFF').encode()).decode()
HAWAII = 'data:image/webp;base64,' + b64(f'{W}/hawaii-hero-1400.webp')
FOOT = 'NMLS #1660690 · Equal Opportunity Lender'

CSS = FONTS + """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;height:630px;overflow:hidden;font-family:Barlow,sans-serif;color:#fff}
.s{position:relative;width:1200px;height:630px;overflow:hidden;background:linear-gradient(120deg,#1C97AE 0%,#13668a 38%,#0E2A47 100%)}
.ph{position:absolute;inset:0;background-size:cover;background-position:70% center}
.ph:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0E2A47 0%,rgba(14,42,71,.92) 35%,rgba(14,42,71,.35) 62%,rgba(14,42,71,.05) 100%)}
.l{position:absolute;left:72px;top:60px;width:230px}
.t{position:absolute;left:72px;top:0;bottom:0;width:600px;display:flex;flex-direction:column;justify-content:center;padding-top:20px}
h1{font-weight:800;font-size:72px;line-height:1.0;letter-spacing:-1.5px}
h1 em{font-style:normal;background:linear-gradient(90deg,#7FDCEC,#F7A38A);-webkit-background-clip:text;color:transparent}
p{font-weight:500;font-size:25px;line-height:1.35;margin-top:22px;color:rgba(255,255,255,.88);max-width:520px}
.f{position:absolute;left:72px;bottom:46px;font-size:16px;font-weight:500;color:rgba(255,255,255,.72)}
.card{position:absolute;right:60px;top:50%;transform:translateY(-50%) rotate(2deg);width:440px;background:#fff;color:#0E2A47;border-radius:22px;padding:30px 34px;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.card small{display:block;font-size:17px;font-weight:600;color:#5b6b7d;text-transform:uppercase;letter-spacing:1px}
.big{display:block;font-weight:800;font-size:68px;line-height:1;margin:6px 0 18px;color:#1C97AE}
.row{display:flex;justify-content:space-between;font-size:18px;font-weight:600;margin-top:12px}
.bar{height:12px;border-radius:6px;background:#e6edf2;margin-top:7px;overflow:hidden}.bar i{display:block;height:100%;border-radius:6px}
.pill{display:inline-flex;align-items:center;gap:8px;margin-top:20px;background:#e8f6f9;color:#0f7486;font-weight:700;font-size:18px;padding:8px 16px;border-radius:999px}
.med{position:absolute;right:26px;top:24px;display:flex;align-items:center;gap:6px;color:#F46744}
.med b{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#F46744;color:#fff}
.chip{position:absolute;right:56px;bottom:52px;background:#fff;color:#0E2A47;font-weight:700;font-size:22px;padding:16px 28px;border-radius:999px;box-shadow:0 12px 30px rgba(0,0,0,.25)}
.chip span{color:#1C97AE}
.li{display:flex;align-items:center;justify-content:space-between;font-size:23px;font-weight:600;padding:14px 0;border-top:1px solid #e6edf2}
.li:first-of-type{border-top:0}
.x{color:#9aa6b2;text-decoration:line-through;text-decoration-thickness:2px}
.no{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-size:20px;font-weight:800}
.no.r{background:#fde5de;color:#F46744}.no.g{background:#dff3f7;color:#1C97AE}
.q{font-weight:800;font-size:25px;line-height:1.2}
.a{font-size:19px;color:#5b6b7d;margin:10px 0 8px;line-height:1.35}
.qq{font-size:20px;font-weight:700;padding:15px 0;border-top:1px solid #e6edf2}
"""
CROSS = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/></svg>'
ECG = '<svg viewBox="0 0 96 32" width="80" height="28" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 18h22l5-10 7 20 6-14 4 4h48"/></svg>'

def dp_card(amount, label):
    return (f'<div class="card"><div class="med">{ECG}<b>{CROSS}</b></div><small>Down payment</small><span class="big">$0</span>'
            f'<div class="row"><span>Conventional, 20% down</span><span>{amount}</span></div><div class="bar"><i style="width:100%;background:#9aa6b2"></i></div>'
            f'<div class="row"><span>{label}</span><span style="color:#1C97AE">$0</span></div><div class="bar"><i style="width:3%;background:#1C97AE"></i></div>'
            '<span class="pill">&#10003; No PMI</span></div>')

PAGES = {
 'doctor-loans': f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1>Doctor home loans with as little as <em>0%&nbsp;down.</em></h1>
  <p>No PMI, loans up to $2&nbsp;million, and close on your signed&nbsp;contract.</p></div>
  {dp_card('$170,000', 'Doctor loan')}<div class="f">{FOOT}</div></div>''',
 'doctor-loans-hawaii': f'''<div class="s"><div class="ph" style="background-image:url({HAWAII})"></div><img class="l" src="{LOGO}">
  <div class="t"><h1>Doctor home loans <em>in&nbsp;Hawaii.</em></h1>
  <p>As little as 0% down and no PMI, from our Hawaii loan&nbsp;team.</p></div>
  <div class="chip">0% down · <span>No PMI</span></div><div class="f">{FOOT}</div></div>''',
 'no-doc-loans': f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1><em>No doc</em> home&nbsp;loans.</h1>
  <p>Qualify on your credit, assets and the home.<br>No tax returns, W-2s or pay&nbsp;stubs.</p></div>
  <div class="card"><div class="li"><span class="x">Tax returns</span><span class="no r">&#10005;</span></div>
  <div class="li"><span class="x">W-2s</span><span class="no r">&#10005;</span></div>
  <div class="li"><span class="x">Pay stubs</span><span class="no r">&#10005;</span></div>
  <div class="li"><span>No DTI required</span><span class="no g">&#10003;</span></div></div>
  <div class="f">{FOOT}</div></div>''',
 'faqs': f'''<div class="s"><img class="l" src="{LOGO}">
  <div class="t"><h1>Mortgage questions? We&rsquo;ve got&nbsp;answers.</h1>
  <p>180 answers on buying, credit, Non-QM, DSCR, doctor loans and&nbsp;HELOCs.</p></div>
  <div class="card"><div class="q">Do I need to show income for a no doc loan?</div>
  <div class="a">No. A no doc loan qualifies you on your credit, assets and the home.</div>
  <div class="qq">What credit score do I need?</div><div class="qq">How much do I need for a down payment?</div></div>
  <div class="f">{FOOT}</div></div>''',
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for k, h in PAGES.items():
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{h}</body></html>')
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{OUT}/moxie-share-{k}.jpg', type='jpeg', quality=88)
            print('ok', k)
        await b.close()
asyncio.run(main())
