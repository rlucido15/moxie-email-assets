"""The "ss" design system used on /nonwarrantable and /dscr (built outside this repo), recreated from the live CSS on Dec 8, 2026.
Dark hero with orbs + gradient type + floating glass cards, overlapping stat band, navy calculator with a white result card,
glass tip cards, pill lists, dark review section, reveal-on-scroll. Use with root classes "mxp ss-js"."""

SS_CSS = r"""
.ss-hero{position:relative;overflow:hidden;background:radial-gradient(1200px 600px at 85% 10%,#16557A 0%,rgba(22,85,122,0) 60%),linear-gradient(160deg,#0E2A47 0%,#071A2E 100%);color:#fff;padding:72px 0 84px}
@media (max-width:760px){.ss-hero{padding:44px 0 56px}}
.ss-hero::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1px,transparent 1px);background-size:26px 26px;pointer-events:none}
.ss-orb{position:absolute;border-radius:50%;filter:blur(70px);opacity:.5;pointer-events:none}
.ss-orb.a{width:420px;height:420px;background:#1C97AE;left:-120px;top:-80px;animation:ssOrbA 18s ease-in-out infinite}
.ss-orb.b{width:360px;height:360px;background:#F46744;right:-120px;bottom:-140px;opacity:.28;animation:ssOrbB 22s ease-in-out infinite}
.ss-orb.c{width:300px;height:300px;background:#2BB5CF;right:30%;top:20%;opacity:.22;animation:ssOrbA 14s ease-in-out infinite reverse}
@keyframes ssOrbA{0%,100%{transform:translate(0,0)}50%{transform:translate(60px,40px)}}
@keyframes ssOrbB{0%,100%{transform:translate(0,0)}50%{transform:translate(-50px,-30px)}}
.ss-hero .mx-wrap{position:relative;z-index:1;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:48px;align-items:center;display:grid !important}
@media (max-width:980px){.ss-hero .mx-wrap{grid-template-columns:minmax(0,1fr);gap:36px}}
.ss-eyebrow{font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:800;color:#7FDCEC}
.mxp .ss-h1{font-size:clamp(36px,5.2vw,62px);line-height:1.04;font-weight:900;color:#fff;letter-spacing:-.01em;margin-top:14px !important}
.ss-grad{background:linear-gradient(90deg,#7FDCEC,#1C97AE,#F7A38A,#7FDCEC) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;animation:ssGrad 9s ease-in-out infinite}
@keyframes ssGrad{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.mxp .ss-lede{font-size:19px;line-height:1.55;color:#D3E3EC;max-width:620px;margin-top:18px !important}
@media (max-width:480px){.mxp .ss-lede{font-size:17px}}
.ss-hero .mx-btns{margin-top:40px !important;margin-bottom:24px !important}
.ss-trust{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;color:#A9C3D3;margin-top:0 !important}
.ss-trust span{display:inline-flex;align-items:center;gap:6px}
.ss-trust span::before{content:"✓";color:#7FDCEC;font-weight:800}
.ss-stage{position:relative;height:360px}
.ss-card{position:absolute;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:18px;padding:12px 15px;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:0 18px 40px rgba(0,0,0,.25);color:#fff}
.ss-card small{display:block;font-size:10px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;color:#A9C3D3}
.ss-card .ss-big{display:block;font-size:26px;font-weight:900;line-height:1.1;margin-top:4px}
.ss-card .ss-sub{display:block;font-size:12px;color:#A9C3D3;margin-top:4px}
.ss-c1{left:9%;top:40px;width:44%;animation:ssF1 4.6s ease-in-out infinite}
.ss-c2{right:0;top:150px;width:46%;animation:ssF2 5.2s ease-in-out infinite;border-color:rgba(127,220,236,.5)}
.ss-c2 .ss-big{color:#7FDCEC}
.ss-c4{right:0;top:0;width:38%;animation:ssF2 5.8s ease-in-out infinite}
.ss-c5{left:10%;right:10%;top:275px;animation:ssF1 5.4s ease-in-out infinite}
@keyframes ssF1{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes ssF2{0%,100%{transform:translateY(0)}50%{transform:translateY(8px)}}
.ss-c4 .ss-ok{display:flex;align-items:center;gap:8px;font-weight:800;font-size:14px}
.ss-c4 .ss-ok::before{content:"✓";display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:50%;background:#2FBF71;color:#fff;font-size:12px}
.mxp .ss-c4 p{color:#C9D6DF;line-height:1.4;font-size:12.5px !important;margin-top:4px !important}
.ss-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:10px}
.ss-steps i{display:block;height:6px;border-radius:4px;background:rgba(255,255,255,.15);overflow:hidden;position:relative}
.ss-steps i::after{content:"";position:absolute;inset:0;width:0;border-radius:4px;transition:width .8s}
.ss-steps i:nth-child(1)::after{background:#1C97AE;transition-delay:.3s}
.ss-steps i:nth-child(2)::after{background:#7FDCEC;transition-delay:1s}
.ss-steps i:nth-child(3)::after{background:#2FBF71;transition-delay:1.7s}
.ss-go .ss-steps i::after{width:100%}
.ss-steps-l{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:6px;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#A9C3D3;font-weight:700}
@media (max-width:980px){.ss-stage{height:auto;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
 .ss-card{position:relative;animation:none;inset:auto !important;width:auto !important}.ss-c4{grid-column:1/-1;order:-1}.ss-c5{grid-column:1/-1}
 .ss-c1 .ss-big,.ss-c2 .ss-big{white-space:nowrap;font-size:clamp(16px,4.8vw,24px) !important}}
@media (max-width:420px){.ss-card{padding:14px}}
.ss-band{margin-top:-40px;position:relative;z-index:2}.ss-band.ss-band-soft{background:linear-gradient(transparent 40px,var(--soft) 40px)}
.ss-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media (max-width:860px){.ss-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.ss-stats li:last-child{grid-column:1/-1}}
.mxp .ss-stats li{background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 12px 30px rgba(14,42,71,.08);padding:20px !important}
.ss-stats b{display:block;font-size:clamp(28px,3.4vw,40px);font-weight:900;color:var(--navy);line-height:1.1}
.ss-stats span{display:block;margin-top:4px;font-size:15px;color:var(--muted)}
.ss-calc{background:var(--navy);color:#fff;border-radius:24px;padding:32px;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:32px;margin-top:24px}
@media (max-width:900px){.ss-calc{grid-template-columns:minmax(0,1fr);padding:22px}}
.ss-calc label,.ss-calc .ss-lab{display:block;font-size:14px;font-weight:700;color:#C9D6DF;margin-bottom:6px}
.ss-calc .ss-f{margin-top:16px}
.ss-calc .ss-f:first-child{margin-top:0}
.mxp .ss-calc input[type=text],.mxp .ss-calc select{width:100%;box-sizing:border-box;border-radius:12px;border:1px solid #39577A;background:#14385C;color:#fff;font-family:inherit;font-size:18px;font-weight:600;padding:12px 14px;height:auto;margin:0}
.mxp .ss-calc select option{color:var(--navy);background:#fff}
.ss-tog{display:grid;grid-template-columns:1fr 1fr;background:#14385C;border:1px solid #39577A;border-radius:14px;padding:4px;gap:4px}
.mxp .ss-tog button{border:0;border-radius:10px;padding:11px 8px;font-family:inherit;font-size:15px;font-weight:800;color:#C9D6DF;background:transparent;cursor:pointer}
.mxp .ss-tog button[aria-pressed="true"]{background:#fff;color:var(--navy)}
.ss-hint{font-size:13px;color:#A9C3D3;line-height:1.45;margin-top:6px !important}
.ss-out{background:#fff;color:var(--navy);border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:14px;justify-content:space-between}
.ss-out small{font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:800;color:var(--muted)}
.ss-out .ss-q{font-size:clamp(30px,9vw,48px);white-space:nowrap;line-height:1;font-weight:900;margin-top:6px;color:#0F7C8F}
.ss-out .ss-row{display:flex;justify-content:space-between;gap:12px;border-top:1px solid var(--line);padding-top:12px;font-size:15px}
.ss-out .ss-row b{font-size:17px;white-space:nowrap}
.ss-out .ss-gain{color:#0F7C8F}
.mxp .ss-out p{color:var(--muted);line-height:1.5;font-size:13px !important}
.ss-cbars{border-top:1px solid var(--line);padding-top:14px;display:flex;flex-direction:column;gap:10px}
.ss-cb{display:grid;grid-template-columns:92px minmax(0,1fr) 84px;gap:10px;align-items:center;font-size:14px;font-weight:700}
.ss-cb i{display:block;height:12px;border-radius:7px;background:var(--soft);overflow:hidden}
.ss-cb b{display:block;height:100%;width:0;border-radius:7px;background:#F7A38A;transition:width .6s cubic-bezier(.2,.8,.2,1)}
.ss-cbq b{background:linear-gradient(90deg,#1C97AE,#7FDCEC)}
.ss-cb em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums}
.ss-cbq em{color:#0F7C8F}
.mxp .ss-calc .ss-note{margin-top:14px !important;font-size:14px;border-radius:12px;padding:12px 14px;background:rgba(127,220,236,.12);color:#D3E3EC}
.mxp .ss-calc .ss-note a{color:#7FDCEC;font-weight:800}
.mxp .ss-calc .ss-note.ss-warn{background:rgba(244,103,68,.16);color:#FFD9CC}
.ss-rv{opacity:1}
.ss-js .ss-rv{opacity:0;transform:translateY(22px);transition:opacity .7s,transform .7s}
.ss-js .ss-rv.ss-in{opacity:1;transform:none}
.ss-tipsec,.ss-glasssec{position:relative;overflow:hidden}
.ss-tipsec::before,.ss-tipsec::after,.ss-glasssec::before,.ss-glasssec::after{content:"";position:absolute;border-radius:50%;filter:blur(70px);pointer-events:none}
.ss-tipsec::before,.ss-glasssec::before{width:520px;height:520px;left:-140px;top:12%;background:rgba(28,151,174,.26)}
.ss-tipsec::after,.ss-glasssec::after{width:420px;height:420px;right:-110px;bottom:-60px;background:rgba(244,103,68,.16)}
.ss-tipsec .mx-wrap,.ss-glasssec .mx-wrap{position:relative;z-index:1}
.ss-tips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:24px !important}
@media (max-width:600px){.ss-tips{grid-template-columns:minmax(0,1fr)}}
.mxp .ss-tips li{display:flex;gap:16px;align-items:flex-start;border-radius:18px;padding:22px !important;-webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%);box-shadow:0 16px 40px rgba(14,42,71,.1),inset 0 1px 0 rgba(255,255,255,.9);background:linear-gradient(140deg,rgba(255,255,255,.66),rgba(255,255,255,.38)) !important;border:1px solid rgba(255,255,255,.85) !important}
.mxp .ss-tips li::before{content:none !important;display:none !important}
.ss-tip-ic{flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,rgba(227,245,249,.95),rgba(205,237,243,.85));color:#127C8F;box-shadow:inset 0 0 0 1px rgba(28,151,174,.18)}
.ss-tip-ic svg{width:24px;height:24px}
.ss-tips h3{font-size:18px;font-weight:800;margin-top:2px !important}
.ss-tips p{font-size:15px;color:var(--muted);margin-top:6px !important}
.mxp .ss-glass{-webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%);background:linear-gradient(140deg,rgba(255,255,255,.66),rgba(255,255,255,.38)) !important;border:1px solid rgba(255,255,255,.85) !important;box-shadow:0 16px 40px rgba(14,42,71,.1),inset 0 1px 0 rgba(255,255,255,.9) !important}
.ss-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px}
@media (max-width:1000px){.ss-ways{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.ss-ways{grid-template-columns:minmax(0,1fr)}}
.ss-ways .mx-card{padding:24px;transition:transform .25s,box-shadow .25s}
.ss-ways .mx-card:hover{transform:translateY(-4px);box-shadow:0 16px 34px rgba(14,42,71,.12)}
.ss-ways h3{font-size:21px;font-weight:800}
.ss-ways p{color:var(--muted);font-size:16px}
.ss-num{font-size:14px;font-weight:900;color:var(--orange);letter-spacing:.08em}
.ss-props{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px !important}
.mxp .ss-props li{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;font-weight:700;font-size:15px;color:var(--navy);padding:10px 16px !important}
.ss-props svg{color:#1C97AE;flex:0 0 auto}
.mxp .ss-props li.ss-noq{background:#FFF1E8;border-color:#F7C8B5;color:#B5441F}
.ss-props li.ss-noq svg{color:#B5441F}
.ss-rev{background:linear-gradient(160deg,#0E2A47 0%,#071A2E 100%);color:#fff;position:relative;overflow:hidden}
.ss-rev .mx-h2{color:#fff}
.ss-rev-top{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px}
.ss-stars{color:#F4B63F;letter-spacing:2px}
.ss-revs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:28px}
@media (max-width:760px){.ss-revs{grid-template-columns:minmax(0,1fr)}}
.mxp .ss-revs figure,.mxp .ss-revs .ss-story{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:20px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px;transition:transform .25s,border-color .25s;margin:0 !important;padding:24px 26px !important}
.ss-revs figure:hover{transform:translateY(-4px);border-color:rgba(127,220,236,.5)}
.mxp .ss-revs blockquote{font-size:17px;line-height:1.55;color:#E6EEF3;margin:0 !important;padding:0 !important;border:0 !important}
.mxp .ss-revs blockquote p{color:#E6EEF3 !important}
.ss-revs figcaption{margin-top:auto;display:flex;align-items:center;gap:10px;font-weight:800}
.ss-revs figcaption i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:50%;background:#1C97AE;color:#fff;font-size:15px}
.ss-revs figcaption small{display:block;font-weight:600;font-size:13px;color:#A9C3D3}
.mxp .ss-story p{color:#D3E3EC;font-size:17px}
.mxp .ss-story h3{font-size:22px;font-weight:800;color:#fff}
.mxp .ss-rev a.ss-all{color:#7FDCEC;font-weight:800}
@media (prefers-reduced-motion:reduce){.ss-orb,.ss-card,.ss-grad{animation:none !important}.ss-js .ss-rv{opacity:1;transform:none;transition:none}.ss-steps i::after,.ss-cb b{transition:none !important}}
"""

# hero entrance, reveal on scroll, number count-up (data-ss-count="20" data-suf="%" data-pre="$")
SS_JS = r"""
(function () {
  var hero = root.querySelector('.ss-hero'); if (hero) setTimeout(function () { hero.classList.add('ss-go'); }, 120);
  var els = root.querySelectorAll('.ss-rv');
  var count = function (b) {
    var n = parseFloat(b.getAttribute('data-ss-count')), pre = b.getAttribute('data-pre') || '', suf = b.getAttribute('data-suf') || '';
    if (isNaN(n) || b.__done) return; b.__done = 1;
    var t0 = null, dur = 900;
    var step = function (t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur), v = Math.round(n * (1 - Math.pow(1 - k, 3)));
      b.textContent = pre + v.toLocaleString('en-US') + suf; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  var show = function (el) { el.classList.add('ss-in'); el.querySelectorAll('[data-ss-count]').forEach(count); };
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { els.forEach(function (el) { el.classList.add('ss-in'); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } }); }, { threshold: .15 });
  els.forEach(function (el) { io.observe(el); });
})();
"""
