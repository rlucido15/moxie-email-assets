"""Shared pieces for the physician loan pages (physician.py = Hawaii, physician_us.py = national)."""
ICO = {
 'phone': '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'steth': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3v6a5 5 0 0 0 10 0V3"/><path d="M10 14v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="12" r="2"/></svg>',
 'cap': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><path d="M8 14l2.5 2.5L16 11"/></svg>',
 'up': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>',
}

EXTRA_CSS = r"""
.mx-crumb{font-size:14px;color:var(--muted);padding-top:20px}
.mx-crumb ol{display:flex;flex-wrap:wrap;gap:6px}
.mx-crumb li+li::before{content:"›" !important;display:inline !important;margin-right:6px;color:#8A97A3}
.mx-crumb a{color:var(--muted);text-decoration:underline;text-underline-offset:2px}
.mx-note{font-size:14px;color:var(--muted);margin-top:14px !important}
.mx-confirm{background:#FFF1A8;color:#5C4400;font-weight:700;font-size:.85em;padding:1px 6px;border-radius:5px;letter-spacing:0}
.mx-two{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:48px;align-items:start}
.mx-two-faq{grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr)}
@media (max-width:860px){.mx-two,.mx-two-faq{grid-template-columns:minmax(0,1fr);gap:28px}}
.mx-prose{display:flex;flex-direction:column;gap:16px;color:#344455}
.mx-prose p{font-size:18px}
.mx-box{background:var(--soft);border:1px solid var(--line);border-radius:20px;padding:28px}
.mx-box h3{font-size:22px;font-weight:700;margin-bottom:14px !important}
.mxp.mxp .mx-dlist li{display:flex;gap:12px;align-items:flex-start;padding:10px 0 !important;border-top:1px solid var(--line)}
.mx-dlist li:first-child{border-top:0}
.mx-dlist .mx-ck{margin-top:1px}
.mx-feat{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}
.mx-feat .mx-card:hover{transform:none}
.mx-tbl-box{overflow-x:auto;border:1px solid var(--line);border-radius:18px;background:#fff;-webkit-overflow-scrolling:touch}
.mxp table{width:100%;border-collapse:collapse;min-width:720px;font-size:16px;margin:0}
.mxp th,.mxp td{padding:14px 16px;text-align:left;border:0;border-bottom:1px solid var(--line);vertical-align:top;background:none;color:var(--navy)}
.mxp thead th{font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px;color:var(--muted);background:var(--soft)}
.mxp tbody tr:last-child th,.mxp tbody tr:last-child td{border-bottom:0}
.mxp tbody th{font-weight:700}
.mxp tr.mx-hl th,.mxp tr.mx-hl td{background:#EAF7FA}
.mx-src{font-size:13px;color:var(--muted);margin-top:12px !important}
.mx-points{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:20px;margin-top:32px}
.mx-points h3{font-size:20px;font-weight:700;margin-bottom:6px !important}
.mx-points p{color:var(--muted);font-size:16px}
.mx-steps{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px;margin-top:28px !important}
.mxp.mxp .mx-steps li{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px !important;position:relative}
.mx-steps li::before{counter-increment:s;content:counter(s) !important;display:inline-flex !important;width:36px;height:36px;border-radius:50%;background:var(--navy);color:#fff;font-weight:800;align-items:center;justify-content:center;margin-bottom:12px}
.mx-steps h3{font-size:19px;font-weight:700;margin-bottom:6px !important}
.mx-steps p{color:var(--muted);font-size:16px}
.mx-tenure{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}
.mx-tenure .mx-card:hover{transform:none}
.mx-tag{align-self:flex-start;background:#E3F5F9;color:#0F5F6E;font-weight:700;font-size:13px;padding:4px 10px;border-radius:999px}
.mx-callout{margin-top:20px;border-left:4px solid var(--orange);background:#FFF6F3;border-radius:0 16px 16px 0;padding:20px 24px}
.mx-callout p{color:#3A2A24}
.mx-story{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
@media (max-width:860px){.mx-story{grid-template-columns:minmax(0,1fr);gap:28px}}
.mxp .mx-quote{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:24px;padding:32px}
.mx-quote blockquote p{color:#fff !important;font-size:21px;line-height:1.45;font-weight:500}
.mx-quote figcaption{margin-top:16px;color:#BFE6EE;font-size:15px;font-weight:600}
.mx-stars{color:#FFC94D;letter-spacing:2px;font-size:18px;margin-bottom:12px}
.mxp .mx-dark a.mx-lnk{color:#7FDCEC;font-weight:700}
.mx-mainland{font-size:15px;margin-top:16px !important;color:#C9D6DF}
.mx-fineprint{display:flex;flex-direction:column;gap:10px;margin-top:40px}
.mxp .mx-nowrap{white-space:nowrap}
@media (max-width:420px){.mxp .mx-btns .mx-btn{width:100%}}
"""



# Hero "down payment drop" card (from the national page), shared with the Hawaii page
HERO_CSS = '.mxp .ss-dp{left:50%;top:50%;width:min(420px,92%);transform:translate(-50%,-50%);padding:24px 26px !important}.mxp .ss-dpn{display:block;font-size:52px;font-weight:800;line-height:1;color:#7FDCEC;margin:8px 0 6px;font-variant-numeric:tabular-nums}.mxp .ss-dpr{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:14px;font-size:14px;color:#DCE6EC}.mxp .ss-dpr b{color:#fff;font-variant-numeric:tabular-nums}.mxp .ss-dpt{height:12px;border-radius:6px;background:rgba(255,255,255,.12);margin-top:6px;overflow:hidden}.mxp .ss-dpt i{display:block;height:100%;border-radius:6px;width:100%}.mxp .ss-dpt1 i{background:#F7A48E}.mxp .ss-dpt2 i{background:linear-gradient(90deg,#1C97AE,#7FDCEC);transition:width 1.6s cubic-bezier(.6,0,.2,1)}.mxp .ss-pmi{display:inline-block;margin-top:16px;border:2px solid #2FBF71;color:#7FE3B5;font-weight:800;font-size:14px;padding:4px 12px;border-radius:8px;transform:rotate(-6deg) scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}.mxp .ss-pmi.ss-on{transform:rotate(-6deg) scale(1)}.mxp .ss-med{position:absolute;top:-22px;right:-18px;display:flex;align-items:center;gap:8px;padding:9px 12px;border-radius:14px;background:rgba(14,42,71,.82);border:1px solid rgba(127,220,236,.45);box-shadow:0 10px 24px rgba(0,0,0,.3);backdrop-filter:blur(8px);animation:ssF2 5s ease-in-out infinite}.mxp .ss-medx{width:34px;height:34px;border-radius:10px;background:#1C97AE;color:#fff;display:grid;place-items:center;animation:ssPulse 1.6s ease-in-out infinite}.mxp .ss-ecg{color:#7FDCEC;stroke-dasharray:130;stroke-dashoffset:130;animation:ssEcg 1.6s linear infinite}@keyframes ssPulse{0%,100%{transform:scale(1);box-shadow:0 0 0 0 rgba(28,151,174,.6)}20%{transform:scale(1.12)}40%{transform:scale(1);box-shadow:0 0 0 10px rgba(28,151,174,0)}}@keyframes ssEcg{0%{stroke-dashoffset:130}60%{stroke-dashoffset:0}100%{stroke-dashoffset:-130}}@media (max-width:980px){.mxp .ss-med{right:14px;top:-20px}}@media (prefers-reduced-motion:reduce){.mxp .ss-med,.mxp .ss-medx{animation:none !important}.mxp .ss-ecg{animation:none !important;stroke-dashoffset:0}}@media (max-width:980px){.mxp .ss-dp{grid-column:1/-1;transform:none !important;left:auto;top:auto}}@media (prefers-reduced-motion:reduce){.mxp .ss-dpt2 i,.mxp .ss-pmi{transition:none !important}}.mxp .ss-hib{position:absolute;right:-20px;bottom:-26px;display:flex;align-items:center;gap:10px;padding:10px 14px 10px 10px;border-radius:14px;background:rgba(14,42,71,.88);border:1px solid rgba(255,255,255,.22);box-shadow:0 10px 24px rgba(0,0,0,.3);backdrop-filter:blur(8px);animation:ssF1 5.6s ease-in-out infinite}.mxp .ss-hib-i{width:34px;height:34px;border-radius:10px;background:#F46744;color:#fff;display:grid;place-items:center;flex:none}.mxp .ss-hib-i svg{width:18px;height:18px}.mxp .ss-hib strong{display:block;font-size:14px;color:#fff;line-height:1.2}.mxp .ss-hib a{color:#7FDCEC !important;font-weight:700;font-size:15px;text-decoration:none}@media (max-width:980px){.mxp .ss-hib{right:14px;bottom:-24px}}@media (prefers-reduced-motion:reduce){.mxp .ss-hib{animation:none !important}}'
_HERO_JS = "// hero: conventional 20% down counts down to the doctor loan's $0\n(function () {\n  var n = root.querySelector('#mxh-n'), d = root.querySelector('#mxh-d'), bar = root.querySelector('#mxh-b'), pm = root.querySelector('#mxh-p');\n  if (!n) return;\n  var f = function (v) { return '$' + Math.round(v).toLocaleString('en-US'); };\n  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { bar.style.width = '0%'; pm.classList.add('ss-on'); return; }\n  function run() {\n    bar.style.transition = 'none'; bar.style.width = '100%'; n.textContent = d.textContent = f(__AMT__); pm.classList.remove('ss-on');\n    void bar.offsetWidth;\n    setTimeout(function () {\n      bar.style.transition = ''; bar.style.width = '0%';\n      var t0 = performance.now();\n      (function tick(t) {\n        var k = Math.min(1, (t - t0) / 1600), v = __AMT__ * Math.pow(1 - k, 3);\n        n.textContent = d.textContent = f(v);\n        if (k < 1) requestAnimationFrame(tick); else pm.classList.add('ss-on');\n      })(t0);\n    }, 900);\n  }\n  run(); setInterval(function () { if (!document.hidden) run(); }, 6500);\n})();"
def hero_js(amount):
    return _HERO_JS.replace("__AMT__", str(int(amount)))
def hero_card(amount, extra=""):
    a = "${:,}".format(int(amount))
    return ('<div class="ss-card ss-dp"><div class="ss-med" aria-hidden="true"><span class="ss-medx"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/></svg></span>'
      '<svg class="ss-ecg" viewBox="0 0 96 32" width="96" height="32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M2 18h22l5-10 7 20 6-14 4 4h48"/></svg></div><small>Down payment</small>'
      '<span class="ss-dpn" id="mxh-n">$0</span>'
      f'<div class="ss-dpr"><span>Conventional, 20% down</span><b>{a}</b></div><div class="ss-dpt ss-dpt1"><i></i></div>'
      '<div class="ss-dpr"><span>Doctor loan</span><b id="mxh-d">$0</b></div><div class="ss-dpt ss-dpt2"><i id="mxh-b"></i></div>'
      '<span class="ss-pmi" id="mxh-p"><span aria-hidden="true">&#10003; </span><span>No PMI</span></span>' + extra + '</div>')
