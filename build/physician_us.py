"""Physician home loans, national (/physician-loans).

The content everyone (and Google) sees is national. One part adapts to the visitor: the "Check your area" card picks the
visitor's state from the site's location lookup (MX.region / geojs, same as the Hawaii hero), or ?state=XX, and shows that
county's 2027 conforming limit and the down payment on a physician loan vs. a conventional loan at the price they enter.
Phone numbers follow the site rule: 480.660.2518, or 808.818.5618 when the visitor (or the state they pick) is Hawaii.

Program terms: Moxie's two physician programs (guides dated 07.22.2026 and 08.10.2026), read Dec 7, 2026.
County limits: FHFA 2027 list, from the "Database: Conforming Loan Limits By County" sheet (tab 2027) -> cll2027.json.
"""
import json, re, html
from common import *
from phys_shared import ICO, EXTRA_CSS

PAGE = "physician-loans"
PATH = "/" + PAGE
TITLE = "Physician Loans: 0–5% Down, No PMI | Moxie Mortgage"
DESC = ("Physician and doctor home loans with as little as 0% down, no PMI, up to $2 million and closing on your "
        "signed contract. Check your county's limit.")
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
SMALL = {"Of", "And", "The"}
def county_name(c):
    t = ' '.join(w.capitalize() if w.upper() not in ('DC',) else w for w in c.lower().split())
    t = re.sub(r'\bMc(\w)', lambda m: 'Mc' + m.group(1).upper(), t)
    return ' '.join(w.lower() if w in SMALL and i else w for i, w in enumerate(t.split()))
raw = json.load(open('/home/claude/build/cll2027.json'))
CLL = {s: {"b": raw[s]["b"], "h": {county_name(c): v for c, v in raw[s]["h"].items()}} for s in STATES}
assert CLL["CA"]["b"] == 855400 and CLL["HI"]["b"] == 1283100

def cta(pos, text, cls='mx-btn mx-btn-p'):
    return f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={PAGE}_{pos}">{text}</a>'
def call(pos, cls='mx-btn mx-btn-o', prefix='Call '):
    return f'<a class="{cls}" data-call="{pos}" data-mx-phone href="tel:{PHONE_TEL}"><span data-mx-num data-pre="{prefix}">{prefix}{PHONE}</span></a>'

US_CSS = r"""
.mx-area{background:#fff;border:1px solid var(--line);border-radius:24px;padding:28px;box-shadow:0 24px 48px rgba(14,42,71,.12)}
.mx-area h2{font-size:24px;font-weight:800;margin-bottom:4px !important}
.mx-area .mx-sub{color:var(--muted);font-size:15px;margin-bottom:18px !important}
.mx-fields{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.mx-fields .mx-full{grid-column:1/-1}
@media (max-width:420px){.mx-fields{grid-template-columns:minmax(0,1fr)}}
.mx-fld label{display:block;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.mxp .mx-fld select,.mxp .mx-fld input{width:100%;height:48px;border:1px solid #B9C8D2;border-radius:12px;padding:0 12px;font-family:inherit;font-size:17px;font-weight:600;color:var(--navy);background:#fff;margin:0;box-sizing:border-box}
.mxp .mx-fld select:focus,.mxp .mx-fld input:focus{outline:3px solid #9ADBE8;border-color:var(--bt)}
.mx-res{margin-top:18px !important;border-top:1px solid var(--line)}
.mx-res li{display:flex !important;justify-content:space-between;align-items:baseline;gap:12px;padding:12px 0 !important;border-bottom:1px solid var(--line)}
.mx-res li span:first-child{color:#344455;font-size:15px}
.mx-res li strong{font-size:20px;font-weight:800;white-space:nowrap}
.mx-res li.mx-win strong{color:#0F7A4F}
.mx-area .mx-msg{margin-top:14px !important;font-size:15px;border-radius:12px;padding:12px 14px;background:#EAF7FA;color:#0F4F5C}
.mx-area .mx-msg.mx-warn{background:#FFF6F3;color:#6B2E1C}
.mx-area .mx-tiny{font-size:12.5px;color:var(--muted);margin-top:12px !important;line-height:1.5}
.mx-hero-media .mx-area{width:100%}
"""

FAQS = [
 ("What is a physician loan?",
  "<p>A physician loan, or doctor loan, is a mortgage for physicians, dentists and other medical professionals. It lets you buy a primary home with as little as 0% down and no PMI, borrow up to $2 million, and qualify on a signed contract before you start work.</p>"),
 ("Who qualifies for a physician loan?",
  "<p>Our physician programs accept MD and DO physicians, DDS and DMD dentists, pharmacists (PharmD), podiatrists (DPM), veterinarians (DVM), nurse anesthetists (CRNA) and nurse practitioners, plus residents, fellows and interns with one of those degrees. One program also accepts optometrists (OD) and physician assistants (PA). Chiropractors aren't eligible.</p>"
  "<p>The home has to be a one-unit primary residence, and you'll need a credit score of at least 680.</p>"),
 ("Can residents and fellows get a physician loan?",
  "<p>Yes. Residents, fellows and interns with an eligible degree can qualify on their current salary or on a signed contract for their next position. A housing allowance paid to you in cash can count as income.</p>"
  "<p>Residents and fellows can also leave deferred student loans out of their debt-to-income ratio.</p>"),
 ("How much do I need to put down?",
  "<p>As little as 0%. You can finance 100% up to $1.5 million with a 680 credit score, or up to $2 million with 720 or higher, and 95% up to $2 million. Gifts from family can cover the full down payment and closing costs.</p>"
  "<p>Depending on your loan size, you may need a few months of payments in reserve.</p>"),
 ("Do physician loans have PMI?",
  "<p>No. Our physician loans don't require mortgage insurance, even with 0% down. That's the biggest difference from a low down payment conventional loan.</p>"),
 ("How are my student loans counted?",
  "<p>If you're a resident or fellow qualifying on your training income, deferred loans, loans in forbearance and $0 income-driven payments can be left out of your debt-to-income ratio.</p>"
  "<p>Otherwise, we use the payment on your credit report or your documented income-driven repayment amount. A deferred loan with no payment counts at 1% of the balance or a fully amortizing payment.</p>"),
 ("Can I close before I start my new job?",
  "<p>Yes. With a fully signed employment contract or offer letter, your start date can be up to 150 days after closing, or 60 days if you're a 1099 contractor. You'll need reserves to cover each month's payment between closing and your start date.</p>"
  "<p>Conventional loans also accept an offer letter, but your start date has to fall within 90 days after closing.</p>"),
 ("Is a physician loan better than a conventional or VA loan?",
  "<p>Not always. With 20% down, a conventional loan may price better. Veterans with full entitlement can buy with 0% down and no VA loan limit.</p>"
  "<p>A physician loan tends to win when you want to keep your cash, skip PMI, or need a loan above your county's conforming limit. We'll price your options side by side.</p>"),
 ("What kinds of homes can I buy with a physician loan?",
  "<p>One-unit primary residences: single-family homes, townhomes, PUDs and Fannie Mae warrantable condos. One program also accepts co-ops. Second homes, investment properties, 2–4 unit homes, condotels and non-warrantable condos aren't eligible.</p>"
  "<p>One program can finance leasehold when the lease runs at least five years past the end of the loan. If the condo is non-warrantable, see our <a href=\"/nonwarrantable\">non-warrantable condo loans</a>.</p>"),
 ("Where can I get a physician loan with Moxie?",
  "<p>In the 50 states and Washington, DC, except New York and Massachusetts, where Moxie can't lend yet. Physician loans aren't available for homes in U.S. territories.</p>"
  "<p>Buying in Hawaii? See our <a href=\"/physician-loans-hawaii\">Hawaii physician loan guide</a> for island prices, leasehold and lava zones.</p>"),
]
def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s.replace('</p><p>', ' ')))).strip().replace(' .', '.').replace(' ,', ',')

CMP = [
 ("Physician loan", True, "0% up to $1.5M (680+) or $2M (720+); 5% up to $2M", "None",
  "Residents and fellows: deferred loans can be left out. Others: income-driven payment or 1% of the balance", "Up to $2M"),
 ("Conventional", False, "As little as 3%", "PMI if under 20% down",
  "Payment on your credit report; deferred loans count at 1% of the balance or a full payment", "Up to $855,400 in most counties, more in high-cost areas"),
 ("VA", False, "0%", "None; one-time funding fee of 2.15% on first use with under 5% down",
  "Left out if deferred 12+ months past closing; otherwise the higher of your payment or 5% of the balance divided by 12", "No VA limit with full entitlement"),
 ("Jumbo", False, "Often 10%–20%", "Usually none", "Standard rules: your payment counts", "Above your county's conforming limit"),
]
LINK = {"Physician loan": "/loanoptions#physician-loan", "Conventional": "/loanoptions#conventional-30", "VA": "/loanoptions#va", "Jumbo": "/loanoptions#jumbo"}
cmp_rows = ''.join(
    f'<tr{" class=\"mx-hl\"" if hl else ""}><th scope="row"><a href="{LINK[n]}">{n}</a></th><td>{d}</td><td>{mi}</td><td>{sl}</td><td>{sz}</td></tr>'
    for n, hl, d, mi, sl, sz in CMP)

state_opts = '<option value="">Choose your state</option>' + ''.join(
    f'<option value="{k}">{v}</option>' for k, v in sorted(STATES.items(), key=lambda kv: kv[1]))

area = f"""
<div class="mx-area" id="mxp-area">
  <h2>Check your area</h2>
  <p class="mx-sub">See your county's 2027 limit and what you'd put down.</p>
  <div class="mx-fields">
    <div class="mx-fld"><label for="mxp-state">State</label><select id="mxp-state">{state_opts}</select></div>
    <div class="mx-fld"><label for="mxp-credit">Credit score</label><select id="mxp-credit"><option value="720">720 or higher</option><option value="680">680 to 719</option></select></div>
    <div class="mx-fld mx-full" id="mxp-county-f" hidden><label for="mxp-county">County</label><select id="mxp-county"></select></div>
    <div class="mx-fld mx-full"><label for="mxp-price">Home price</label><input id="mxp-price" type="text" inputmode="numeric" autocomplete="off" value="$850,000"></div>
  </div>
  <ul class="mx-res" id="mxp-res" aria-live="polite">
    <li><span>2027 conforming limit</span><strong id="mxp-lim">$855,400</strong></li>
    <li class="mx-win"><span>Physician loan down payment</span><strong id="mxp-pd">$0</strong></li>
    <li><span>Conventional down payment to skip PMI</span><strong id="mxp-cd">$170,000</strong></li>
  </ul>
  <p class="mx-msg mx-warn" data-when="jumbo" hidden>At this price, a conventional loan with 20% down is above your county's conforming limit, so it would be a jumbo loan.</p>
  <p class="mx-msg" data-when="over" hidden>Physician loans go up to $2 million, so the amount above that is part of your down payment.</p>
  <p class="mx-msg" data-when="hi" hidden>Buying in Hawaii? See our <a href="/physician-loans-hawaii">Hawaii physician loan guide</a> for island prices, leasehold and lava zones.</p>
  <p class="mx-msg mx-warn" data-when="nolend" hidden>Moxie can't lend in New York or Massachusetts yet.</p>
  <p class="mx-tiny">Estimates for a one-unit primary home, based on FHFA's 2027 conforming loan limits and our physician programs' terms. Not a loan offer.</p>
</div>"""

body = f"""
<style>{EXTRA_CSS.strip()}{US_CSS.strip()}</style>
<nav class="mx-crumb" aria-label="Breadcrumb"><div class="mx-wrap"><ol><li><a href="/">Home</a></li><li><a href="/loanoptions">Loan options</a></li><li><span aria-current="page">Physician loans</span></li></ol></div></nav>

<section class="mx-hero" aria-labelledby="mxu-h1">
  <div class="mx-wrap">
    <div class="mx-hero-copy">
      <p class="mx-eyebrow mx-rise">Doctor loans for physicians, dentists and more</p>
      <h1 id="mxu-h1" class="mx-h1 mx-rise">Physician home loans</h1>
      <p class="mx-lede mx-rise mx-d2">Buy with as little as 0% down and no PMI, borrow up to $2 million, and close on your signed contract before your first day.</p>
      <div class="mx-btns mx-rise mx-d2">{cta('hero', 'Get pre-approved')}{call('hero')}</div>
      <ul class="mx-stats mx-rise mx-d2">
        <li><strong>0%–5%</strong><span>Down payment</span></li>
        <li><strong>$0</strong><span>Monthly PMI</span></li>
        <li><strong>$2M</strong><span>Maximum loan</span></li>
      </ul>
      <p class="mx-note">Program terms as of December 2026. Yours depend on your credit, loan size and profession.</p>
    </div>
    <div class="mx-hero-media mx-fade">{area}</div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-what">
  <div class="mx-wrap mx-two">
    <div class="mx-prose">
      <p class="mx-eyebrow">The basics</p>
      <h2 id="mxu-what" class="mx-h2">What is a physician loan?</h2>
      <p class="mx-speak">A physician loan, often called a doctor loan, is a mortgage built around how medical careers work: big student loans, a new contract and income that's about to jump. Most are portfolio loans, meaning the lender keeps the loan instead of selling it to Fannie Mae or Freddie Mac, so it can set its own rules.</p>
      <p>That's how these programs can skip mortgage insurance on a low down payment, count your future salary from a signed contract and treat deferred student loans more gently than standard guidelines do.</p>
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
      <p class="mx-note">At least one borrower whose income qualifies must hold the degree and be in active practice or under contract. Chiropractors aren't eligible.</p>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-feat">
  <div class="mx-wrap">
    <div class="mx-head">
      <div><p class="mx-eyebrow">Program features</p><h2 id="mxu-feat" class="mx-h2">What our physician loans offer</h2></div>
      <p class="mx-muted">Terms of the physician loan programs available through Moxie as of December 2026. Programs change, so we'll confirm the latest when you apply.</p>
    </div>
    <div class="mx-feat">
      <article class="mx-card"><span class="mx-ico">{ICON['home']}</span><h3>Little or nothing down</h3><p>Finance 100% up to $1.5 million with a 680 credit score, or up to $2 million with 720 and up. Gifts can cover the whole down payment and closing costs.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICON['shield']}</span><h3>No PMI</h3><p>No private mortgage insurance, even with less than 20% down. A conventional loan with under 20% down adds monthly PMI.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['cap']}</span><h3>Student loans, counted fairly</h3><p>Residents and fellows can leave deferred, forbearance and $0 income-driven student loans out of their debt-to-income ratio. Attendings can use their documented income-driven payment.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['doc']}</span><h3>Close before you start</h3><p>Qualify with a signed contract or offer letter and close up to 150 days before your start date, or 60 days on a 1099 contract. Plan reserves to cover your payments until day one.</p></article>
      <article class="mx-card"><span class="mx-ico">{ICO['up']}</span><h3>Bigger loan amounts</h3><p>Borrow up to $2 million, well past the 2027 conforming limit of $855,400 in most counties, with debt-to-income ratios up to 50% and without the 10%–20% down most jumbo loans ask for.</p></article>
      <article class="mx-card" style="background:var(--navy);border-color:var(--navy);color:#fff"><h3>See what you qualify for</h3><p style="color:#C9D6DF">Send us your contract and we'll show you every physician program that fits, side by side.</p><div class="mx-btns" style="margin-top:auto">{cta('features', 'Get pre-approved')}</div></article>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-how">
  <div class="mx-wrap">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="mxu-how" class="mx-h2">Buy before your first day</h2>
    <ol class="mx-steps">
      <li><h3>Get pre-approved on your contract</h3><p>Send your signed employment contract or offer letter. We'll match you with the program that fits your degree, credit and start date.</p></li>
      <li><h3>Shop for your home</h3><p>Moving for a new job? Your agent can tour homes for you by video while we keep your approval current as you write offers.</p></li>
      <li><h3>Close up to 150 days before you start work</h3><p>Close before your start date, with reserves set aside to cover your payments until your first paycheck.</p></li>
    </ol>
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-cmp">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Compare</p>
    <h2 id="mxu-cmp" class="mx-h2">Physician loan vs. conventional, VA and jumbo</h2>
    <p class="mx-muted" style="margin:10px 0 28px !important;max-width:720px">How the four most common choices for doctors stack up for a primary home in 2027.</p>
    <div class="mx-tbl-box" role="region" aria-labelledby="mxu-cmp" tabindex="0">
      <table>
        <caption style="position:absolute;left:-9999px">Physician loan compared with conventional, VA and jumbo loans</caption>
        <thead><tr><th scope="col">Loan</th><th scope="col">Down payment</th><th scope="col">Mortgage insurance</th><th scope="col">Student loans</th><th scope="col">Loan size</th></tr></thead>
        <tbody>{cmp_rows}</tbody>
      </table>
    </div>
    <p class="mx-note">Veteran and physician? Compare both. VA's funding fee is waived if you receive VA disability compensation. <a href="/loanoptions">See all loan options</a>.</p>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-prop">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Eligible homes</p>
    <h2 id="mxu-prop" class="mx-h2" style="margin-bottom:28px !important">Which homes qualify</h2>
    <div class="mx-tenure">
      <article class="mx-card"><span class="mx-tag">Eligible</span><h3>One-unit primary homes</h3><p>Single-family homes, townhomes, PUDs and Fannie Mae warrantable condos, plus co-ops with one program. You can also refinance one at a new rate and term.</p></article>
      <article class="mx-card"><span class="mx-tag">Not eligible</span><h3>Second homes and rentals</h3><p>Second homes, investment properties, 2–4 unit homes, condotels and non-warrantable condos. For those, see our <a href="/nonwarrantable">non-warrantable condo</a> and <a href="/dscr">DSCR</a> loans.</p></article>
    </div>
    <div class="mx-callout"><p><strong>Leasehold or a land lease?</strong> One of our physician programs can finance it when the lease runs at least five years past the end of the loan; the other can't. Send us the listing before you write an offer.</p></div>
  </div>
</section>

<section class="mx-sec mx-dark" aria-labelledby="mxu-story">
  <div class="mx-wrap mx-story">
    <div>
      <p class="mx-eyebrow">Client story</p>
      <h2 id="mxu-story" class="mx-h2">How a Kona physician made Hawaii home</h2>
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

<section class="mx-sec" aria-labelledby="mxu-why">
  <div class="mx-wrap">
    <p class="mx-eyebrow">Why Moxie</p>
    <h2 id="mxu-why" class="mx-h2" style="margin-bottom:28px !important">Why use a broker for a physician loan</h2>
    <div class="mx-grid">
      <div class="mx-card"><span class="mx-ico">{ICON['grid']}</span><h3>Matched to the right program</h3><p>Our physician programs differ on degrees, credit scores, loan limits and leasehold. We match your file to the one that fits and work with your contract and start date.</p></div>
      <div class="mx-card"><span class="mx-ico">{ICON['pct']}</span><h3>Wholesale pricing</h3><p>Moxie's rates averaged 0.688% lower than Rocket Mortgage's from April 2024 to November 2026.{DAG}</p><a class="mx-more" href="/rate-study">See the rate study →</a></div>
      <div class="mx-card"><span class="mx-ico">{ICO['phone']}</span><h3>Talk to a loan expert</h3><p>Questions about your contract, start date or student loans? A Moxie loan expert can walk you through your options.</p>{call('why', 'mx-more', 'Call ')}</div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="mxu-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="mxu-faq" class="mx-h2">Physician loan questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec" aria-labelledby="mxu-cta" style="padding-top:24px">
  <div class="mx-wrap">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="mxu-cta" class="mx-h2" style="color:#fff">Starting a new position?</h2>
        <p>Send us your contract and we'll show you every physician program you qualify for, side by side.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>{DAG} Moxie Mortgage's 30-year fixed rates averaged 0.688% lower than Rocket Mortgage's across 98 weeks from April 2024 to November 2026, comparing the same scenario each week: a $275,000 loan, 740 credit score and 80% loan-to-value. Your rate depends on your credit, loan and market conditions. <a href="/rate-study">See the full rate study</a>.</p>
      <p>Program terms reflect the physician loan programs available through Moxie as of December 2026 and can change. Physician loans are for one-unit primary residences, for purchases and rate-and-term refinances. Conforming loan limits are FHFA's 2027 one-unit limits. This is not a commitment to lend; all loans are subject to credit approval.</p>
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
var PAGE = '{PAGE}', D = {json.dumps(CLL, separators=(',', ':'))}, NOLEND = {json.dumps(NOLEND)}, N2A = {json.dumps(NAME2ABBR, separators=(',', ':'))};
var $ = function (id) {{ return root.querySelector('#' + id); }};
var st = $('mxp-state'), cr = $('mxp-credit'), co = $('mxp-county'), cof = $('mxp-county-f'), pr = $('mxp-price');
var money = function (n) {{ return '$' + Math.round(n).toLocaleString('en-US'); }};
var num = function () {{ var v = parseInt((pr.value || '').replace(/[^0-9]/g, ''), 10); return isNaN(v) ? 0 : v; }};
function show(when, on) {{ root.querySelectorAll('[data-when="' + when + '"]').forEach(function (el) {{ el.hidden = !on; }}); }}
function phones(hi) {{
  root.querySelectorAll('[data-mx-phone]').forEach(function (a) {{
    a.href = 'tel:' + (hi ? '{HI_TEL}' : '{PHONE_TEL}');
    var n = a.querySelector('[data-mx-num]'); if (n) n.textContent = (n.getAttribute('data-pre') || '') + (hi ? '{HI_PHONE}' : '{PHONE}');
  }});
}}
function counties() {{
  var d = D[st.value], names = d ? Object.keys(d.h) : [];
  co.innerHTML = '';
  if (!names.length) {{ cof.hidden = true; return; }}
  var o = document.createElement('option'); o.value = ''; o.textContent = 'All other counties'; co.appendChild(o);
  names.forEach(function (c) {{ var x = document.createElement('option'); x.value = c; x.textContent = c; co.appendChild(x); }});
  cof.hidden = false;
}}
function calc() {{
  var s = st.value, d = D[s], lim = d ? (d.h[co.value] || d.b) : 855400, p = num(), c = cr.value;
  var pd;
  if (c === '720') pd = Math.max(0, p - 2000000);
  else pd = p <= 1500000 ? 0 : (p * 0.95 <= 2000000 ? p * 0.05 : p - 2000000);
  $('mxp-lim').textContent = money(lim);
  $('mxp-pd').textContent = money(pd);
  $('mxp-cd').textContent = money(p * 0.2);
  show('jumbo', p * 0.8 > lim); show('over', p > 2000000); show('hi', s === 'HI'); show('nolend', NOLEND.indexOf(s) > -1);
  phones(s === 'HI');
}}
function pick(s, how) {{
  if (!D[s]) return; st.value = s; counties(); calc();
  MX.store.sset('mx_phys_state', s);
  if (how) MX.track('physician_area', {{ page: PAGE, state: s, how: how }});
}}
st.addEventListener('change', function () {{ pick(st.value, 'select'); if (!st.value) {{ counties(); calc(); }} }});
co.addEventListener('change', function () {{ calc(); MX.track('physician_area', {{ page: PAGE, state: st.value, county: co.value || 'other', how: 'county' }}); }});
cr.addEventListener('change', calc);
pr.addEventListener('input', calc);
pr.addEventListener('blur', function () {{ var p = num(); if (p) pr.value = money(p); calc(); }});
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
if (D[q]) pick(q, 'url');
else if (saved && D[saved]) pick(saved);
else MX.region(V.qs, V.override, function (hi) {{
  if (st.value) return;
  if (hi) return pick('HI', 'geo');
  var r = (MX.store.sget('mx_region') || '').toLowerCase();
  if (N2A[r]) pick(N2A[r], 'geo');
}});
"""

graph = [ORG] + [
  {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
   "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
   "about": {"@id": SITE + "/#org"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + PATH + "#breadcrumb"}, "dateModified": "2026-12-07",
   "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".mx-h1", ".mx-lede", ".mx-speak"]}},
  {"@type": "BreadcrumbList", "@id": SITE + PATH + "#breadcrumb", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Loan options", "item": SITE + "/loanoptions"},
    {"@type": "ListItem", "position": 3, "name": "Physician loans", "item": SITE + PATH}]},
  faq_schema([(q, plain(a)) for q, a in FAQS]),
]

out = wrap('mx-physician-us', body, script, jsonld(graph), 'PHYSICIAN LOANS PAGE (' + PATH + ')')
open('/home/claude/build/out/moxie-physician-loans-embed.html', 'w', encoding='utf-8').write(out)
print('physician-us ok', len(out) // 1024, 'KB | title', len(TITLE), '| desc', len(DESC))
