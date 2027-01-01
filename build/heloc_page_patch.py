"""Edits for the /heloc page block, which is maintained in Lofty rather than in this repo. Writes out/heloc-page-patch.json:
ops are applied in order to the block's code: {"f": find, "r": replace, "n": expected count} or {"from","to","r"} (replace from..to inclusive)."""
import json
IC = lambda p: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
OPTS = [('renovation', 'Home renovation', '<rect x="3" y="4" width="14" height="5" rx="1"/><path d="M17 6.5h3.5v5H12v3"/><rect x="10.5" y="14.5" width="3" height="6" rx="1"/>'),
        ('debt', 'Pay off debt', '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>'),
        ('keep', 'Get cash, keep my rate', '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
        ('sell', 'Prep to sell', '<path d="M12 3H4v8l9 9 8-8z"/><path d="M8 7.5h.01"/>'),
        ('equity', 'Something else', '<path d="M5 12h.01M12 12h.01M19 12h.01" stroke-width="3.2"/>')]
btns = ''.join(f'<button type="button" data-why="{k}" aria-pressed="{"true" if k == "renovation" else "false"}">{IC(i)}<span>{t}</span></button>' for k, t, i in OPTS)
WHY = f'''<!-- Reason toggle: swaps the headline, picture, estimator wording and closing copy (see the script under the hero) -->
  <style>
  .mxfh .why{{padding:40px 0 0}}
  .mxfh .why-q{{margin:0 0 12px;font-size:18px;font-weight:700;color:var(--navy);line-height:1.3}}
  .mxfh .why-b{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;padding:6px;border-radius:16px;background:var(--tint)}}
  .mxfh .why-b button{{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;margin:0;padding:8px 10px;border:0;border-radius:11px;background:transparent;color:var(--navy);font:600 16px/1.2 Barlow,system-ui,sans-serif;letter-spacing:0;text-transform:none;text-align:center;cursor:pointer;transition:background .15s,color .15s}}
  .mxfh .why-b button span{{text-wrap:balance}}
  .mxfh .why-b svg{{flex:none;width:20px;height:20px;color:var(--teal-d)}}
  .mxfh .why-b button:hover{{background:#fff}}
  .mxfh .why-b button:focus-visible{{outline:3px solid var(--navy);outline-offset:2px}}
  .mxfh .why-b button[aria-pressed="true"]{{background:var(--navy);color:#fff}}
  .mxfh .why-b button[aria-pressed="true"] svg{{color:#7FD6E4}}
  .mxfh .why+.hero{{padding-top:44px}}
  .mxfh .offer-top .ot-in{{padding-top:18px;padding-bottom:18px}}
  @media (max-width:1000px){{.mxfh .why-b svg{{display:none}}.mxfh .why-b button{{font-size:15px}}}}
  @media (max-width:700px){{.mxfh .why{{padding-top:24px}}.mxfh .why-q{{font-size:17px;margin-bottom:10px}}.mxfh .why-b{{grid-template-columns:repeat(2,minmax(0,1fr))}}.mxfh .why-b button{{min-height:46px;padding:6px 8px}}.mxfh .why-b button:last-child{{grid-column:1/-1}}.mxfh .why+.hero{{padding-top:28px}}}}
  @media (prefers-reduced-motion:no-preference){{.mxfh.why-in #mxfh-h1,.mxfh.why-in #mxfh-subhead,.mxfh.why-in .photo,.mxfh.why-in .debtviz,.mxfh.why-in .keepviz,.mxfh.why-in .eqviz{{animation:mxwhy .35s ease-out}}@keyframes mxwhy{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}}}
  </style>
  <div class="why"><div class="wrap"><p class="why-q" id="mxfh-why-q">What’s your HELOC for?</p><div class="why-b" role="group" aria-labelledby="mxfh-why-q">{btns}</div></div></div>
  '''
RENO = """var A={
    renovation:{h:'Start Your Renovation in Days, Not&nbsp;Months.',s:'Turn your home’s equity into your project budget at a low fixed rate, with funds in as few as 3&nbsp;days, and $0 out of pocket.',e:'toward your project',eh:'How much can you put toward your project?',s3h:'Start your project',s3:'Funds arrive days after the 3&#8209;day rescission period, so your project can get started.',fin:'Lock in your project budget'},"""
JS = """var q=new URLSearchParams(location.search), k=(q.get('angle')||q.get('utm_content')||'').toLowerCase();
  if(!Object.prototype.hasOwnProperty.call(A,k)) k='renovation';
  var root=document.querySelector('.mxfh'), btns=root.querySelectorAll('[data-why]');
  function show(key){
    var a=A[key], d=A.renovation;
    window.mxfhAngle=key; window.mxfhEstLabel=a.e;
    ['debt','keep','equity','sell'].forEach(function(x){ root.classList.toggle('a-'+x,x===key); });
    btns.forEach(function(b){ b.setAttribute('aria-pressed',b.getAttribute('data-why')===key?'true':'false'); });
    var set=function(id,v){ var el=document.getElementById(id); if(el) el.innerHTML=v; };
    set('mxfh-h1',a.h); set('mxfh-subhead',a.s); set('mxfh-est-h',a.eh||d.eh); set('mxfh-s3h',a.s3h||d.s3h); set('mxfh-s3',a.s3||d.s3); set('mxfh-fin1',a.fin||d.fin);
    var amt=document.getElementById('mxfh-amt'), sub=document.getElementById('mxfh-sub'); if(amt&&sub&&amt.className==='est-amt') sub.textContent=a.e;
  }
  window.mxfhAngle=k;
  if(k!=='renovation'){ show(k); if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',function(){ show(window.mxfhAngle); }); }
  btns.forEach(function(b){ b.addEventListener('click',function(){
    var key=b.getAttribute('data-why'); if(key===window.mxfhAngle) return;
    show(key); root.classList.remove('why-in'); void root.offsetWidth; root.classList.add('why-in');
    try{ var u=new URL(location.href); if(key==='renovation') u.searchParams.delete('angle'); else u.searchParams.set('angle',key); history.replaceState(history.state,'',u.href); }catch(e){}
    try{ if(typeof window.gtag==='function') window.gtag('event','heloc_reason_select',{page:'heloc',reason:key,send_to:'G-QK728GG22P'}); }catch(e){}
  }); });
})();"""
NEED0 = "Just your driver’s license and your online banking login, which lets you securely link your bank account. Most people finish in minutes."
NEED1 = "Your driver’s license, your Social Security number and your online banking login, which lets you securely link your bank account. Most people finish in minutes."
RATE0 = "Yes. Your initial draw has a fixed rate, with your choice of a 10, 15, 20, or 30-year term. Any later draws are priced at the time you take them."
RATE1 = "Yes, except on card purchases. Your first draw, later cash draws and balance transfers each get a fixed rate, set when you take them. You can choose a 10, 15, 20, or 30-year term (30 years is for lines over $25,000). Purchases made with the HELOC card have a variable rate based on the WSJ Prime Rate."
faq = [{"f": NEED0, "r": NEED1, "n": 2}, {"f": RATE0, "r": RATE1, "n": 2}]
ops = faq + [{"f": '<div class="hero">', "r": WHY + '<div class="hero">', "n": 1}, {"f": "var A={", "r": RENO, "n": 1},
  {"f": "eh:'How much of your equity could you put to work?'}", "r": "eh:'How much of your equity could you put to work?',s3h:'Put your equity to work',s3:'Funds arrive days after the 3&#8209;day rescission period, ready for what’s next.',fin:'Lock in a low fixed rate'}", "n": 1},
  {"from": "var q=new URLSearchParams(location.search), k=", "to": "})();", "r": JS}]
# Jan 1, 2027 (second pass): in-person signing footnote on /heloc and /loc; Hawaii/Missouri/Nevada line on one line (/heloc only)
SIGN3 = "Online signing isn’t available in every state. In Texas, and anywhere else online signing isn’t allowed, you’ll sign in person instead."
sign = [{"f": "Apply in minutes and sign online from home.</p>", "r": "Apply in minutes and sign online from home.<sup>3</sup></p>", "n": 1},
  {"f": "Close with an online notary from your couch.</p>", "r": "Close with an online notary from your couch.<sup>3</sup></p>", "n": 1},
  {"f": "Either way, you sign from home with an online notary.</p>", "r": "Either way, you sign from home with an online notary.<sup>3</sup></p>", "n": 1},
  {"f": "Enroll during account opening.</p>", "r": "Enroll during account opening.</p>\n        <p><sup>3</sup> " + SIGN3 + "</p>", "n": 1}]
line = [{"f": "margin:12px 0 0;max-width:760px;text-wrap:pretty}", "r": "margin:12px 0 0;max-width:none;text-wrap:balance}", "n": 1}]
# Jan 1, 2027 (third pass): first/second lien section and two FAQs
import lien_block as LB
en = lambda a, b: a
sec = ('<!-- FIRST / SECOND LIEN -->\n  <div id="lien-options" style="padding:72px 0 0"><style>' + LB.LN_CSS.strip() + '#lien-options .ln-s{margin:12px 0 0;font-size:18px;line-height:1.55;color:#4A5868}#lien-options h2.ln-h{margin:0;font-size:clamp(28px,3.4vw,44px);line-height:1.1;font-weight:800;color:#0E2A47;text-transform:none;letter-spacing:-.01em;text-wrap:balance}</style>\n'
  + f'  <div class="wrap rv"><span class="ln-k">{LB.K[0]}</span><h2 class="ln-h">{LB.H[0]}</h2><p class="ln-s">{LB.SUB[0]}</p>{LB.cards(en)}</div></div>\n  ')
def addq(q, before):
    v = f'<summary>{q[0]}<span class="pm" aria-hidden="true"></span></summary>\n            <p>{q[2]}</p>\n          </details>\n          <details class="q">\n            <summary>{before}'
    j = f'"name":"{q[0]}","acceptedAnswer":{{"@type":"Answer","text":"{q[2]}"}}}},{{"@type":"Question","name":"{before}"'
    return [{"f": '<summary>' + before, "r": v, "n": 1}, {"f": f'"name":"{before}"', "r": j, "n": 1}]
lien = [{"f": '<div class="est-sec">', "r": sec + '<div class="est-sec">', "n": 1}] + addq(LB.Q1, "Are there fees?") + addq(LB.Q2, "What kinds of homes qualify?")
json.dump({'heloc': ops, 'loc': faq, 'heloc2': sign + line, 'loc2': sign, 'lien': lien}, open('/home/claude/build/out/heloc-page-patch.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
N = '\u00a0'
ES = {SIGN3: "La firma en línea no está disponible en todos los estados. En Texas, y donde no se permita la firma en línea, firmarás en persona.",
 NEED1: "Tu licencia de conducir, tu número de Seguro Social y tu acceso a la banca en línea, que te permite vincular tu cuenta bancaria de forma segura. La mayoría termina en minutos.",
 RATE1: "Sí, excepto en las compras con tarjeta. Tu primera disposición, las disposiciones de efectivo posteriores y las transferencias de saldo tienen tasa fija, que se define cuando las tomas. Puedes elegir un plazo de 10, 15, 20 o 30 años (30 años es para líneas de más de $25,000). Las compras con la tarjeta del HELOC tienen una tasa variable basada en la tasa Prime del WSJ.",
 "What’s your HELOC for?": "¿Para qué quieres tu HELOC?", "Home renovation": "Remodelar mi casa", "Pay off debt": "Pagar deudas", "Get cash, keep my rate": "Efectivo con mi misma tasa", "Prep to sell": "Preparar la venta", "Something else": "Otra cosa",
 "Pay Off High-Interest Debt With Your Home’s Equity.": f"Paga deudas con intereses altos con el valor de tu{N}casa.",
 "Swap credit card rates for a low fixed rate, with funds in as few as 3 days, and $0 out of pocket.": "Cambia las tasas de tarjetas de crédito por una tasa fija baja, con fondos en tan solo 3 días y $0 de tu bolsillo.",
 "available to pay off balances": "disponible para pagar saldos", "How much could you put toward paying off balances?": f"¿Cuánto podrías destinar a pagar tus{N}saldos?",
 "Pay off your balances": f"Paga tus{N}saldos", "Funds arrive days after the 3‑day rescission period, so you can pay off your balances.": "Los fondos llegan días después del periodo de rescisión de 3 días, para que puedas pagar tus saldos.",
 "Lock in one fixed-rate payment": f"Asegura un solo pago con tasa{N}fija",
 "Need Cash? Keep Your Low Mortgage Rate.": f"¿Necesitas efectivo? Conserva la tasa baja de tu{N}hipoteca.",
 "A home equity line is separate from your current mortgage, so your rate stays put. Low fixed rate, funds in as few as 3 days, and $0 out of pocket.": "Una línea sobre el valor de tu casa es independiente de tu hipoteca actual, así que tu tasa no cambia. Tasa fija baja, fondos en tan solo 3 días y $0 de tu bolsillo.",
 "available without refinancing": "disponible sin refinanciar", "How much could you access without refinancing?": f"¿A cuánto podrías acceder sin{N}refinanciar?",
 "Put your equity to work": f"Pon a trabajar el valor de tu{N}casa", "Funds arrive days after the 3‑day rescission period, while your first mortgage stays the same.": "Los fondos llegan días después del periodo de rescisión de 3 días, y tu primera hipoteca se queda igual.",
 "Keep your rate, get the cash": f"Conserva tu tasa y recibe el{N}efectivo",
 "Your Home’s Equity, Available in Days.": f"El valor de tu casa, disponible en{N}días.",
 "Turn your equity into cash for what’s next at a low fixed rate, with funds in as few as 3 days, and $0 out of pocket.": "Convierte el valor de tu casa en efectivo para lo que sigue a una tasa fija baja, con fondos en tan solo 3 días y $0 de tu bolsillo.",
 "available from your home’s equity": "disponible del valor de tu casa", "How much of your equity could you put to work?": f"¿Cuánto del valor de tu casa podrías{N}usar?",
 "Funds arrive days after the 3‑day rescission period, ready for what’s next.": "Los fondos llegan días después del periodo de rescisión de 3 días, listos para lo que sigue.", "Lock in a low fixed rate": f"Asegura una tasa fija{N}baja",
 "Renovate Before You List, Starting in Days.": f"Remodela antes de vender y empieza en{N}días.",
 "Fund pre-listing updates with your home’s equity at a low fixed rate, with funds in as few as 3 days, and $0 out of pocket.": "Paga las mejoras previas a la venta con el valor de tu casa a una tasa fija baja, con fondos en tan solo 3 días y $0 de tu bolsillo.",
 "toward your pre-listing updates": "para tus mejoras antes de vender", "How much could you put toward pre-listing updates?": f"¿Cuánto podrías destinar a mejoras antes de{N}vender?"}
p = '/home/claude/build/es/heloc.json'
d = json.load(open(p, encoding='utf-8'))
for a, b in [LB.H, LB.SUB, LB.K, LB.M, LB.N1, LB.N2, LB.HE, LB.OLD] + [x for c in LB.CARDS3 for x in c[1:]]: ES[a] = b
for q in (LB.Q1, LB.Q2): ES[q[0]], ES[q[2]] = q[1], q[3]
for k in list(d['t']):
    if 'as little as' in k: d['t'][k.replace('as little as', 'as few as')] = d['t'][k]
d['t'].update(ES)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(d, open('/home/claude/moxie-email-assets/website/es/heloc.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('patch ok', len(d['t']))
