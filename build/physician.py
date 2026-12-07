"""Physician home loans in Hawaii (/physician-loans-hawaii).

Facts verified Dec 6, 2026 (sources listed in SOURCES below and in the delivery notes).
Visible [CONFIRM] markers (class mx-confirm) are Moxie-specific facts to confirm before publishing; remove them in CONFIRM below.
"""
import re, html
from common import *

PAGE = "physician-loans-hawaii"
PATH = "/" + PAGE
TITLE = "Physician Loans in Hawaii: Doctor Home Loans | Moxie"
DESC = ("Hawaii physician and doctor home loans with 0–10% down, no PMI and closing on your signed contract. "
        "See 2027 county limits. Call 808.818.5618.")
STORY = "/blog/nominated-for-hawaii-s-doctor-of-the-year-we-helped-her-make-hawaii-home"
HCDN, HCDN_M = "https://cdn.jsdelivr.net/gh/rlucido15/moxie-email-assets@7c56298/website/", "https://cdn.jsdelivr.net/gh/rlucido15/moxie-email-assets@f1af2af/website/"

# Set to False once every [CONFIRM] item is resolved (and edit the copy it sits next to).
SHOW_CONFIRM = True
def confirm(t):
    return f' <span class="mx-confirm" data-mx-noi18n>[CONFIRM: {t}]</span>' if SHOW_CONFIRM else ''

def cta(pos, text, cls='mx-btn mx-btn-p'):
    return f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={PAGE}_{pos}">{text}</a>'

def call(pos, cls='mx-btn mx-btn-o'):
    return f'<a class="{cls}" data-call="{pos}" href="tel:{HI_TEL}">Call {HI_PHONE}</a>'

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
.mx-points{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px;margin-top:32px}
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

# ---------------------------------------------------------------- data
MEDIANS = [  # (island, county, Oct 2026 median single-family, 2027 one-unit conforming limit)
    ("Oahu", "Honolulu County", 1150000, 1283100),
    ("Maui County", "Maui, Molokai, Lanai", 1179000, 1299500),
    ("Kauai", "Kauai County", 1300000, 1283100),
    ("Hawaii Island", "Hawaii County", 509000, 1283100),
]
money = lambda n: "${:,.0f}".format(n)

FAQS = [
 ("Who qualifies for a physician loan in Hawaii?",
  "<p>Most programs accept MD and DO physicians and DDS and DMD dentists, including residents and fellows. Some lenders also include podiatrists (DPM), optometrists (OD), veterinarians (DVM), pharmacists (PharmD) and nurse anesthetists (CRNA).</p>"
  "<p>The home has to be your primary residence, and you'll need to meet the lender's credit score minimum, often 680 to 720 or higher for the lowest down payments.</p>"),
 ("Can residents and fellows get a physician loan?",
  "<p>Yes, many programs are open to residents and fellows. Lenders usually qualify you on your current salary, or on a signed contract for your next position if it starts within their window.</p>"),
 ("How much do I need to put down?",
  "<p>Often 0% to 10%. Many lenders finance 100% up to about $1.5 million to $2 million, depending on your credit score, and 90% to 95% on larger loans. You'll still need money for closing costs and, with some lenders, reserves.</p>"),
 ("Do physician loans have PMI?",
  "<p>No. Physician loans generally don't charge private mortgage insurance, even with less than 20% down. That's the biggest difference from a low down payment conventional loan.</p>"),
 ("How are my student loans counted?",
  "<p>It depends on the lender. Some leave out loans deferred for 12 months or more, some use your documented income-driven repayment amount, and some count a small share of the balance, such as 0.5%.</p>"
  "<p>Standard conventional guidelines count a deferred loan at 1% of the balance, which is why a physician program can often qualify you for more.</p>"),
 ("Can I close before I start my job in Hawaii?",
  "<p>Usually, yes. With a fully signed employment contract, many physician programs let you close 60 to 90 days before your start date, and some allow up to 150 days.</p>"
  "<p>Conventional loans also accept an offer letter, but your start date has to fall within 90 days after closing.</p>"),
 ("Is a physician loan better than a conventional or VA loan?",
  "<p>Not always. With 20% down, a conventional loan may price better. Veterans with full entitlement can buy with 0% down and no VA loan limit.</p>"
  "<p>A physician loan tends to win when you want to keep your cash, skip PMI, or need a loan above the conforming limit. We'll price your options side by side.</p>"),
 ("Can I use a physician loan on a leasehold home or condo?",
  "<p>Sometimes. Each physician program sets its own property rules, and some exclude leasehold homes, condotels or non-warrantable condos. For leasehold, lenders typically want the lease to run at least five years past the end of the loan.</p>"
  "<p>Send us the listing early and we'll confirm which programs fit. If the building is non-warrantable, see our <a href=\"/nonwarrantable\">non-warrantable condo loans</a>.</p>"),
 ("What's the most I can borrow with a physician loan in Hawaii?",
  "<p>Many programs go to $2 million, and some to $2.5 million or more, usually with a bigger down payment as the loan grows. Your income, debts and credit score set the final number.</p>"),
 ("Can I buy in Hawaii before I move from the mainland?",
  "<p>Yes. Get pre-approved on your contract, tour with a Hawaii agent by video, and time your closing inside your lender's start-date window. Call our Hawaii team at 808.818.5618 to map out your timeline.</p>"),
]

def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s.replace('</p><p>', ' ')))).strip().replace(' .', '.').replace(' ,', ',')

# ---------------------------------------------------------------- markup
img = (f'<img src="{HCDN}hawaii-hero-800.webp" srcset="{HCDN_M}hawaii-hero-480.webp 480w, {HCDN_M}hawaii-hero-640.webp 640w, '
       f'{HCDN}hawaii-hero-800.webp 800w, {HCDN}hawaii-hero-1400.webp 1400w" sizes="(max-width:900px) 100vw, 560px" width="1400" height="900" '
       f'fetchpriority="high" alt="Hawaii family reviewing paperwork with their agent outside their new home">')

rows = ''.join(
    f'<tr><th scope="row">{isl}<br><span class="mx-muted" style="font-weight:400;font-size:14px">{cty}</span></th>'
    f'<td>{money(med)}</td><td>{money(med * 0.2)}</td><td>{money(lim)}</td></tr>' for isl, cty, med, lim in MEDIANS)

CMP = [
 ("Physician loan", True, "0%–10%, by lender and loan size", "None",
  "Flexible: deferred loans may be left out or counted at a reduced amount", "Commonly up to $2M–$2.5M"),
 ("Conventional", False, "As little as 3%", "PMI if under 20% down",
  "Payment on your credit report; deferred loans count at 1% of the balance or a full payment", "Up to $1,283,100 ($1,299,500 in Maui County)"),
 ("VA", False, "0%", "None; one-time funding fee of 2.15% on first use with under 5% down",
  "Left out if deferred 12+ months past closing; otherwise the higher of your payment or 5% of the balance divided by 12", "No VA limit with full entitlement"),
 ("Jumbo", False, "Often 10%–20%", "Usually none", "Standard rules: your payment counts", "Above $1,283,100 ($1,299,500 in Maui County)"),
]
LINK = {"Physician loan": "/loanoptions#physician-loan", "Conventional": "/loanoptions#conventional-30", "VA": "/loanoptions#va", "Jumbo": "/loanoptions#jumbo"}
cmp_rows = ''.join(
    f'<tr{" class=\"mx-hl\"" if hl else ""}><th scope="row"><a href="{LINK[n]}">{n}</a></th><td>{d}</td><td>{mi}</td><td>{sl}</td><td>{sz}</td></tr>'
    for n, hl, d, mi, sl, sz in CMP)

body = f"""
<style>{EXTRA_CSS.strip()}</style>
<nav class="mx-crumb" aria-label="Breadcrumb"><div class="mx-wrap"><ol><li><a href="/">Home</a></li><li><a href="/loanoptions">Loan options</a></li><li><span aria-current="page">Physician loans in Hawaii</span></li></ol></div></nav>

<section class="mx-hero" aria-labelledby="mxd-h1">
  <div class="mx-wrap">
    <div class="mx-hero-copy">
      <p class="mx-eyebrow mx-rise">Doctor loans · Oahu, Maui, Kauai, Hawaii Island</p>
      <h1 id="mxd-h1" class="mx-h1 mx-rise">Physician home loans in Hawaii</h1>
      <p class="mx-lede mx-rise mx-d2">Buy your island home with as little as 0% down and no PMI, and close on your signed contract before your first day.</p>
      <div class="mx-btns mx-rise mx-d2">{cta('hero', 'Get pre-approved')}{call('hero')}</div>
      <ul class="mx-stats mx-rise mx-d2">
        <li><strong>0%–10%</strong><span>Typical down payment</span></li>
        <li><strong>$0</strong><span>Monthly PMI</span></li>
        <li><strong>150 days</strong><span>Close up to this early</span></li>
      </ul>
      <p class="mx-note">Typical terms across lenders. Yours depend on your credit, loan size and lender.</p>
    </div>
    <div class="mx-hero-media mx-fade">
      <div class="mx-photo">{img}</div>
      <div class="mx-badge"><span class="mx-badge-i">{ICO['phone']}</span><span><strong style="display:block;font-size:16px">Hawaii loan team</strong><a data-call="badge" href="tel:{HI_TEL}" style="font-weight:700">{HI_PHONE}</a></span></div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxd-what">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">The basics</p>
      <h2 id="mxd-what" class="mx-h2">What is a physician loan?</h2>
      <p class="mx-speak">A physician loan, often called a doctor loan, is a mortgage built around how medical careers work: big student loans, a new contract and income that's about to jump. Most are portfolio loans, meaning the lender keeps the loan instead of selling it to Fannie Mae or Freddie Mac, so it can set its own rules.</p>
      <p>That's how these programs can skip mortgage insurance on a low down payment, count your future salary from a signed contract and treat deferred student loans more gently than standard guidelines do.</p>
    </div>
    <div class="mx-box">
      <h3>Who usually qualifies</h3>
      <ul class="mx-dlist">
        <li><span class="mx-ck">{ICON['check']}</span><span>MD and DO physicians</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>DDS and DMD dentists</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>Residents and fellows, with many lenders</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>With some programs: DPM, OD, DVM, PharmD and CRNA</span></li>
      </ul>
      <p class="mx-note">Each lender sets its own list of eligible degrees, so ask us about yours.</p>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxd-feat">
  <div class="mx-wrap">
    <div class="mx-head">
      <div><p class="mx-eyebrow">Typical features</p><h2 id="mxd-feat" class="mx-h2">What physician loans usually offer</h2></div>
      <p class="mx-muted">Ranges come from lenders' published guidelines as of December 2026. Terms change often, so we'll confirm today's options for you.{confirm("current physician loan tiers available through Moxie's wholesale lenders")}</p>
    </div>
    <div class="mx-feat">
      <article class="mx-card"><span class="mx-ico">{ICON['home']}</span><h3>Little or nothing down</h3><p>Many programs finance up to 100% on loans of $1.5M to $2M for credit scores of 680–720 and up, and about 90%–95% on larger loans up to $2M–$2.5M.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICON['shield']}</span><h3>No PMI</h3><p>No private mortgage insurance, even with less than 20% down. A conventional loan with under 20% down adds monthly PMI.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['cap']}</span><h3>Student loans, counted fairly</h3><p>Depending on the lender, loans deferred 12+ months may be left out of your debt-to-income ratio, your documented income-driven payment may be used, or a small share of the balance, such as 0.5%, is counted.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['doc']}</span><h3>Close before you start</h3><p>Qualify with a fully signed employment contract and close before day one: commonly 60–90 days ahead, and up to 150 days with some lenders.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['up']}</span><h3>Bigger loan amounts</h3><p>Loan amounts commonly reach $2M or more, well past Hawaii's 2027 conforming limit of $1,283,100, without the 10%–20% down most jumbo loans ask for.</p></article>
      <article class="mx-card" style="background:var(--navy);border-color:var(--navy);color:#fff"><h3>See what you qualify for</h3><p style="color:#C9D6DF">Send us your contract and we'll show you every physician program that fits, side by side.</p><div class="mx-btns" style="margin-top:auto">{cta('features', 'Get pre-approved')}</div></article>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxd-hi">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Island prices</p>
    <h2 id="mxd-hi" class="mx-h2">Why physician loans matter in Hawaii</h2>
    <p class="mx-lede" style="max-width:720px;margin-bottom:28px !important">Island prices push even well-paid doctors past standard limits fast. Here's what 20% down looks like on a median-priced home.</p>
    <div class="mx-tbl-box" role="region" aria-labelledby="mxd-hi" tabindex="0">
      <table>
        <caption style="position:absolute;left:-9999px">Hawaii median single-family home prices, 20% down payment and 2027 conforming loan limits by county</caption>
        <thead><tr><th scope="col">Island</th><th scope="col">Median single-family price, Oct 2026</th><th scope="col">20% down on the median</th><th scope="col">2027 conforming limit, 1 unit</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="mx-src">Sources: Honolulu Board of REALTORS (Oahu), REALTORS Association of Maui, Title Guaranty (Kauai), Hawaii Information Service (Hawaii Island) and FHFA 2027 conforming loan limits.</p>
    <div class="mx-points">
      <div><h3>Keep your cash</h3><p>On Oahu, 20% down on the median home is $230,000 before closing costs. A physician loan can bring that to between $0 and $115,000, with no PMI.</p></div>
      <div><h3>Go past the conforming limit</h3><p>Fannie Mae and Freddie Mac cap one-unit loans at $1,283,100 in Honolulu, Kauai and Hawaii counties and $1,299,500 in Maui County for 2027. Kauai's October median, $1.3 million, is already above it.</p></div>
      <div><h3>Budget for island costs</h3><p>Condo HOA dues, ground rent on leasehold homes and hurricane or flood insurance all count toward your debt-to-income ratio.</p></div>
    </div>

    <h3 class="mx-h2" style="font-size:clamp(24px,2.6vw,32px);margin-top:64px !important">Buying from the mainland before you move</h3>
    <ol class="mx-steps">
      <li><h3>Get pre-approved on your contract</h3><p>Send your signed employment contract and we'll match you with programs whose start-date window fits your move.</p></li>
      <li><h3>Pick an island and a tenure</h3><p>Decide between fee simple and leasehold, house or condo, before you tour. It changes which loans fit.</p></li>
      <li><h3>Shop with a Hawaii agent</h3><p>Your agent can tour homes for you by video while we keep your approval current as you write offers.</p></li>
      <li><h3>Close before you land</h3><p>We coordinate signing with your Hawaii escrow company, so you may not need to fly in to close.{confirm("remote or mail-away signing with Moxie's Hawaii escrow partners")}</p></li>
    </ol>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxd-cmp">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Compare</p>
    <h2 id="mxd-cmp" class="mx-h2">Physician loan vs. conventional, VA and jumbo</h2>
    <p class="mx-muted" style="margin:10px 0 28px !important;max-width:720px">How the four most common choices for Hawaii doctors stack up for a primary home in 2027.</p>
    <div class="mx-tbl-box" role="region" aria-labelledby="mxd-cmp" tabindex="0">
      <table>
        <caption style="position:absolute;left:-9999px">Physician loan compared with conventional, VA and jumbo loans</caption>
        <thead><tr><th scope="col">Loan</th><th scope="col">Down payment</th><th scope="col">Mortgage insurance</th><th scope="col">Student loans</th><th scope="col">Loan size in Hawaii</th></tr></thead>
        <tbody>{cmp_rows}</tbody>
      </table>
    </div>
    <p class="mx-note">Veteran and physician? Compare both. VA's funding fee is waived if you receive VA disability compensation. <a href="/loanoptions">See all loan options</a>.</p>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxd-lease">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Land tenure</p>
    <h2 id="mxd-lease" class="mx-h2" style="margin-bottom:28px !important">Leasehold vs. fee simple: know before you offer</h2>
    <div class="mx-tenure">
      <article class="mx-card"><span class="mx-tag">Fee simple</span><h3>You own the land and the home</h3><p>No end date and no ground rent. This is how most mainland homes are owned, and every loan type works with it.</p></article>
      <article class="mx-card"><span class="mx-tag">Leasehold</span><h3>You own the home, not the land</h3><p>You lease the land for a set term. Hawaii residential leases often run 40 to 60 years, with rent fixed for the first 20 to 30 before it's renegotiated. Leasehold units often list for less than similar fee simple ones.</p></article>
    </div>
    <div class="mx-callout"><p><strong>Check the years left on the lease.</strong> Fannie Mae requires the lease to run at least five years past the loan's maturity, so a 30-year loan needs 35 or more years remaining. Physician programs set their own rules, and some don't lend on leasehold at all, so send us the listing before you write an offer.</p></div>
  </div>
</section>

<section class="mx-sec mx-dark" aria-labelledby="mxd-story">
  <div class="mx-wrap mx-story">
    <div>
      <p class="mx-eyebrow">Client story</p>
      <h2 id="mxd-story" class="mx-h2">How a Kona physician made Hawaii home</h2>
      <p style="margin-top:18px !important;font-size:18px">After moving to Hawaii, Dr. Leana Danesh, later nominated for Hawaii's Doctor of the Year, was working with a traditional lender that didn't deliver on its promises. Her agent, Patrick, referred her to Moxie.</p>
      <p style="margin-top:14px !important;font-size:18px">We realigned how her debt-to-income ratio was calculated, placed her in a physician loan program and closed on her Kona home at a rate lower than she expected.</p>
      <p style="margin-top:22px !important"><a class="mx-lnk" href="{STORY}">Read Dr. Danesh's story →</a></p>
    </div>
    <figure class="mx-quote">
      <div class="mx-stars" aria-hidden="true">★★★★★</div>
      <blockquote><p>“Roberts team at Moxie Mortgage helped me purchase my first home in Hawaii through a unique physician loan program. They made the process smooth and were in constant communication with me. Extremely professional and reliable.”</p></blockquote>
      <figcaption>Leana Danesh · Google review</figcaption>
    </figure>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxd-why">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Why Moxie</p>
    <h2 id="mxd-why" class="mx-h2" style="margin-bottom:28px !important">Why use a broker for a physician loan</h2>
    <div class="mx-grid">
      <div class="mx-card"><span class="mx-ico">{ICON['grid']}</span><h3>More than one rulebook</h3><p>Physician programs differ on degrees, student loans, start dates and leasehold. As a broker, we compare programs from the wholesale lenders we work with instead of offering one bank's version.{confirm("number of wholesale lenders with physician programs")}</p></div>
      <div class="mx-card"><span class="mx-ico">{ICON['pct']}</span><h3>Wholesale pricing</h3><p>Moxie's rates averaged 0.688% lower than Rocket Mortgage's from April 2024 to November 2026.{DAG}</p><a class="mx-more" href="/rate-study">See the rate study →</a></div>
      <div class="mx-card"><span class="mx-ico">{ICO['phone']}</span><h3>A Hawaii team</h3><p>Talk to our Hawaii loan team at 808.818.5618 or aloha@moxiemortgage.com. Moxie serves 51 states and territories, so we can help with a mainland home too.</p><a class="mx-more" href="mailto:aloha@moxiemortgage.com">Email our Hawaii team →</a></div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxd-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="mxd-faq" class="mx-h2">Physician loan questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call our Hawaii team at <a data-call="faq" href="tel:{HI_TEL}" class="mx-nowrap">{HI_PHONE}</a>.</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxd-cta" style="padding-top:24px">
  <div class="mx-wrap">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="mxd-cta" class="mx-h2" style="color:#fff">Moving to the islands for medicine?</h2>
        <p>Send us your contract and we'll show you every physician program you qualify for, side by side.</p>
        <p class="mx-mainland" data-mx-mainland hidden>On the mainland? Our main line is <a data-call="mainland" href="tel:{PHONE_TEL}" style="color:#7FDCEC;font-weight:700">{PHONE}</a>.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>{DAG} Moxie Mortgage's 30-year fixed rates averaged 0.688% lower than Rocket Mortgage's across 98 weeks from April 2024 to November 2026, comparing the same scenario each week: a $275,000 loan, 740 credit score and 80% loan-to-value. Your rate depends on your credit, loan and market conditions. <a href="/rate-study">See the full rate study</a>.</p>
      <p>Program terms are typical ranges from lenders' published guidelines as of December 2026 and can change. Median prices are for October 2026. This is not a commitment to lend; all loans are subject to credit approval.</p>
      <p>Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.</p>
    </div>
  </div>
</section>
"""

script = f"""
var PAGE = '{PAGE}';
root.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a'); if (!a || !root.contains(a)) return;
  if (a.hasAttribute('data-cta')) MX.track('cta_click', {{ page: PAGE, position: a.getAttribute('data-cta'), cta: a.textContent.trim() }});
  else if (a.hasAttribute('data-call')) MX.track('call_click', {{ page: PAGE, position: a.getAttribute('data-call'), phone: a.getAttribute('href').replace('tel:', '') }});
}});
root.querySelectorAll('.mx-faq details').forEach(function (d) {{
  d.addEventListener('toggle', function () {{ if (d.open) MX.track('faq_open', {{ page: PAGE, question: d.querySelector('h3').textContent }}); }});
}});
// Hawaii line is this page's default; visitors outside Hawaii also see the main line.
var V = MX.visitor();
MX.region(V.qs, V.override, function (hi) {{
  root.querySelectorAll('[data-mx-mainland]').forEach(function (el) {{ el.hidden = !!hi; }});
}});
"""

graph = [ORG] + [
  {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
   "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
   "about": {"@id": SITE + "/#org"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + PATH + "#breadcrumb"},
   "primaryImageOfPage": HCDN + "hawaii-hero-1400.webp", "dateModified": "2026-12-06",
   "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".mx-h1", ".mx-lede", ".mx-speak"]}},
  {"@type": "BreadcrumbList", "@id": SITE + PATH + "#breadcrumb", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Loan options", "item": SITE + "/loanoptions"},
    {"@type": "ListItem", "position": 3, "name": "Physician loans in Hawaii", "item": SITE + PATH}]},
  faq_schema([(q, plain(a)) for q, a in FAQS]),
]

def tie(m):
    inner = m.group(3)
    if '<' in inner or ' ' not in inner.strip(): return m.group(0)
    a, b = inner.rstrip().rsplit(' ', 1)
    if len(a.rsplit(' ', 1)[-1] + b) > 16: return m.group(0)   # a long pair could overflow a phone screen
    return f'<{m.group(1)}{m.group(2)}>{a}&nbsp;{b}</{m.group(1)}>'
body = re.sub(r'<(h1|h2|h3)([^>]*)>(.*?)</\1>', tie, body, flags=re.S)
out = wrap('mx-physician', body, script, jsonld(graph), 'PHYSICIAN LOANS IN HAWAII PAGE (' + PATH + ')')
open('/home/claude/build/out/moxie-physician-hawaii-embed.html', 'w', encoding='utf-8').write(out)
print('physician ok', len(out) // 1024, 'KB | title', len(TITLE), '| desc', len(DESC))
