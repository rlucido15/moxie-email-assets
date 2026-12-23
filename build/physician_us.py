"""Doctor home loans, national (/physician-loans).

The content everyone (and Google) sees is national. One part adapts to the visitor: the "Check your area" card picks the
visitor's state from the site's location lookup (MX.region / geojs, same as the Hawaii hero), or ?state=XX, and shows that
county's 2027 conforming limit and the down payment on a doctor loan vs. a conventional loan at the price they enter.
Phone numbers follow the site rule: 480.660.2518, or 808.818.5618 when the visitor (or the state they pick) is Hawaii.

Program terms: Moxie's two doctor loan programs (guides dated 07.22.2026 and 08.10.2026), read Dec 7, 2026.
County limits: FHFA 2027 list, from the "Database: Conforming Loan Limits By County" sheet (tab 2027) -> cll2027.json.
"""
import json, re, html
from common import *
from phys_shared import ICO, EXTRA_CSS
from ss_style import SS_CSS, SS_JS

PAGE = "doctor-loans"
PATH = "/" + PAGE
TITLE = "Doctor Loans: 0–5% Down, No PMI | Moxie Mortgage"
DESC = ("Doctor loans, also called physician loans, with as little as 0% down, no PMI, up to $2 million and closing on your "
        "signed contract before you start work.")
STORY = "/blog/nominated-for-hawaii-s-doctor-of-the-year-we-helped-her-make-hawaii-home"
NOLEND = ["NY", "MA"]   # NEXA not licensed yet (as of Nov 2026)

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
 ("What is a doctor loan?",
  "<p>A doctor loan, also called a physician loan, is a mortgage for physicians, dentists and other medical professionals. It lets you buy a primary home with as little as 0% down and no PMI, borrow up to $2 million, and qualify on a signed contract before you start work.</p>"),
 ("Who qualifies for a doctor loan?",
  "<p>Our doctor loan programs accept MD and DO physicians, DDS and DMD dentists, pharmacists (PharmD), podiatrists (DPM), veterinarians (DVM), nurse anesthetists (CRNA) and nurse practitioners, plus residents, fellows and interns with one of those degrees. One program also accepts optometrists (OD) and physician assistants (PA). Chiropractors aren't eligible.</p>"
  "<p>The home has to be a one-unit primary residence, and you'll need a credit score of at least 680.</p>"),
 ("Can residents and fellows get a doctor loan?",
  "<p>Yes. Residents, fellows and interns with an eligible degree can qualify on their current salary or on a signed contract for their next position. A housing allowance paid to you in cash can count as income.</p>"
  "<p>Residents and fellows can also leave deferred student loans out of their debt-to-income ratio.</p>"),
 ("How much do I need to put down?",
  "<p>As little as 0%. You can finance 100% up to $1.5 million with a 680 credit score, or up to $2 million with 720 or higher, and 95% up to $2 million. Gifts from family can cover the full down payment and closing costs.</p>"
  "<p>Depending on your loan size, you may need a few months of payments in reserve.</p>"),
 ("Do doctor loans have PMI?",
  "<p>No. Our doctor loans don't require mortgage insurance, even with 0% down. That's the biggest difference from a low down payment conventional loan.</p>"),
 ("How are my student loans counted?",
  "<p>If you're a resident or fellow qualifying on your training income, deferred loans, loans in forbearance and $0 income-driven payments can be excluded from qualification.</p>"
  "<p>Otherwise, we use the payment on your credit report or your documented income-driven repayment amount. A deferred loan with no payment counts at 1% of the balance or a fully amortizing payment.</p>"),
 ("Can I close before I start my new job?",
  "<p>Yes. With a fully signed employment contract or offer letter, your start date can be up to 150 days after closing, or 60 days if you're a 1099 contractor. You'll need reserves to cover each month's payment between closing and your start date.</p>"
  "<p>Conventional loans also accept an offer letter, but your start date has to fall within 90 days after closing.</p>"),
 ("Is a doctor loan better than a conventional or VA loan?",
  "<p>Not always. With 20% down, a conventional loan may price better. Veterans with full entitlement can buy with 0% down and no VA loan limit.</p>"
  "<p>A doctor loan tends to win when you want to keep your cash, skip PMI, or need a loan above your county's conforming limit. We'll price your options side by side.</p>"),
 ("What kinds of homes can I buy with a doctor loan?",
  "<p>One-unit primary residences: single-family homes, townhomes, PUDs and Fannie Mae warrantable condos. One program also accepts co-ops. Second homes, investment properties, 2–4 unit homes, condotels and non-warrantable condos aren't eligible.</p>"
  "<p>One program can finance leasehold when the lease runs at least five years past the end of the loan, so send us the listing before you write an offer.</p>"
  "<p>Buying a rental or a non-warrantable condo instead? See our <a href=\"/dscr\">DSCR loans</a> and <a href=\"/nonwarrantable\">non-warrantable condo loans</a>.</p>"),
 ("Where can I get a doctor loan with Moxie?",
  "<p>In the 50 states and Washington, DC, except New York and Massachusetts. In New York, Moxie offers business-purpose loans only for now, and we can't lend in Massachusetts yet. Doctor loans aren't available for homes in U.S. territories.</p>"
  "<p>Buying in Hawaii? See our <a href=\"/doctor-loans-hawaii\">Hawaii doctor loan guide</a> for island prices, leasehold and lava zones.</p>"),
]
def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s.replace('</p><p>', ' ')))).strip().replace(' .', '.').replace(' ,', ',')

CMP = [
 ("Doctor loan", True, "0% up to $1.5M (680+) or $2M (720+); 5% up to $2M", "None",
  "Residents and fellows: deferred loans can be excluded from qualification. Others: income-driven payment or 1% of the balance", "Up to $2M"),
 ("Conventional", False, "As little as 3%", "PMI if under 20% down",
  "Payment on your credit report; deferred loans count at 1% of the balance or a full payment", "Up to $855,400 in most counties, more in high-cost areas"),
 ("VA", False, "0%", "None; one-time funding fee of 2.15% on first use with under 5% down",
  "Left out if deferred 12+ months past closing; otherwise the higher of your payment or 5% of the balance divided by 12", "No VA limit with full entitlement"),
 ("Jumbo", False, "Often 10%–20%", "Usually none", "Standard rules: your payment counts", "Above your county's conforming limit"),
]
LINK = {"Doctor loan": "/loanoptions#physician-loan", "Conventional": "/loanoptions#conventional-30", "VA": "/loanoptions#va", "Jumbo": "/loanoptions#jumbo"}
cmp_rows = ''.join(
    f'<tr{" class=\"mx-hl\"" if hl else ""}><th scope="row"><a href="{LINK[n]}">{n}</a></th><td>{d}</td><td>{mi}</td><td>{sl}</td><td>{sz}</td></tr>'
    for n, hl, d, mi, sl, sz in CMP)

CHK = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
NO = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>'
def pill(t, ok=True):
    return f'<li class="ss-noq">{NO}<span>{t}</span></li>' if not ok else f'<li>{CHK}<span>{t}</span></li>'
def tip(ic, h, p):
    return f'<li><span class="ss-tip-ic">{ic}</span><div><h3>{h}</h3><p>{p}</p></div></li>'
state_opts = '<option value="">Choose your state</option>' + ''.join(
    f'<option value="{k}">{v}</option>' for k, v in sorted(STATES.items(), key=lambda kv: kv[1]))

body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}.mxp .ss-inel #mxp-pd,.mxp .ss-inel #mxp-pd2{{color:#D9502F !important}}.mxp .ss-dp{{left:50%;top:50%;width:min(420px,92%);transform:translate(-50%,-50%);padding:24px 26px !important}}.mxp .ss-dpn{{display:block;font-size:52px;font-weight:800;line-height:1;color:#7FDCEC;margin:8px 0 6px;font-variant-numeric:tabular-nums}}.mxp .ss-dpr{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:14px;font-size:14px;color:#DCE6EC}}.mxp .ss-dpr b{{color:#fff;font-variant-numeric:tabular-nums}}.mxp .ss-dpt{{height:12px;border-radius:6px;background:rgba(255,255,255,.12);margin-top:6px;overflow:hidden}}.mxp .ss-dpt i{{display:block;height:100%;border-radius:6px;width:100%}}.mxp .ss-dpt1 i{{background:#F7A48E}}.mxp .ss-dpt2 i{{background:linear-gradient(90deg,#1C97AE,#7FDCEC);transition:width 1.6s cubic-bezier(.6,0,.2,1)}}.mxp .ss-pmi{{display:inline-block;margin-top:16px;border:2px solid #2FBF71;color:#7FE3B5;font-weight:800;font-size:14px;padding:4px 12px;border-radius:8px;transform:rotate(-6deg) scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}}.mxp .ss-pmi.ss-on{{transform:rotate(-6deg) scale(1)}}.mxp .ss-tips li{{background:#fff !important;-webkit-backdrop-filter:none;backdrop-filter:none;border:1px solid #E1EAF0 !important;box-shadow:0 8px 24px rgba(14,42,71,.06)}}.mxp .ss-rev::before,.mxp .ss-rev::after{{content:"";position:absolute;border-radius:50%;filter:blur(80px);pointer-events:none}}.mxp .ss-rev::before{{width:460px;height:460px;right:-80px;top:-60px;background:rgba(28,151,174,.45)}}.mxp .ss-rev::after{{width:380px;height:380px;right:22%;bottom:-140px;background:rgba(244,103,68,.3)}}.mxp .ss-rev .mx-wrap{{position:relative;z-index:1}}.mxp .ss-revs blockquote p{{font-weight:700 !important;color:#fff !important}}.mxp .ss-revs figure{{background:linear-gradient(140deg,rgba(255,255,255,.18),rgba(255,255,255,.05));-webkit-backdrop-filter:blur(18px) saturate(150%);backdrop-filter:blur(18px) saturate(150%);border:1px solid rgba(255,255,255,.3);box-shadow:inset 0 1px 0 rgba(255,255,255,.3),0 24px 48px rgba(0,0,0,.28)}}.mxp .ss-med{{position:absolute;top:-22px;right:-18px;display:flex;align-items:center;gap:8px;padding:9px 12px;border-radius:14px;background:rgba(14,42,71,.82);border:1px solid rgba(127,220,236,.45);box-shadow:0 10px 24px rgba(0,0,0,.3);backdrop-filter:blur(8px);animation:ssF2 5s ease-in-out infinite}}.mxp .ss-medx{{width:34px;height:34px;border-radius:10px;background:#1C97AE;color:#fff;display:grid;place-items:center;animation:ssPulse 1.6s ease-in-out infinite}}.mxp .ss-ecg{{color:#7FDCEC;stroke-dasharray:130;stroke-dashoffset:130;animation:ssEcg 1.6s linear infinite}}@keyframes ssPulse{{0%,100%{{transform:scale(1);box-shadow:0 0 0 0 rgba(28,151,174,.6)}}20%{{transform:scale(1.12)}}40%{{transform:scale(1);box-shadow:0 0 0 10px rgba(28,151,174,0)}}}}@keyframes ssEcg{{0%{{stroke-dashoffset:130}}60%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-130}}}}@media (max-width:980px){{.mxp .ss-med{{right:14px;top:-20px}}}}@media (prefers-reduced-motion:reduce){{.mxp .ss-med,.mxp .ss-medx{{animation:none !important}}.mxp .ss-ecg{{animation:none !important;stroke-dashoffset:0}}}}@media (max-width:980px){{.mxp .ss-dp{{grid-column:1/-1;transform:none !important;left:auto;top:auto}}}}@media (prefers-reduced-motion:reduce){{.mxp .ss-dpt2 i,.mxp .ss-pmi{{transition:none !important}}}}.mxp .dl-cities{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin-top:26px}}.mxp .dl-cities a{{display:block;background:#fff;border:1px solid #E1EAF0;border-radius:14px;padding:14px 16px;text-decoration:none !important;box-shadow:0 6px 18px rgba(14,42,71,.05);transition:border-color .2s,transform .2s}}.mxp .dl-cities a:hover{{border-color:#1C97AE;transform:translateY(-2px)}}.mxp .dl-cities b{{display:block;color:#0E2A47;font-weight:700}}.mxp .dl-cities span{{display:block;color:#5B7085;font-size:14px;margin-top:2px}}</style>
<section class="ss-hero" aria-labelledby="mxu-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow"><a href="/loanoptions" style="color:inherit">Loan options</a> · Medical professionals</p>
      <h1 id="mxu-h1" class="ss-h1">Doctor <span class="ss-grad">home&nbsp;loans</span></h1>
      <p class="ss-lede">Buy with as little as 0% down and no PMI, borrow up to $2 million, and close on your signed contract before your first day.</p>
      <div class="mx-btns">{cta('hero', 'Get pre-approved')}{call('hero', 'mx-btn mx-btn-w')}</div>
      <p class="ss-trust"><span>No PMI</span><span>Up to $2 million</span><span>Close before you start working</span></p>
    </div>
    <div class="ss-stage" aria-hidden="true">
      <div class="ss-card ss-dp"><div class="ss-med"><span class="ss-medx"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/></svg></span><svg class="ss-ecg" viewBox="0 0 96 32" width="96" height="32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M2 18h22l5-10 7 20 6-14 4 4h48"/></svg></div><small>Down payment</small>
        <span class="ss-dpn" id="mxh-n">$0</span>
        <div class="ss-dpr"><span>Conventional, 20% down</span><b>$170,000</b></div><div class="ss-dpt ss-dpt1"><i></i></div>
        <div class="ss-dpr"><span>Doctor loan</span><b id="mxh-d">$0</b></div><div class="ss-dpt ss-dpt2"><i id="mxh-b"></i></div>
        <span class="ss-pmi" id="mxh-p"><span aria-hidden="true">✓ </span><span>No PMI</span></span>
      </div>
    </div>
  </div>
</section>

<section class="ss-band ss-band-soft" aria-label="Doctor loan highlights">
  <div class="mx-wrap" style="flex-direction:column;align-items:stretch">
    <ul class="ss-stats ss-rv">
      <li><b>0%</b><span>minimum down payment</span></li>
      <li><b data-ss-count="2" data-pre="$" data-suf="M">$2M</b><span>maximum loan amount</span></li>
      <li><b data-ss-count="150">150</b><span>days before your start date you can close</span></li>
    </ul>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-calc">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Down payment</p>
    <h2 id="mxu-calc" class="mx-h2">See what you'd put down</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:720px">Compare a doctor loan with a conventional loan at your price.</p>
    <div class="ss-calc ss-rv" id="mxp-calc">
      <div class="ss-panel">
        <div class="ss-f"><label for="mxp-state">Where you're buying</label><select id="mxp-state">{state_opts}</select></div>
        <div class="ss-f"><label for="mxp-price">Home price</label><input id="mxp-price" type="text" inputmode="numeric" autocomplete="off" value="$850,000"></div>
        <div class="ss-f"><span class="ss-lab" id="mxp-cr-l">Credit score</span><div class="ss-tog" role="group" aria-labelledby="mxp-cr-l"><button type="button" data-cr="720" aria-pressed="true">720 or higher</button><button type="button" data-cr="680" aria-pressed="false">680 to 719</button></div></div>
        <p class="ss-hint">Doctor loans go up to $2 million, for one-unit primary homes.</p>
        <p class="ss-note" data-when="over" hidden>Doctor loans are for homes priced up to $2 million. Above that, ask us about jumbo options.</p>
        <p class="ss-note" data-when="hi" hidden>Buying in Hawaii? See our <a href="/doctor-loans-hawaii">Hawaii doctor loan guide</a> for island prices, leasehold and lava zones.</p>
        <p class="ss-note ss-warn" data-when="nolend" hidden>In New York, Moxie offers business-purpose loans only for now, and we can't lend in Massachusetts yet.</p>
      </div>
      <div class="ss-out" aria-live="polite"><span id="mxp-inel" hidden>Ineligible</span>
        <div><small>Your down payment</small><div class="ss-q" id="mxp-pd">$0</div></div>
        <div class="ss-cbars">
          <div class="ss-cb ss-cbq"><span>Doctor loan</span><i><b id="mxp-bp"></b></i><em id="mxp-pd2">$0</em></div>
          <div class="ss-cb"><span>Conventional</span><i><b id="mxp-bc"></b></i><em id="mxp-cd">$170,000</em></div>
        </div>
        <div class="ss-row"><span>Cash you keep with a doctor loan</span><b class="ss-gain" id="mxp-keep">$170,000</b></div>
        <p>Conventional shown at 20% down to correspond with no PMI on doctor loans. Estimates for a one-unit primary home, based on our doctor loan programs' terms. Not a loan offer.</p>
        <div class="mx-btns" style="margin:0">{cta('calc', 'Get pre-approved')}</div>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec ss-rev" aria-labelledby="mxu-story">
  <div class="mx-wrap" style="display:block">
    <div class="ss-rev-top">
      <div><p class="mx-eyebrow" style="color:#7FDCEC">Client story</p><h2 id="mxu-story" class="mx-h2">How a Kona physician made Hawaii home</h2></div>
    </div>
    <div class="ss-revs ss-rv">
      <figure>
        <div class="ss-stars" aria-hidden="true">★★★★★</div>
        <blockquote><p>“Moxie Mortgage helped me purchase my first home in Hawaii through a unique physician loan program. They made the process smooth and were in constant communication with me. Extremely professional and reliable.”</p></blockquote>
        <figcaption><i aria-hidden="true">LD</i><span>Dr. Danesh – Kona, HI<small>Google review</small></span></figcaption>
      </figure>
      <div class="ss-story">
        <p>After moving to Hawaii, Dr. Danesh, later nominated for Hawaii's Doctor of the Year, was working with a traditional lender that didn't deliver on its promises. Her agent, Patrick, referred her to Moxie.</p>
        <p>We realigned how her debt-to-income ratio was calculated, placed her in a doctor loan program and closed on her Kona home at a rate lower than she expected.</p>
        <p style="margin-top:auto !important"><a class="ss-all" href="{STORY}">Read Dr. Danesh's story →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-what">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">The basics</p>
      <h2 id="mxu-what" class="mx-h2">What is a doctor loan?</h2>
      <p class="mx-speak">A doctor loan is a home loan designed for medical professionals early in their careers. It lets you buy with as little as 0% down, skip mortgage insurance and qualify on a signed employment contract, even before your first paycheck. Doctor loans look at where your career is headed, so residents and fellows can exclude deferred student loans from qualification and close up to 150 days before they start working.</p>
    </div>
    <div class="mx-box">
      <h3>Who qualifies</h3>
      <ul class="mx-dlist">
        <li><span class="mx-ck">{ICON['check']}</span><span>MD and DO physicians</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>DDS and DMD dentists</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>Pharmacists, podiatrists and veterinarians</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>Nurse anesthetists and nurse practitioners</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>Optometrists and physician assistants, with one program</span></li>
        <li><span class="mx-ck">{ICON['check']}</span><span>Residents, fellows and interns with an eligible degree</span></li>
      </ul>
      <p class="mx-note">At least one borrower whose income qualifies must hold the degree and be in active practice or under contract.</p>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-feat">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Program features</p>
    <h2 id="mxu-feat" class="mx-h2">What our doctor loans offer</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">Terms of the doctor loan programs available through Moxie as of December 2026. Programs change, so we'll confirm the latest when you apply.</p>
    <ul class="ss-tips ss-rv">
      {tip(ICON['home'], 'Little or nothing down', 'Finance 100% up to $1.5 million with a 680 credit score, or up to $2 million with 720 and up. Gifts can cover the whole down payment and closing costs.')}
      {tip(ICON['shield'], 'No PMI', 'No private mortgage insurance, even with less than 20% down. A conventional loan with under 20% down adds monthly PMI.')}
      {tip(ICO['cap'], 'Student loans, counted fairly', 'Residents and fellows can leave deferred, forbearance and $0 income-driven student loans out of their debt-to-income ratio. Attendings can use their documented income-driven payment.')}
      {tip(ICO['doc'], 'Close before you start working', 'Qualify with a signed contract or offer letter and close up to 150 days before your start date, or 60 days on a 1099 contract. Plan reserves to cover your payments until day one.')}
      {tip(ICO['up'], 'Bigger loan amounts', 'Borrow up to $2 million with debt-to-income ratios up to 50%, without the 10%–20% down most jumbo loans ask for.')}
      {tip(ICON['pct'], 'Fixed or adjustable', 'Choose a 15-, 20-, 25- or 30-year fixed rate, or a 5/6, 7/6 or 10/6 adjustable-rate mortgage.')}
    </ul>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-how">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="mxu-how" class="mx-h2">Buy before your first day</h2>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><span class="ss-num">01</span><h3>Get pre-approved on your contract</h3><p>Send your signed employment contract or offer letter. We'll match you with the program that fits your degree, credit and start date.</p></article>
      <article class="mx-card"><span class="ss-num">02</span><h3>Shop for your home</h3><p>Moving for a new job? Your agent can tour homes for you by video while we keep your approval current as you write offers.</p></article>
      <article class="mx-card"><span class="ss-num">03</span><h3>Close up to 150 days before you start work</h3><p>Close before your start date, with reserves set aside to cover your payments until your first paycheck.</p></article>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-cmp">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Compare</p>
    <h2 id="mxu-cmp" class="mx-h2">Doctor loan vs. conventional, VA and jumbo</h2>
    <p class="mx-muted" style="margin:10px 0 28px !important;max-width:720px">How the four most common choices for doctors stack up for a primary home in 2027.</p>
    <div class="mx-tbl-box" role="region" aria-labelledby="mxu-cmp" tabindex="0">
      <table>
        <caption style="position:absolute;left:-9999px">Doctor loan compared with conventional, VA and jumbo loans</caption>
        <thead><tr><th scope="col">Loan</th><th scope="col">Down payment</th><th scope="col">Mortgage insurance</th><th scope="col">Student loans</th><th scope="col">Loan size</th></tr></thead>
        <tbody>{cmp_rows}</tbody>
      </table>
    </div>
    <p class="mx-note">Veteran and physician? Compare both. VA's funding fee is waived if you receive VA disability compensation. <a href="/loanoptions">See all loan options</a>.</p>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-why">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Why Moxie</p>
    <h2 id="mxu-why" class="mx-h2">Why use a wholesale lender for a doctor loan</h2>
    <div class="ss-ways ss-rv">
      <div class="mx-card"><span class="mx-ico">{ICON['grid']}</span><h3>Matched to the right program</h3><p>Our doctor loan programs differ on degrees, credit scores, loan limits and leasehold. We match your file to the one that fits and work with your contract and start date.</p></div>
      <div class="mx-card"><span class="mx-ico">{ICON['pct']}</span><h3>Wholesale pricing</h3><p>Moxie's rates averaged 0.688% lower than Rocket Mortgage's from April 2024 to November 2026.{DAG}</p><a class="mx-more" href="/rate-study">See the rate study →</a></div>
      <div class="mx-card"><span class="mx-ico">{ICO['phone']}</span><h3>Talk to a loan expert</h3><p>Questions about your contract, start date or student loans? A Moxie loan expert can walk you through your options.</p>{call('why', 'mx-more', 'Call ')}</div>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-cities">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">By city</p>
    <h2 id="mxu-cities" class="mx-h2">Doctor loans near major medical&nbsp;centers</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">Matching, starting a fellowship or taking an attending job? See local prices, loan limits and closing costs where doctors are&nbsp;moving.</p>
    <div class="dl-cities ss-rv"><a href="/doctor-loans-baltimore"><b>Baltimore, MD</b><span data-mx-noi18n>Johns Hopkins</span></a><a href="/doctor-loans-bethesda"><b>Bethesda, MD</b><span data-mx-noi18n>NIH · Walter Reed</span></a><a href="/doctor-loans-philadelphia"><b>Philadelphia, PA</b><span data-mx-noi18n>Penn · Jefferson</span></a><a href="/doctor-loans-pittsburgh"><b>Pittsburgh, PA</b><span data-mx-noi18n>UPMC</span></a><a href="/doctor-loans-new-brunswick"><b>New Brunswick, NJ</b><span data-mx-noi18n>RWJ University Hospital</span></a><a href="/doctor-loans-new-haven"><b>New Haven, CT</b><span data-mx-noi18n>Yale New Haven</span></a><a href="/doctor-loans-cleveland"><b>Cleveland, OH</b><span data-mx-noi18n>Cleveland Clinic</span></a><a href="/doctor-loans-columbus"><b>Columbus, OH</b><span data-mx-noi18n>Ohio State Wexner</span></a><a href="/doctor-loans-atlanta"><b>Atlanta, GA</b><span data-mx-noi18n>Emory · Grady</span></a><a href="/doctor-loans-durham-chapel-hill"><b>Durham and Chapel Hill, NC</b><span data-mx-noi18n>Duke · UNC</span></a><a href="/doctor-loans-miami"><b>Miami, FL</b><span data-mx-noi18n>Jackson · UHealth</span></a><a href="/doctor-loans-nashville"><b>Nashville, TN</b><span data-mx-noi18n>Vanderbilt</span></a><a href="/doctor-loans-houston"><b>Houston, TX</b><span data-mx-noi18n>Texas Medical Center</span></a><a href="/doctor-loans-dallas"><b>Dallas, TX</b><span data-mx-noi18n>UT Southwestern</span></a><a href="/doctor-loans-rochester-mn"><b>Rochester, MN</b><span data-mx-noi18n>Mayo Clinic</span></a><a href="/doctor-loans-denver"><b>Denver, CO</b><span data-mx-noi18n>Anschutz Medical Campus</span></a><a href="/doctor-loans-salt-lake-city"><b>Salt Lake City, UT</b><span data-mx-noi18n>University of Utah Health</span></a><a href="/doctor-loans-phoenix"><b>Phoenix, AZ</b><span data-mx-noi18n>Mayo Clinic Arizona · Banner</span></a><a href="/doctor-loans-seattle"><b>Seattle, WA</b><span data-mx-noi18n>UW Medicine</span></a><a href="/doctor-loans-hawaii"><b>Hawaii</b><span data-mx-noi18n>Queen's · Kaiser</span></a></div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="mxu-faq" class="mx-h2">Doctor loan questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="mxu-cta" class="mx-h2" style="color:#fff">Starting a new position?</h2>
        <p>Send us your contract and we'll show you every doctor loan program you qualify for, side by side.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>{DAG} Moxie Mortgage's 30-year fixed rates averaged 0.688% lower than Rocket Mortgage's across 98 weeks from April 2024 to November 2026, comparing the same scenario each week: a $275,000 loan, 740 credit score and 80% loan-to-value. Your rate depends on your credit, loan and market conditions. <a href="/rate-study">See the full rate study</a>.</p>
      <p>Program terms reflect the doctor loan programs available through Moxie as of December 2026 and can change. Doctor loans are for one-unit primary residences, for purchases and rate-and-term refinances. This is not a commitment to lend; all loans are subject to credit approval.</p>
      <p>Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.</p>
    </div>
  </div>
</section>
"""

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
var PAGE = '{PAGE}', ST = {json.dumps(sorted(STATES))}, NOLEND = {json.dumps(NOLEND)}, N2A = {json.dumps(NAME2ABBR, separators=(',', ':'))};
var $ = function (id) {{ return root.querySelector('#' + id); }};
var st = $('mxp-state'), pr = $('mxp-price'), cr = '720';
var money = function (n) {{ return '$' + Math.round(n).toLocaleString('en-US'); }};
var num = function () {{ var v = parseInt((pr.value || '').replace(/[^0-9]/g, ''), 10); return isNaN(v) ? 0 : v; }};
function show(when, on) {{ root.querySelectorAll('[data-when="' + when + '"]').forEach(function (el) {{ el.hidden = !on; }}); }}
function phones(hi) {{
  root.querySelectorAll('[data-mx-phone]').forEach(function (a) {{
    a.href = 'tel:' + (hi ? '{HI_TEL}' : '{PHONE_TEL}');
    var n = a.querySelector('[data-mx-num]'); if (n) n.textContent = (n.getAttribute('data-pre') || '') + (hi ? '{HI_PHONE}' : '{PHONE}');
  }});
}}
// doctor loan programs: 100% to $1.5M at 680, to $2M at 720; 95% to $2M; $2M maximum loan
function calc() {{
  var s = st.value, p = num(), pd;
  var over = p > 2000000;
  if (cr === '720') pd = 0;
  else pd = p <= 1500000 ? 0 : p * 0.05;
  var cd = p * 0.2, top = Math.max(pd, cd, 1);
  var inel = (root.querySelector('#mxp-inel') || {{}}).textContent || 'Ineligible';
  if (over) top = cd;
  $('mxp-pd').textContent = over ? inel : money(pd); $('mxp-pd2').textContent = over ? inel : money(pd);
  $('mxp-calc').classList.toggle('ss-inel', over);
  $('mxp-cd').textContent = money(cd); $('mxp-keep').textContent = over ? '—' : money(Math.max(0, cd - pd));
  $('mxp-bp').style.width = over ? '0%' : Math.max(pd / top * 100, pd > 0 ? 2 : 0) + '%'; $('mxp-bc').style.width = (cd / top * 100) + '%';
  show('over', over); show('hi', s === 'HI'); show('nolend', NOLEND.indexOf(s) > -1);
  phones(s === 'HI');
}}
function pick(s, how) {{
  if (ST.indexOf(s) < 0) return; st.value = s; calc();
  MX.store.sset('mx_phys_state', s);
  if (how) MX.track('physician_state', {{ page: PAGE, state: s, how: how }});
}}
st.addEventListener('change', function () {{ if (st.value) pick(st.value, 'select'); else calc(); }});
root.querySelectorAll('[data-cr]').forEach(function (b) {{
  b.addEventListener('click', function () {{
    cr = b.getAttribute('data-cr');
    root.querySelectorAll('[data-cr]').forEach(function (x) {{ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }});
    calc();
  }});
}});
pr.addEventListener('input', calc);
pr.addEventListener('blur', function () {{ var p = num(); if (p) pr.value = money(p); calc(); MX.track('physician_calc', {{ page: PAGE, price: p, credit: cr }}); }});
root.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a'); if (!a || !root.contains(a)) return;
  if (a.hasAttribute('data-cta')) MX.track('cta_click', {{ page: PAGE, position: a.getAttribute('data-cta'), cta: a.textContent.trim(), state: st.value }});
  else if (a.hasAttribute('data-call')) MX.track('call_click', {{ page: PAGE, position: a.getAttribute('data-call'), phone: a.getAttribute('href').replace('tel:', '') }});
}});
root.querySelectorAll('.mx-faq details').forEach(function (d) {{
  d.addEventListener('toggle', function () {{ if (d.open) MX.track('faq_open', {{ page: PAGE, question: d.querySelector('h3').textContent }}); }});
}});
// starting state: ?state=XX, then this visit's earlier choice, then the visitor's location
var V = MX.visitor(), q = (V.qs.get('state') || '').toUpperCase(), saved = MX.store.sget('mx_phys_state');
calc();
if (ST.indexOf(q) > -1) pick(q, 'url');
else if (saved && ST.indexOf(saved) > -1) pick(saved);
else MX.region(V.qs, V.override, function (hi) {{
  if (st.value) return;
  if (hi) return pick('HI', 'geo');
  var r = (MX.store.sget('mx_region') || '').toLowerCase();
  if (N2A[r]) pick(N2A[r], 'geo');
}});

// hero: conventional 20% down counts down to the doctor loan's $0
(function () {{
  var n = root.querySelector('#mxh-n'), d = root.querySelector('#mxh-d'), bar = root.querySelector('#mxh-b'), pm = root.querySelector('#mxh-p');
  if (!n) return;
  var f = function (v) {{ return '$' + Math.round(v).toLocaleString('en-US'); }};
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{ bar.style.width = '0%'; pm.classList.add('ss-on'); return; }}
  function run() {{
    bar.style.transition = 'none'; bar.style.width = '100%'; n.textContent = d.textContent = f(170000); pm.classList.remove('ss-on');
    void bar.offsetWidth;
    setTimeout(function () {{
      bar.style.transition = ''; bar.style.width = '0%';
      var t0 = performance.now();
      (function tick(t) {{
        var k = Math.min(1, (t - t0) / 1600), v = 170000 * Math.pow(1 - k, 3);
        n.textContent = d.textContent = f(v);
        if (k < 1) requestAnimationFrame(tick); else pm.classList.add('ss-on');
      }})(t0);
    }}, 900);
  }}
  run(); setInterval(function () {{ if (!document.hidden) run(); }}, 6500);
}})();
{SS_JS.strip()}
"""

graph = [ORG] + [
  {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
   "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
   "about": {"@id": SITE + "/#org"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + PATH + "#breadcrumb"}, "dateModified": "2026-12-07",
   "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".mx-speak"]}},
  {"@type": "BreadcrumbList", "@id": SITE + PATH + "#breadcrumb", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Loan options", "item": SITE + "/loanoptions"},
    {"@type": "ListItem", "position": 3, "name": "Doctor loans", "item": SITE + PATH}]},
  faq_schema([(q, plain(a)) for q, a in FAQS]),
]

out = wrap('mx-physician-us', body, script, jsonld(graph), 'PHYSICIAN LOANS PAGE (' + PATH + ')')
out = out.replace('<div class="mxp" id="mx-physician-us">', '<div class="mxp ss-js" id="mx-physician-us">', 1)
open('/home/claude/build/out/moxie-physician-loans-embed.html', 'w', encoding='utf-8').write(out)
print('physician-us ok', len(out) // 1024, 'KB | title', len(TITLE), '| desc', len(DESC))
