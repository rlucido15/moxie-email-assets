"""No doc home loans (/no-doc-loans).

Program terms: Moxie's no doc (no income documentation) program, guidelines and matrix dated 10/23/2026, read Dec 9, 2026.
The lender is not named on the page (its matrix is not for consumer distribution).
The calculator picks the visitor's state from the site's location lookup (MX.region), or ?state=XX, and shows the minimum
down payment, loan amount and reserves for the price, credit score and home use they choose.
Phone numbers follow the site rule: 480.660.2518, or 808.818.5618 when the visitor (or the state they pick) is Hawaii.
"""
import json, re, html
from common import *
from phys_shared import ICO, EXTRA_CSS
from ss_style import SS_CSS, SS_JS

PAGE = "no-doc-loans"
PATH = "/" + PAGE
TITLE = "No Doc Loans & Refinance Without Tax Returns | Moxie"
DESC = ("No doc mortgages and refinances with no income verification. Qualify on credit, assets and the home "
        "instead of tax returns, W-2s or pay stubs. Up to $2.5M.")
NOLEND = ["NY", "MA"]                                   # NEXA not licensed yet (as of Nov 2026)
NOPROG = ["DC", "ME", "MD", "NV", "PA", "WA", "WV"]      # program's ineligible states

STATES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut",
  "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
  "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland",
  "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska",
  "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
  "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island",
  "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia",
  "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}

def cta(pos, text, cls='mx-btn mx-btn-p'):
    return f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={PAGE}_{pos}">{text}</a>'
def call(pos, cls='mx-btn mx-btn-o', prefix='Call '):
    return f'<a class="{cls}" data-call="{pos}" data-mx-phone href="tel:{PHONE_TEL}"><span data-mx-num data-pre="{prefix}">{prefix}{PHONE}</span></a>'

FAQS = [
 ("What is a no doc loan?",
  "<p>A no doc loan is a mortgage that doesn't require income documentation. You won't provide tax returns, W-2s, pay stubs or bank statements to prove income, and there's no debt-to-income ratio to meet.</p>"
  "<p>Instead, you qualify on your credit history, the assets you have for the down payment and reserves, and the home itself.</p>"),
 ("Do I need to show any income?",
  "<p>No. Your income isn't stated on the application or calculated. You will document your assets with a recent statement or a secure account connection, and you'll sign the program's standard forms, including IRS Forms 4506-C and 8821.</p>"),
 ("What credit score do I need for a no doc loan?",
  "<p>At least 640. A higher score lowers your down payment: 720 and up qualifies for 20% down on a primary home.</p>"
  "<p>You'll also need two credit accounts open 12 months or more, or one open 24 months or more. First-time buyers can use 12 months of on-time rent payments toward this.</p>"),
 ("How much do I need to put down?",
  "<p>On a primary home, 20% down with a 720 credit score, 25% with 680 to 719, 30% with 660 to 679 and 35% with 640 to 659. Second homes need 30% down with a 660 score, or 35% with 640.</p>"
  "<p>Gifts from immediate family can cover your whole down payment and closing costs, and sellers can credit up to 6%.</p>"),
 ("How much do I need in reserves?",
  "<p>Six to nine months of your full payment, including taxes, insurance and HOA dues. If you own other financed homes, add 1.5% of their mortgage balances.</p>"
  "<p>Retirement and investment accounts count at full value. Gift funds can't be used for reserves.</p>"),
 ("Can I get a no doc refinance?",
  "<p>Yes, on a primary home. Rate-and-term refinances go up to 80% of your home's value and cash-out refinances up to 75%, including paying off debt. You'll need to have owned the home for at least six months to take cash out, and cash-out isn't permitted by law in Texas.</p>"),
 ("Can I get a mortgage without tax returns?",
  "<p>Yes. A no doc loan doesn't use tax returns, W-2s or pay stubs at all. If you'd rather show some income, a <a href=\"/nonqm\">bank statement loan</a> qualifies you on 12 or 24 months of deposits instead of tax returns, and a <a href=\"/dscr\">DSCR loan</a> qualifies a rental on its rent.</p>"),
 ("Is there a mortgage with no income verification?",
  "<p>Yes. With a no doc loan, your income isn't stated on the application or verified, and there's no debt-to-income ratio. The lender verifies your credit, your assets and the home's value instead.</p>"
  "<p>It's a 30-year fixed loan with escrow for taxes and insurance, and no balloon payment or prepayment penalty.</p>"),
 ("What's the difference between a no doc loan and a bank statement loan?",
  "<p>A bank statement loan still verifies your income, using 12 or 24 months of personal or business deposits, and you need to meet a debt-to-income ratio. A no doc loan skips income entirely, so it usually needs a larger down payment.</p>"),
 ("Can I refinance out of a no doc loan later?",
  "<p>Yes. There's no prepayment penalty, so you can refinance whenever you qualify for a lower-cost loan. Many borrowers refinance into a conventional or bank statement loan after six on-time payments, once their tax returns or bank statements show their income.</p>"),
 ("Can I use a no doc loan for an investment property?",
  "<p>No. No doc loans are for primary homes and second homes. For a rental, see our <a href=\"/dscr\">DSCR loans</a>, which qualify you on the property's rent.</p>"),
 ("What kinds of homes qualify?",
  "<p>Single-family homes, townhomes, PUDs, 2–4 unit homes, modular and rural homes, and condos. Warrantable condos go up to 70% of the value, detached condos up to 75% and non-warrantable condos up to 50%.</p>"
  "<p>Manufactured and log homes, condotels, co-ops, properties over 20 acres and working farms aren't eligible, and neither are Florida condos in projects 20 or more years old.</p>"),
 ("Who is eligible for a no doc loan?",
  "<p>U.S. citizens, permanent residents and non-permanent residents with a Social Security number and an eligible visa with at least one year remaining. Every borrower must live in the home, and you can hold title in your own name or a revocable trust, but not an LLC.</p>"),
 ("Where are no doc loans available?",
  "<p>In most states. Our no doc program isn't permitted by law in Washington, DC, Maine, Maryland, Nevada, Pennsylvania, Washington or West Virginia, and Moxie can't lend in New York or Massachusetts yet. In Connecticut, loans start at $417,000.</p>"),
 ("Are rates higher on no doc loans?",
  "<p>Generally, yes. No doc loans cost a little more than conventional loans because they skip income verification. They come with a 30-year fixed rate, no prepayment penalty and no balloon payment, and taxes and insurance are paid through an escrow account.</p>"),
]
def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s.replace('</p><p>', ' ')))).strip().replace(' .', '.').replace(' ,', ',')

REQ = [
 ("Credit score", "640 minimum"),
 ("Down payment", "20%–35% on a primary home and 30%–35% on a second home, depending on your credit score"),
 ("Reserves", "6–9 months of payments, plus 1.5% of the balances on any other financed homes"),
 ("Mortgage history", "No 30-day late payments in the past 12 months"),
 ("Bankruptcy, foreclosure or short sale", "At least 2 years ago"),
]
req_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in REQ)
LTV = [("720 or higher", "80%", "75%", "70%"), ("700 to 719", "75%", "75%", "70%"), ("680 to 699", "75%", "70%", "70%"),
       ("660 to 679", "70%", "65%", "70%"), ("640 to 659", "65%", "60%", "65%")]
ltv_rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in LTV)

def tip(ic, h, p):
    return f'<li><span class="ss-tip-ic">{ic}</span><div><h3>{h}</h3><p>{p}</p></div></li>'
state_opts = '<option value="">Choose your state</option>' + ''.join(
    f'<option value="{k}">{v}</option>' for k, v in sorted(STATES.items(), key=lambda kv: kv[1]))
DOCS = ["Tax returns", "W-2s", "Pay stubs", "Bank statements"]
doc_items = ''.join(f'<li><span class="nd-ic">{ICO["doc"]}</span><span class="nd-t">{d}</span><span class="nd-no">Not needed</span></li>' for d in DOCS)
WHO = ["Self-employed borrowers whose tax returns show big write-offs", "W-2 employees with insufficient work or income history",
       "Business owners with income that's hard to document", "Commission, gig and 1099 earners",
       "Borrowers with a short work history in the U.S.", "Anyone who'd rather not share income documents"]
who_items = ''.join(f"\n        <li><span class=\"mx-ck\">{ICON['check']}</span><span>{t}</span></li>" for t in WHO)

HERO_CSS = """
html:lang(es) .mxp .nd-h1{display:flex;flex-wrap:wrap;column-gap:.26em}html:lang(es) .mxp .nd-h1 .nd-b{order:-1}
.mxp .nd-card{left:50%;top:50%;width:min(400px,92%);transform:translate(-50%,-50%);padding:24px 26px !important}
.mxp .nd-list{list-style:none !important;margin:12px 0 0 !important;padding:0 !important}
.mxp.mxp .nd-list li{list-style:none !important;margin:0 !important;padding:10px 0 !important;display:flex;align-items:center;gap:12px;border-top:1px solid rgba(255,255,255,.12);font-size:16px;font-weight:600;color:#E6EEF3}
.mxp.mxp .nd-list li:first-child{border-top:0}.mxp .nd-list li::before{content:none !important;display:none !important}
.mxp .nd-ic{width:32px;height:32px;border-radius:9px;background:rgba(127,220,236,.14);color:#7FDCEC;display:grid;place-items:center;flex:none;transition:background .3s,color .3s}
.mxp .nd-ic svg{width:17px;height:17px}
.mxp .nd-t{position:relative;transition:color .3s}
.mxp .nd-t::after{content:"";position:absolute;left:-2px;right:-2px;top:52%;height:2px;border-radius:2px;background:#F7A48E;transform:scaleX(0);transform-origin:left;transition:transform .45s ease}
.mxp .nd-x .nd-t{color:rgba(230,238,243,.55)}.mxp .nd-x .nd-t::after{transform:scaleX(1)}
.mxp .nd-x .nd-ic{background:rgba(244,103,68,.18);color:#F7A48E}
.mxp .nd-no{margin-left:auto;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#F7A48E;opacity:0;transition:opacity .3s}
.mxp .nd-x .nd-no{opacity:1}
.mxp .nd-stamp{display:inline-block;margin-top:16px;border:2px solid #2FBF71;color:#7FE3B5;font-weight:800;font-size:14px;padding:4px 12px;border-radius:8px;transform:rotate(-6deg) scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.mxp .nd-stamp.ss-on{transform:rotate(-6deg) scale(1)}
.mxp .nd-chip{position:absolute;top:-22px;right:-18px;display:flex;align-items:center;gap:9px;padding:9px 14px 9px 9px;border-radius:14px;background:rgba(14,42,71,.86);border:1px solid rgba(127,220,236,.45);box-shadow:0 10px 24px rgba(0,0,0,.3);backdrop-filter:blur(8px);animation:ssF2 5s ease-in-out infinite;color:#fff;font-weight:800;font-size:14px}
.mxp .nd-chip i{width:32px;height:32px;border-radius:10px;background:#1C97AE;display:grid;place-items:center;font-style:normal}
.mxp .nd-chip i svg{width:18px;height:18px}
@media (max-width:980px){.mxp .nd-card{grid-column:1/-1;transform:none !important;left:auto;top:auto}.mxp .nd-chip{right:14px;top:-20px}}
@media (prefers-reduced-motion:reduce){.mxp .nd-t::after,.mxp .nd-stamp,.mxp .nd-ic,.mxp .nd-no{transition:none !important}.mxp .nd-chip{animation:none !important}}
.mxp .ss-inel #nd-dp{color:#D9502F !important}
.mxp .ss-tips li{background:#fff !important;-webkit-backdrop-filter:none;backdrop-filter:none;border:1px solid #E1EAF0 !important;box-shadow:0 8px 24px rgba(14,42,71,.06)}
.mxp .nd-tables{display:grid;grid-template-columns:minmax(0,1fr);gap:36px;align-items:start;margin-top:28px}
.mxp .nd-tables h3{font-size:20px;font-weight:800;margin:0 0 12px !important}
.mxp .nd-tables th[scope=row]{white-space:normal}
@media (min-width:981px){.mxp .nd-tables table{min-width:0 !important;width:100%}.mxp .nd-tables thead th{white-space:nowrap;letter-spacing:.05em !important;padding-left:12px !important;padding-right:12px !important}.mxp .nd-tables tbody th,.mxp .nd-tables td{padding-left:12px !important;padding-right:12px !important}}
@media (max-width:980px){.mxp .nd-tables{grid-template-columns:1fr}}
.mxp .nd-pathgrid{display:grid !important;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);grid-template-areas:"copy path" "plan path";gap:28px 64px;align-items:start}
.mxp .nd-pathcopy{grid-area:copy}.mxp .nd-pathcopy .mx-muted{margin-top:12px !important}
.mxp .nd-path{grid-area:path;align-self:center;position:relative;list-style:none !important;margin:0 !important;padding:30px 30px 30px 28px !important;background:#fff;border:1px solid #E1EAF0;border-radius:24px;box-shadow:0 18px 44px rgba(14,42,71,.1)}
.mxp .nd-path::before,.mxp .nd-path::after{content:"";position:absolute;left:55px;top:62px;bottom:62px;width:4px;border-radius:2px;background:#E3ECF1}
.mxp .nd-path::after{background:linear-gradient(180deg,#1C97AE,#2FBF71);transform:scaleY(0);transform-origin:top;transition:transform 1.6s ease .3s}
.mxp .nd-path.ss-in::after{transform:scaleY(1)}
.mxp.mxp .nd-step{list-style:none !important;margin:0 !important;padding:14px 0 !important;position:relative;z-index:1;display:grid;grid-template-columns:58px 1fr;gap:18px;align-items:center}
.mxp .nd-step::before{content:none !important;display:none !important}
.mxp .nd-step+.nd-step{border-top:1px dashed #E1EAF0}
.mxp .nd-dot{width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:#fff;border:3px solid #1C97AE;color:#1C97AE;box-shadow:0 8px 18px rgba(14,42,71,.1)}
.mxp .nd-dot svg{width:24px;height:24px}
.mxp .nd-end .nd-dot{border-color:#2FBF71;color:#1E9E5A;background:#ECFAF2}
.mxp .nd-step small{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#127C8F;margin-bottom:4px}
.mxp .nd-end small{color:#1E9E5A}
.mxp .nd-step h3{font-size:20px;font-weight:800;margin:0 !important;line-height:1.25}
.mxp .nd-plan{grid-area:plan;background:linear-gradient(150deg,#0E2A47 0%,#0B3A57 60%,#127C8F 130%);color:#fff;border-radius:22px;padding:26px 28px !important;box-shadow:0 18px 40px rgba(14,42,71,.2)}
.mxp .nd-plan h3{color:#fff !important;font-size:22px;font-weight:800;margin:0 0 6px !important}
.mxp .nd-plan p{color:#D3E3EC !important;margin:0 0 18px !important}
.mxp .nd-plan .mx-btns{margin:0 !important}
@media (max-width:900px){
 .mxp .nd-pathgrid{grid-template-columns:1fr;grid-template-areas:"copy" "path" "plan";gap:24px}
 .mxp .nd-path{padding:22px 20px !important}.mxp .nd-path::before,.mxp .nd-path::after{left:47px}
 .mxp .nd-plan .mx-btns .mx-btn{width:100%}}
@media (prefers-reduced-motion:reduce){.mxp .nd-path::after{transition:none !important}}
"""
CHECK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'

body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{HERO_CSS.strip()}</style>
<section class="ss-hero" aria-labelledby="mxn-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow"><a href="/loanoptions" style="color:inherit">Loan options</a> · Non-QM</p>
      <h1 id="mxn-h1" class="ss-h1 nd-h1"><span class="ss-grad nd-a">No doc</span> <span class="nd-b">home&nbsp;loans</span></h1>
      <p class="ss-lede">Buy or refinance without tax returns, W-2s or pay stubs. We qualify you on your credit, your assets and the home, with a 30-year fixed rate and no prepayment penalty.</p>
      <div class="mx-btns">{cta('hero', 'Get pre-approved')}{call('hero', 'mx-btn mx-btn-w')}</div>
      <p class="ss-trust"><span>No income docs</span><span>Up to $2.5 million</span><span>30-year fixed</span></p>
    </div>
    <div class="ss-stage" aria-hidden="true">
      <div class="ss-card nd-card"><div class="nd-chip"><i>{CHECK_SVG}</i><span>No DTI required</span></div>
        <small>Documents you won't need</small>
        <ul class="nd-list" id="nd-list">{doc_items}</ul>
        <span class="nd-stamp" id="nd-stamp"><span aria-hidden="true">&#10003; </span><span>No income docs</span></span>
      </div>
    </div>
  </div>
</section>

<section class="ss-band ss-band-soft" aria-label="No doc loan highlights">
  <div class="mx-wrap" style="flex-direction:column;align-items:stretch">
    <ul class="ss-stats ss-rv">
      <li><b>0</b><span>income documents needed</span></li>
      <li><b>$2.5M</b><span>maximum loan amount</span></li>
      <li><b data-ss-count="30">30</b><span>year fixed rate, with no prepayment penalty</span></li>
    </ul>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-calc">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Down payment</p>
    <h2 id="mxn-calc" class="mx-h2">See what you'd need</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:720px">Your down payment and reserves depend on your credit score and how you'll use the home.</p>
    <div class="ss-calc ss-rv" id="nd-calc">
      <div class="ss-panel">
        <div class="ss-f"><label for="nd-state">Where you're buying</label><select id="nd-state">{state_opts}</select></div>
        <div class="ss-f"><label for="nd-price">Home price</label><input id="nd-price" type="text" inputmode="numeric" autocomplete="off" value="$600,000"></div>
        <div class="ss-f"><span class="ss-lab" id="nd-use-l">Home use</span><div class="ss-tog" role="group" aria-labelledby="nd-use-l"><button type="button" data-use="primary" aria-pressed="true">Primary home</button><button type="button" data-use="second" aria-pressed="false">Second home</button></div></div>
        <div class="ss-f"><label for="nd-cr">Credit score</label><select id="nd-cr"><option value="720">720 or higher</option><option value="700">700 to 719</option><option value="680">680 to 699</option><option value="660">660 to 679</option><option value="640">640 to 659</option></select></div>
        <p class="ss-hint">No doc loans go from $100,000 to $2.5 million, or $2 million on a second home.</p>
        <p class="ss-note" data-when="cap" hidden>Above the loan limit, the difference is added to your down payment.</p>
        <p class="ss-note" data-when="min" hidden>No doc loans start at $100,000.</p>
        <p class="ss-note ss-warn" data-when="noprog" hidden>Our no doc program isn't permitted by law in this state. Call us about other options.</p>
        <p class="ss-note ss-warn" data-when="nolend" hidden>Moxie can't lend in New York or Massachusetts yet.</p>
      </div>
      <div class="ss-out" aria-live="polite"><span id="nd-na" hidden>Not available</span>
        <div><small>Your down payment</small><div class="ss-q" id="nd-dp">$120,000</div></div>
        <div class="ss-row"><span>Down payment percentage</span><b id="nd-pct">20%</b></div>
        <div class="ss-row"><span>Loan amount</span><b id="nd-loan">$480,000</b></div>
        <div class="ss-row"><span>Reserves to have on hand</span><b id="nd-res">9 months of payments</b></div>
        <p>Estimates use our no doc program's maximum loan-to-value for your credit score. Reserves are months of your full payment, including taxes, insurance and HOA dues. Not a loan offer.</p>
        <div class="mx-btns" style="margin:0">{cta('calc', 'Get pre-approved')}</div>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-what">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">The basics</p>
      <h2 id="mxn-what" class="mx-h2">What is a no doc loan?</h2>
      <p class="mx-speak">A no doc loan is a mortgage that skips income documentation. You won't provide tax returns, W-2s, pay stubs or bank statements to prove income, and there's no debt-to-income ratio to meet. Instead, you qualify on your credit history, the assets you have for the down payment and reserves, and the home itself.</p>
    </div>
    <div class="mx-box">
      <h3>Who it's for</h3>
      <ul class="mx-dlist">{who_items}
      </ul>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-feat">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Program features</p>
    <h2 id="mxn-feat" class="mx-h2">What our no doc loans offer</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">Terms of the no doc program available through Moxie as of December 2026. Programs change, so we'll confirm the latest when you apply.</p>
    <ul class="ss-tips ss-rv">
      {tip(ICO['doc'], 'No income paperwork', "Skip tax returns, W-2s, pay stubs and bank statement income analysis. There's no debt-to-income ratio to meet.")}
      {tip(ICON['pct'], '30-year fixed rate', 'Your rate and principal and interest payment never change. No adjustable rates, balloon payments or prepayment penalties.')}
      {tip(ICO['up'], 'Up to $2.5 million', 'Borrow from $100,000 to $2.5 million on a primary home, or up to $2 million on a second home.')}
      {tip(ICON['home'], 'Buy or refinance', "Purchase, refinance to a new rate and term, or take cash out up to 75% of your home's value, including to pay off debt.")}
      {tip(ICON['shield'], 'Gifts welcome', 'Family gifts can cover your whole down payment and closing costs, and sellers can credit up to 6%.')}
      {tip(ICON['grid'], 'Second homes too', 'Buy a vacation home with 30% down and a 660 credit score, or 35% down at 640.')}
    </ul>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-path">
  <div class="mx-wrap nd-pathgrid">
    <div class="nd-pathcopy">
      <p class="mx-eyebrow">Your path forward</p>
      <h2 id="mxn-path" class="mx-h2">Buy now, refinance later</h2>
      <p class="mx-muted">Can't qualify for a conventional loan yet? A no doc loan can get you into the home now. We'll also map out the next 8 to 12 months with you, so you can refinance into a lower-cost conventional or Non-QM loan after six on-time payments.</p>
    </div>
    <ol class="nd-path ss-rv" aria-label="Buy now, refinance later timeline">
      <li class="nd-step"><span class="nd-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg></span><div><small>Today</small><h3>Buy with a no doc loan</h3></div></li>
      <li class="nd-step"><span class="nd-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="m9 15 2 2 4-4"/></svg></span><div><small>Months 1–6</small><h3>Make six on-time payments</h3></div></li>
      <li class="nd-step nd-end"><span class="nd-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7h6l4 4 4-4h4"/><path d="M17 7v10"/><path d="m13 13 4 4 4-4"/></svg></span><div><small>Months 6–12</small><h3>Refinance to lower your payment</h3></div></li>
    </ol>
    <div class="nd-plan">
      <h3>Get your 8–⁠12 month plan</h3>
      <p>Schedule a free consultation, and your loan officer will build a plan around your goals.</p>
      <div class="mx-btns">{call('plan', 'mx-btn mx-btn-p')}</div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-how">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="mxn-how" class="mx-h2">From application to closing</h2>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><span class="ss-num">01</span><h3>Share your credit and assets</h3><p>No tax returns or pay stubs. We review your credit, where your down payment is coming from and what you'll have left in reserves.</p></article>
      <article class="mx-card"><span class="ss-num">02</span><h3>Get the home appraised</h3><p>A full appraisal plus a desk review confirms the value. Loans over $2 million get a second appraisal.</p></article>
      <article class="mx-card"><span class="ss-num">03</span><h3>Take a short course and close</h3><p>Every borrower completes a $75 online homebuyer course, then you close on a 30-year fixed rate.</p></article>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-req">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Requirements</p>
    <h2 id="mxn-req" class="mx-h2">What you'll need to qualify</h2>
    <div class="nd-tables">
      <div>
        <h3>Requirements</h3>
        <div class="mx-tbl-box" role="region" aria-label="No doc loan requirements" tabindex="0">
          <table><caption style="position:absolute;left:-9999px">No doc loan requirements</caption>
            <thead><tr><th scope="col">Requirement</th><th scope="col">What you'll need</th></tr></thead>
            <tbody>{req_rows}</tbody></table>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-refi">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">Refinance</p>
      <h2 id="mxn-refi" class="mx-h2">No doc refinance</h2>
      <p class="mx-speak">Refinance your primary home without tax returns, W-2s or pay stubs. Lower your rate, change your term or take cash out, including to pay off higher-interest debt. You'll qualify on your credit, your equity and your reserves, just like a no doc purchase.</p>
      <div class="mx-btns">{{CTA_REFI}}</div>
    </div>
    <div class="mx-box">
      <h3>Refinance terms</h3>
      <ul class="mx-dlist">{{REFI_ITEMS}}
      </ul>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-tax">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">No tax returns</p>
      <h2 id="mxn-tax" class="mx-h2">Get a mortgage without tax returns</h2>
      <p class="mx-speak">Write-offs can make your tax returns show far less income than you really earn. A no doc loan doesn't use tax returns at all, so your deductions can't hold you back. If you'd rather qualify on some income, we have other options that skip tax returns too.</p>
    </div>
    <div class="mx-box">
      <h3>Loans that skip tax returns</h3>
      <ul class="mx-dlist">{{TAX_ITEMS}}
      </ul>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-noinc">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">No income verification</p>
    <h2 id="mxn-noinc" class="mx-h2">A mortgage with no income verification</h2>
    <p class="mx-muted mx-speak" style="margin-top:10px !important;max-width:760px">Your income isn't stated on the application or verified, and there's no debt-to-income ratio to meet. Instead, the lender verifies three things you can show.</p>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><h3>Your credit</h3><p>A 640 score or higher, with no mortgage late payments in the past 12 months.</p></article>
      <article class="mx-card"><h3>Your assets</h3><p>Money for the down payment, closing costs and 6–9 months of reserves, from a recent statement or a secure account connection.</p></article>
      <article class="mx-card"><h3>The home</h3><p>A full appraisal plus a desk review confirms its value.</p></article>
    </div>
    <p class="mx-note">Today's no income verification loans aren't the stated-income loans of the 2000s: they're 30-year fixed with escrow for taxes and insurance, and no balloon payment or prepayment penalty.</p>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-fit">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Compare</p>
    <h2 id="mxn-fit" class="mx-h2">Other loans to consider</h2>
    <div class="ss-ways ss-rv">
      <div class="mx-card"><h3>Self-employed loans</h3><p>Qualify on your business or personal bank deposits instead of tax returns.</p><a class="mx-more" href="/nonqm">See self-employed loans →</a></div>
      <div class="mx-card"><h3>DSCR loans</h3><p>Buying a rental? Qualify on the property's rent instead of your income.</p><a class="mx-more" href="/dscr">See DSCR loans →</a></div>
      <div class="mx-card"><h3>Conventional loans</h3><p>If your tax returns show enough income, a conventional loan usually has a lower rate and as little as 3% down.</p><a class="mx-more" href="/loanoptions">See all loan options →</a></div>
    </div>
    <p class="mx-note">Buying a condo in a project that doesn't meet Fannie Mae's rules? See our <a href="/nonwarrantable">non-warrantable condo loans</a>.</p>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxn-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="mxn-faq" class="mx-h2">No doc loan questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxn-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="mxn-cta" class="mx-h2" style="color:#fff">Skip the income paperwork</h2>
        <p>Tell us about your credit and assets, and we'll show you what you qualify for.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>Program terms reflect the no doc program available through Moxie as of December 2026 and can change. No doc loans are for primary residences and second homes, where permitted by law. A homebuyer education course is required. A future refinance depends on qualifying at that time, including your credit, income and the home's value, and on rates then; a lower payment isn't guaranteed. This is not a commitment to lend; all loans are subject to credit approval.</p>
      <p>Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.</p>
    </div>
  </div>
</section>
"""

REFI = ["Primary homes only", "Rate-and-term refinance up to 80% of your home's value", "Cash-out refinance up to 75%, including debt payoff",
        "Own the home at least six months to take cash out", "Cash-out isn't permitted by law in Texas", "30-year fixed, with no prepayment penalty"]
TAX = [("No doc loan", "no income documents at all", None), ("Bank statement loan", "12 or 24 months of deposits", "/nonqm"),
       ("1099 loan", "your 1099s instead of tax returns", "/nonqm"), ("DSCR loan", "a rental's rent, for investment properties", "/dscr")]
li = lambda t: f"\n        <li><span class=\"mx-ck\">{ICON['check']}</span><span>{t}</span></li>"
body = (body.replace('{REFI_ITEMS}', ''.join(li(t) for t in REFI))
            .replace('{TAX_ITEMS}', ''.join(li(f'<a href="{u}">{a}</a>: {b}' if u else f'<b>{a}</b>: {b}') for a, b, u in TAX))
            .replace('{CTA_REFI}', cta('refi', 'Start my refinance') + call('refi', 'mx-btn mx-btn-o')))

def tie(m):
    inner = m.group(3)
    if '<' in inner or ' ' not in inner.strip(): return m.group(0)
    a, b = inner.rstrip().rsplit(' ', 1)
    if len(a.rsplit(' ', 1)[-1] + b) > 16: return m.group(0)
    return f'<{m.group(1)}{m.group(2)}>{a}&nbsp;{b}</{m.group(1)}>'
body = re.sub(r'<(h1|h2|h3)([^>]*)>(.*?)</\1>', tie, body, flags=re.S)

NAME2ABBR = {v.lower(): k for k, v in STATES.items()}
script = f"""
root.classList.add('ss-js');
var PAGE = '{PAGE}', ST = {json.dumps(sorted(STATES))}, NOLEND = {json.dumps(NOLEND)}, NOPROG = {json.dumps(NOPROG)}, N2A = {json.dumps(NAME2ABBR, separators=(',', ':'))};
var $ = function (id) {{ return root.querySelector('#' + id); }};
var st = $('nd-state'), pr = $('nd-price'), crs = $('nd-cr'), use = 'primary';
var LTV = {{ primary: {{ 720: .8, 700: .75, 680: .75, 660: .7, 640: .65 }}, second: {{ 720: .7, 700: .7, 680: .7, 660: .7, 640: .65 }} }};
var CAP = {{ primary: 2500000, second: 2000000 }};
var money = function (n) {{ return '$' + Math.round(n).toLocaleString('en-US'); }};
var num = function () {{ var v = parseInt((pr.value || '').replace(/[^0-9]/g, ''), 10); return isNaN(v) ? 0 : v; }};
function show(when, on) {{ root.querySelectorAll('[data-when="' + when + '"]').forEach(function (el) {{ el.hidden = !on; }}); }}
function phones(hi) {{
  root.querySelectorAll('[data-mx-phone]').forEach(function (a) {{
    a.href = 'tel:' + (hi ? '{HI_TEL}' : '{PHONE_TEL}');
    var n = a.querySelector('[data-mx-num]'); if (n) n.textContent = (n.getAttribute('data-pre') || '') + (hi ? '{HI_PHONE}' : '{PHONE}');
  }});
}}
// no doc program: max LTV by credit score and home use; $100k minimum, $2.5M / $2M maximum loan
function calc() {{
  var s = st.value, p = num(), l = LTV[use][crs.value] || .65;
  var loan = Math.min(p * l, CAP[use]), dp = Math.max(0, p - loan), na = NOPROG.indexOf(s) > -1 || NOLEND.indexOf(s) > -1;
  var res = (use === 'primary' && p && loan / p > .75) ? 9 : 6;
  $('nd-calc').classList.toggle('ss-inel', na);
  if (na) {{
    $('nd-dp').textContent = ($('nd-na') || {{}}).textContent || 'Not available';
    $('nd-pct').textContent = $('nd-loan').textContent = $('nd-res').textContent = '—';
  }} else {{
    $('nd-dp').textContent = money(dp);
    $('nd-pct').textContent = (p ? Math.round(dp / p * 100) : 0) + '%';
    $('nd-loan').textContent = money(loan);
    $('nd-res').textContent = res + ' months of payments';
  }}
  show('cap', !na && p * l > CAP[use]); show('min', !na && p > 0 && loan < 100000);
  show('noprog', NOPROG.indexOf(s) > -1); show('nolend', NOLEND.indexOf(s) > -1);
  phones(s === 'HI');
}}
function pick(s, how) {{
  if (ST.indexOf(s) < 0) return; st.value = s; calc();
  MX.store.sset('mx_nd_state', s);
  if (how) MX.track('nodoc_state', {{ page: PAGE, state: s, how: how }});
}}
st.addEventListener('change', function () {{ if (st.value) pick(st.value, 'select'); else calc(); }});
crs.addEventListener('change', calc);
root.querySelectorAll('[data-use]').forEach(function (b) {{
  b.addEventListener('click', function () {{
    use = b.getAttribute('data-use');
    root.querySelectorAll('[data-use]').forEach(function (x) {{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
    calc();
  }});
}});
pr.addEventListener('input', calc);
pr.addEventListener('blur', function () {{ var p = num(); if (p) pr.value = money(p); calc(); MX.track('nodoc_calc', {{ page: PAGE, price: p, credit: crs.value, use: use }}); }});
root.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a'); if (!a || !root.contains(a)) return;
  if (a.hasAttribute('data-cta')) MX.track('cta_click', {{ page: PAGE, position: a.getAttribute('data-cta'), cta: a.textContent.trim(), state: st.value }});
  else if (a.hasAttribute('data-call')) MX.track('call_click', {{ page: PAGE, position: a.getAttribute('data-call'), phone: a.getAttribute('href').replace('tel:', '') }});
}});
root.querySelectorAll('.mx-faq details').forEach(function (d) {{
  d.addEventListener('toggle', function () {{ if (d.open) MX.track('faq_open', {{ page: PAGE, question: d.querySelector('h3').textContent }}); }});
}});
// starting state: ?state=XX, then this visit's earlier choice, then the visitor's location (US only)
var V = MX.visitor(), q = (V.qs.get('state') || '').toUpperCase(), saved = MX.store.sget('mx_nd_state');
calc();
if (ST.indexOf(q) > -1) pick(q, 'url');
else if (saved && ST.indexOf(saved) > -1) pick(saved);
else MX.region(V.qs, V.override, function (hi) {{
  if (st.value) return;
  if (hi) return pick('HI', 'geo');
  var r = (MX.store.sget('mx_region') || '').toLowerCase();
  if (N2A[r]) pick(N2A[r], 'geo');
}});

// hero: the income documents get crossed off one by one, then the stamp lands
(function () {{
  var items = root.querySelectorAll('#nd-list li'), stamp = root.querySelector('#nd-stamp');
  if (!items.length) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{ items.forEach(function (li) {{ li.classList.add('nd-x'); }}); stamp.classList.add('ss-on'); return; }}
  function run() {{
    items.forEach(function (li) {{ li.classList.remove('nd-x'); }}); stamp.classList.remove('ss-on');
    items.forEach(function (li, i) {{ setTimeout(function () {{ li.classList.add('nd-x'); }}, 700 + i * 650); }});
    setTimeout(function () {{ stamp.classList.add('ss-on'); }}, 700 + items.length * 650 + 150);
  }}
  run(); setInterval(function () {{ if (!document.hidden) run(); }}, 7000);
}})();
{SS_JS.strip()}
"""

graph = [ORG] + [
  {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
   "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
   "about": {"@id": SITE + "/#org"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + PATH + "#breadcrumb"}, "dateModified": "2026-12-14",
   "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".mx-speak"]}},
  {"@type": "BreadcrumbList", "@id": SITE + PATH + "#breadcrumb", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Loan options", "item": SITE + "/loanoptions"},
    {"@type": "ListItem", "position": 3, "name": "No doc loans", "item": SITE + PATH}]},
  faq_schema([(q, plain(a)) for q, a in FAQS]),
]

out = wrap('mx-nodoc', body, script, jsonld(graph), 'NO DOC LOANS PAGE (' + PATH + ')')
out = out.replace('<div class="mxp" id="mx-nodoc">', '<div class="mxp ss-js" id="mx-nodoc">', 1)
open('/home/claude/build/out/moxie-no-doc-loans-embed.html', 'w', encoding='utf-8').write(out)
print('nodoc ok', len(out) // 1024, 'KB | title', len(TITLE), '| desc', len(DESC))
