"""Render an embed inside a Lofty-like page (real header + footer embeds), at phone and desktop widths, EN and ES.
Reports sideways scroll, clipped/off-screen text, orphan words in headings/subheads/buttons, untranslated text, JSON-LD validity.
usage: python3 check.py <embed file in out/> [root id] [--shots]"""
import asyncio, json, re, sys, os
from playwright.async_api import async_playwright
OUT = '/home/claude/build/out/'; REPO = '/home/claude/moxie-email-assets/website/'
os.makedirs('/home/claude/test', exist_ok=True)
embed, rid = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else None)
SHOTS = '--shots' in sys.argv
LOCAL_ES = {}  # dictionaries not yet on the CDN: served from build/es
for f in os.listdir('/home/claude/build/es'):
    if f.endswith('.json') and not f.startswith('_'): LOCAL_ES[f] = '/home/claude/build/es/' + f
def page():
    e = open(OUT + embed).read()
    hd = open(REPO + 'embeds/moxie-header-embed.html').read(); ft = open(REPO + 'embeds/moxie-footer-embed.html').read()
    blk = lambda x: f'<div class="md-custom-code html-code"><div class="mg-container"><div class="custom-code-html-content">{x}</div></div></div>'
    return f"""<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<style>body{{margin:0;font-family:Barlow,sans-serif}} .mg-container{{max-width:1170px;margin:0 auto;padding:0 15px;overflow:hidden}} .custom-code-html-content ul li{{list-style:disc;padding:0;margin-left:20px}} .custom-code-html-content ul{{padding-left:40px}} h1,h2,h3{{text-transform:uppercase;letter-spacing:2px}}</style></head>
<body>{blk(hd)}<main class="page-content" id="app">{blk(e)}{blk(ft)}</main></body></html>"""
open('/home/claude/test/p.html', 'w').write(page())

JS_AUDIT = r"""(rid) => {
  const root = rid ? document.getElementById(rid) : document.querySelector('.mxp');
  const vw = document.documentElement.clientWidth, out = {orphans: [], offscreen: [], clipped: [], english: []};
  const vis = el => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && !el.closest('[hidden]'); };
  // orphans: last rendered line holds one word
  root.querySelectorAll('h1,h2,h3,.mx-lede,.mx-eyebrow,.mx-btn,summary h3,.mx-fact,.mx-tag,.mx-more,th[scope=col]').forEach(el => {
    if (!vis(el)) return;
    const words = []; const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode, re = /\S+/g; let m; while ((m = re.exec(n.nodeValue))) { const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length); const b = r.getClientRects()[0]; if (b) words.push({t: m[0], top: Math.round(b.top), right: b.right}); } }
    const lines = [...new Set(words.map(x => x.top))];
    if (lines.length > 1) { const last = words.filter(x => Math.abs(x.top - lines[lines.length - 1]) < 4); if (last.length === 1 && last[0].t.length > 1 && !/^[†*·→]$/.test(last[0].t)) out.orphans.push(el.tagName + '.' + el.className + ': …' + words.slice(-3).map(x => x.t).join(' ')); }
    words.forEach(x => { if (x.right > vw + 1) out.offscreen.push(x.t); });
  });
  // clipped: text box wider than its box with overflow hidden, or anything past the viewport
  root.querySelectorAll('*').forEach(el => {
    if (!vis(el) || el.closest('.mx-tbl-box') && getComputedStyle(el.closest('.mx-tbl-box')).overflowX === 'auto' && vw > 700) return;
    const r = el.getBoundingClientRect();
    if (r.right > vw + 1 && el.childElementCount === 0 && el.textContent.trim()) out.offscreen.push(el.tagName + ':' + el.textContent.trim().slice(0, 40));
    const cs = getComputedStyle(el);
    if (/hidden|clip/.test(cs.overflow + cs.overflowX) && el.scrollWidth > el.clientWidth + 2 && el.textContent.trim() && el.tagName !== 'CAPTION') out.clipped.push(el.tagName + '.' + el.className);
  });
  // english left after switching to Spanish
  if (document.documentElement.lang === 'es') {
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) { const n = w.currentNode, t = n.nodeValue.trim(), p = n.parentElement; if (!t || p.closest('script,style,template,[data-mx-noi18n]')) continue;
      if (/\b(the|and|your|you|with|loan|loans|home|for|to|of|our|on)\b/i.test(t) && !/^(Moxie|NEXA|Google|Rocket|Leana|Un préstamo para médicos \(physician|Fuentes:)/.test(t)) out.english.push(t.slice(0, 90)); }
  }
  out.h1 = document.querySelectorAll('h1').length;
  out.overflowX = document.documentElement.scrollWidth - vw;
  out.mainland = [...root.querySelectorAll('[data-mx-mainland]')].map(e => e.hidden);
  return out;
}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def run(vw, lang, tz='America/New_York'):
            ctx = await b.new_context(viewport={'width': vw, 'height': 900}, timezone_id=tz, device_scale_factor=1)
            async def route(r):
                u = r.request.url
                m = re.match(r'https://cdn\.jsdelivr\.net/gh/rlucido15/moxie-email-assets@[^/]+/website/(.+)', u)
                if m:
                    path = m.group(1); fn = path.split('/')[-1]
                    if path.startswith('es/') and fn in LOCAL_ES: return await r.fulfill(path=LOCAL_ES[fn], content_type='application/json')
                    if os.path.exists(REPO + path): return await r.fulfill(path=REPO + path)
                if u.startswith('file://'): return await r.continue_()
                await r.abort()
            await ctx.route('**/*', route)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file:///home/claude/test/p.html' + ('?lang=es' if lang == 'es' else ''))
            await pg.wait_for_timeout(1800)
            # open every FAQ so answers are audited too
            await pg.evaluate("document.querySelectorAll('.mxp details').forEach(d=>d.open=true)")
            await pg.wait_for_timeout(200)
            res = await pg.evaluate(JS_AUDIT, rid)
            for t in await pg.eval_on_selector_all('script[type="application/ld+json"]', 'els=>els.map(e=>e.textContent)'): json.loads(t)
            tag = f'{embed.split(".")[0]}-{vw}-{lang}' + ('-hi' if tz == 'Pacific/Honolulu' else '')
            if SHOTS:
                await pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)}")
                await pg.wait_for_timeout(900)
                await pg.screenshot(path=f'/home/claude/test/{tag}.png', full_page=True)
            print(f'\n== {tag}: errors={errs} h1={res["h1"]} overflowX={res["overflowX"]} mainland_hidden={res["mainland"]}')
            for k in ('orphans', 'offscreen', 'clipped', 'english'):
                if res[k]: print(f'  {k} ({len(res[k])}):'); [print('    -', x) for x in res[k][:40]]
            await ctx.close()
        for vw in (390, 1280):
            for lang in ('en', 'es'): await run(vw, lang)
        await run(390, 'en', 'Pacific/Honolulu')
        await b.close()
asyncio.run(main())
