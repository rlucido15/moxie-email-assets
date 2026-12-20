"""Home loans for tech employees: /tech-employee-mortgage (RSUs, bonuses, stock, H-1B, jumbo, asset-based).
Same design system as local.py / se_state.py.  usage: python3 tech.py  (writes out/moxie-tech-embed.html)
Facts (checked Dec 20, 2026): Fannie Mae B3-3.3-07 and Freddie Mac 5303 RSU rules (vested + distributed; time-based 12 mo
history, performance-based 24 mo, Freddie allows 12-24 with positive factors; 3-year continuance; Freddie uses the 200-day
simple moving average and requires publicly traded stock; sign-on RSUs don't count). Fannie B3-3.4-06: stock options and
non-vested restricted stock are ineligible assets. Non-permanent residents legally present: same terms (Fannie B2-2-02,
Freddie 5103.2). 2027 high-balance limit $1,283,100 in Santa Clara and San Mateo counties.
"""
import re
from common import *
from phys_shared import EXTRA_CSS
from ss_style import SS_CSS, SS_JS
from local import LOC_CSS, TECH_CARDS, TECH_CSS, PIN, plain, tie, DATE
from se_state import SE_CSS, REVIEW, PERSON

PAGE, ROOT = 'tech-employee-mortgage', 'mx-tech'
PATH = '/' + PAGE
TITLE = "Mortgages for Tech Employees: Qualify With RSUs | Moxie"
DESC = "Home loans for tech employees: qualify with vested RSUs, bonuses and stock. H-1B buyers welcome. Jumbo and asset-based options in 51 states and territories."

FAQS = [
 ("Can I use RSUs to qualify for a mortgage?",
  "<p>Yes, in many cases. Vested RSUs in a publicly traded company can count as income when you have about 12 months of history at your current employer "
  "(24 months for performance-based awards) and your vesting schedule shows they'll continue for at least three more years.</p>"),
 ("How do lenders calculate RSU income?",
  "<p>They add up the shares that vested and were paid to you over the past 12 or 24 months, multiply by an average stock price (Freddie Mac uses the 200-day "
  "average), and divide by the number of months. A stock that's falling can lower the amount they'll use.</p>"),
 ("Do unvested RSUs or stock options count?",
  "<p>No. Only shares that have vested and been paid to you count. Unvested RSUs, unexercised stock options and RSUs granted as a sign-on bonus aren't counted as income.</p>"),
 ("Does stock in a private company count?",
  "<p>Usually not as income, because there's no public price to average. Once shares are sold or the company goes public, the money can help with your down payment, reserves or an asset-based loan.</p>"),
 ("Can I get a mortgage on an H-1B visa?",
  "<p>Yes. Fannie Mae and Freddie Mac lend to non-permanent residents who are legally in the U.S. on the same terms as citizens. You'll need a Social Security number "
  "and proof of your current status, such as your visa or employment authorization. Jumbo and non-QM lenders set their own rules.</p>"),
 ("Can I buy a home before I start a new tech job?",
  "<p>Often, yes. Many programs let you close on a signed offer letter if you start soon after closing, usually with some savings set aside. RSUs from the new job won't count until you have a history with them.</p>"),
 ("Should I sell stock for my down payment?",
  "<p>That's a tax and investment decision, so talk with your tax advisor. For the loan, sold shares just need a paper trail from your brokerage to your bank. Some buyers keep their stock and use it as reserves instead.</p>"),
 ("Can a bonus count as income?",
  "<p>Usually, once you've received it for about two years. Lenders average it, and look at whether it's stable or growing. A shorter history can work with a strong file.</p>"),
]

DONT = [("Unvested shares", "RSUs that haven't vested yet, no matter how close the date."),
        ("Sign-on RSUs", "Stock granted as a one-time signing bonus, even if it vests over time."),
        ("Stock options", "Unexercised options, including ISOs and NSOs."),
        ("Private-company stock", "Pre-IPO equity, since there's no public price to average.")]

STEPS_ROWS = [("History at your current employer", "12 months", "24 months, or 12 with a strong file"),
              ("Vesting left on your schedule", "At least 3 years", "At least 3 years"),
              ("Company stock", "Publicly traded", "Publicly traded"),
              ("Price used", "An average price, not today's", "An average price, not today's")]

def build():
    tel, ph = PHONE_TEL, PHONE
    cta = lambda pos, text, cls='mx-btn mx-btn-p': f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={PAGE}_{pos}">{text}</a>'
    call = lambda pos, cls='mx-btn mx-btn-o', pre='Call ': f'<a class="{cls}" data-call="{pos}" href="tel:{tel}">{pre}{ph}</a>'
    glance = [("Time-based RSU history", "12 months"), ("Performance-based history", "24 months"), ("Vesting left", "3+ years"), ("Call us", ph)]
    glance_html = ''.join(f'<div><dt>{a}</dt><dd>{f"<a data-call=\"card\" href=\"tel:{tel}\">{b}</a>" if b == ph else b}</dd></div>' for a, b in glance)
    quick = ("Yes. Vested RSUs in a publicly traded company can count as income once you have about 12 months of history at your current employer "
             "and at least three more years of vesting. Moxie is a wholesale lender, so we compare how conventional, jumbo and non-QM lenders count your pay.")
    table = ('<div class="mx-tbl-box" style="overflow-x: auto"><table class="se-cmp"><thead><tr><th scope="col"><span style="position: absolute; left: -9999px">Requirement</span></th>'
             '<th scope="col">Time-based RSUs</th><th scope="col">Performance-based RSUs</th></tr></thead><tbody>' +
             ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in STEPS_ROWS) + '</tbody></table></div>')
    markets = ''.join(f'<a href="{u}">{x}<span>{s}</span></a>' for x, u, s in [
        ("Silicon Valley", "/silicon-valley-mortgage", "Local loan guide →"), ("San Jose", "/san-jose-mortgage", "Local loan guide →"),
        ("Palo Alto &amp; Menlo Park", "/palo-alto-menlo-park-mortgage", "Local loan guide →"), ("Mountain View &amp; Sunnyvale", "/mountain-view-sunnyvale-mortgage", "Local loan guide →"),
        ("Cupertino &amp; Santa Clara", "/cupertino-santa-clara-mortgage", "Local loan guide →"), ("Self-employed in California", "/self-employed-loans-california", "No tax returns →")])
    body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{LOC_CSS.strip()}{SE_CSS.strip()}{TECH_CSS}
.mxp .tc-ex{{background:#fff;border:1px solid #E1EAF0;border-radius:18px;padding:24px 26px;margin-top:22px;box-shadow:0 8px 24px rgba(14,42,71,.06);max-width:900px}}
.mxp .tc-ex h3{{margin:0 0 8px !important;font-size:20px}}.mxp .tc-ex p{{margin:0 !important;font-size:17px;line-height:1.6}}
.mxp .tc-ex b{{color:#127C8F}}</style>
<section class="ss-hero" aria-labelledby="tc-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow">Home loans for tech employees</p>
      <h1 id="tc-h1" class="ss-h1 lc-h1" data-es="Préstamos hipotecarios que cuentan tus&nbsp;<span class=&quot;ss-grad&quot;>RSU</span>">Home loans that count your&nbsp;<span class="ss-grad">RSUs</span></h1>
      <p class="ss-lede">Your base salary is only part of your pay. We work with lenders that count vested RSUs, bonuses and stock, and we shop jumbo and non-QM lenders when a standard loan doesn't fit.</p>
      <div class="mx-btns">{cta('hero', 'Get pre-approved')}{call('hero', 'mx-btn mx-btn-w')}</div>
      <p class="ss-trust"><span>RSUs and bonuses</span><span>H-1B buyers welcome</span><span>Jumbo loans</span></p>
    </div>
    <div class="ss-stage">
      <div class="ss-card lc-card"><small>RSU rules at a glance</small><div class="lc-pin"><i>{PIN}</i><span>51 states and territories</span></div>
        <dl class="lc-dl">{glance_html}</dl>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="tc-quick" style="padding-top:48px;padding-bottom:48px">
  <div class="mx-wrap" style="display:block">
    <div class="se-quick"><h2 id="tc-quick" class="mx-h2">Can you use RSUs to qualify for a mortgage?</h2><p class="se-speak">{quick}</p></div>
  </div>
</section>

<section id="lc-tech" class="mx-sec" aria-labelledby="lc-tech-h">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Tech compensation</p>
    <h2 id="lc-tech-h" class="mx-h2">How lenders count tech&nbsp;pay</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:780px">Each part of your compensation has its own rules. We'll look at all of it and build the strongest case for the loan you want.</p>
    <div class="lc-tech ss-rv">{''.join(f'<div class="mx-card"><h3>{h}</h3><p>{p}</p></div>' for h, p in TECH_CARDS)}</div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="tc-calc">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">The math</p>
    <h2 id="tc-calc" class="mx-h2">How RSU income is calculated</h2>
    {table}
    <div class="tc-ex"><h3>Example</h3><p>Say 800 shares vested and were paid to you over the last 24 months, and the stock's average price is $150. That's <b>$120,000</b> over 24 months, or <b>$5,000 a month</b> of qualifying income on top of your salary.</p></div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="tc-dont">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">What doesn't count</p>
    <h2 id="tc-dont" class="mx-h2">Equity lenders won't count as&nbsp;income</h2>
    <div class="lc-loans ss-rv">{''.join(f'<div class="mx-card"><h3>{h}</h3><p>{p}</p></div>' for h, p in DONT)}</div>
    <p class="mx-muted" style="margin-top:18px !important;max-width:780px">Stock you can't count as income may still help. Once you sell it, the money can go toward your down payment and reserves, or qualify you through an <a href="/nonqm">asset-based loan</a>.</p>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="tc-how">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="tc-how" class="mx-h2">From offer letter to keys</h2>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><span class="ss-num">01</span><h3>Send your pay details</h3><p>Pay stubs, W-2s, your vesting schedule and RSU statements. Call us at {ph} or apply online.</p></article>
      <article class="mx-card"><span class="ss-num">02</span><h3>We count every dollar we can</h3><p>We calculate your salary, bonus and RSU income and show you which loan gives you the most buying power.</p></article>
      <article class="mx-card"><span class="ss-num">03</span><h3>Compare and close</h3><p>We price your loan across wholesale lenders, then keep you and your agent updated through closing.</p></article>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="tc-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="tc-faq" class="mx-h2">Tech pay mortgage&nbsp;questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
      <p class="lc-rev">{REVIEW}</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="tc-mk">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Local guides</p>
    <h2 id="tc-mk" class="mx-h2">Buying in Silicon Valley?</h2>
    <div class="se-mk">{markets}</div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="tc-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="tc-cta" class="mx-h2" style="color:#fff">See what your full pay can&nbsp;buy</h2>
        <p>Get pre-approved with your salary, bonus and RSUs counted.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>RSU, bonus and visa rules summarized from the Fannie Mae Selling Guide and Freddie Mac Seller/Servicer Guide; jumbo and non-QM lenders set their own rules. Program availability, down payment, credit and reserve requirements vary by lender and can change. This is not tax advice or a commitment to lend; all loans are subject to credit approval.</p>
      <p>Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.</p>
    </div>
  </div>
</section>
"""
    body = re.sub(r'<(h1|h2|h3)([^>]*)>(.*?)</\1>', tie, body, flags=re.S)
    script = f"""
root.classList.add('ss-js');
var PAGE = '{PAGE}';
root.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a'); if (!a || !root.contains(a)) return;
  if (a.hasAttribute('data-cta')) MX.track('cta_click', {{ page: PAGE, position: a.getAttribute('data-cta'), cta: a.textContent.trim() }});
  else if (a.hasAttribute('data-call')) MX.track('call_click', {{ page: PAGE, position: a.getAttribute('data-call'), phone: a.getAttribute('href').replace('tel:', '') }});
}});
root.querySelectorAll('.mx-faq details').forEach(function (d) {{
  d.addEventListener('toggle', function () {{ if (d.open) MX.track('faq_open', {{ page: PAGE, question: d.querySelector('h3').textContent }}); }});
}});
{SS_JS.strip()}
"""
    graph = [ORG,
      {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
       "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
       "about": {"@id": SITE + PATH + "#service"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + PATH + "#breadcrumb"}, "dateModified": DATE,
       "lastReviewed": DATE, "reviewedBy": PERSON,
       "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".se-speak"]}},
      {"@type": "Service", "@id": SITE + PATH + "#service", "serviceType": "Mortgage loans for tech employees", "name": "Home loans for tech employees",
       "description": "Mortgages that count vested RSUs, bonuses and stock, including jumbo, asset-based and loans for H-1B visa holders.",
       "provider": {"@id": SITE + "/#org"}, "url": SITE + PATH, "telephone": "+1-" + ph.replace('.', '-'),
       "audience": {"@type": "Audience", "audienceType": "Technology employees"}, "areaServed": {"@type": "Country", "name": "United States"}},
      {"@type": "BreadcrumbList", "@id": SITE + PATH + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Loan options", "item": SITE + "/loanoptions"},
        {"@type": "ListItem", "position": 3, "name": "Tech employees", "item": SITE + PATH}]},
      faq_schema([(q, plain(a)) for q, a in FAQS])]
    out = wrap(ROOT, body, script, jsonld(graph), f'TECH EMPLOYEE MORTGAGES ({PATH})')
    out = out.replace(f'<div class="mxp" id="{ROOT}">', f'<div class="mxp ss-js" id="{ROOT}">', 1)
    fn = '/home/claude/build/out/moxie-tech-embed.html'
    open(fn, 'w', encoding='utf-8').write(out)
    print(f'{PAGE:30} {ROOT:10} {len(out)//1024:3} KB | title {len(TITLE)} | desc {len(DESC)}')

if __name__ == '__main__':
    build()
