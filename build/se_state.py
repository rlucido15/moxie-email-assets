"""Self-employed mortgage pages by state: /self-employed-loans-hawaii, -maryland, -arizona.

Same design system as local.py. No doc loans aren't offered in Maryland, so that page shows the
self-employed calculator in its place and has an FAQ saying so.
usage: python3 se_state.py   (writes out/moxie-se-<state>-embed.html)
"""
import re, html
from common import *
from phys_shared import EXTRA_CSS
from ss_style import SS_CSS, SS_JS
from local import LOC_CSS, SE_OPTS, SE_NODOC, SE_CALC, PIN, TIP_IC, plain, tie, money, BASE_LIM, DATE

REVIEW = ("Reviewed by Robert Lucido Jr., Founder, NMLS #2549484. Scotsman Guide Top Originator and 40 Under 40 "
          "Top Emerging Star. Updated December&nbsp;2026.")
PERSON = {"@type": "Person", "name": "Robert Lucido Jr.", "jobTitle": "Founder & Managing Director", "worksFor": {"@id": SITE + "/#org"},
          "identifier": "NMLS #2549484", "award": ["Scotsman Guide Top Originator", "Scotsman Guide 40 Under 40 Top Emerging Stars (2026)"]}

S = [
 dict(st="HI", slug="self-employed-loans-hawaii", short="hi", name="Hawaii", es="Hawái", hi=True,
  title="Hawaii Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in Hawaii? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. Every island. 808.818.5618.",
  lede="Own a business, work 1099 or run a vacation rental? Qualify on Oahu, Maui, Kauai or the Big Island with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Business owners", "Realtors and agents", "Contractors and builders", "Tourism and hospitality", "Vacation rental hosts", "1099 and gig workers"],
  markets=[("Oahu", "/oahu-mortgage"), ("Maui", "/maui-mortgage"), ("Kauai", "/kauai-mortgage"), ("Big Island", "/big-island-mortgage"), ("All of Hawaii", "/hawaii-mortgage")],
  extra=[("Do bank statement loans work for Hawaii condos and leasehold homes?",
          "<p>Often, yes. Many self-employed programs finance condos, including some <a href=\"/nonwarrantable\">non-warrantable condos</a>, and leasehold homes when the lease runs long enough past the loan's term. Send us the listing and we'll match it to a program.</p>"),
         ("Can I use my vacation rental income to qualify?",
          "<p>If you're buying a rental, a <a href=\"/dscr\">DSCR loan</a> qualifies you on the property's rent instead of your income. Check the county's short-term rental rules first, since they vary by island.</p>")]),
 dict(st="MD", slug="self-employed-loans-maryland", short="md", name="Maryland", es="Maryland", hi=False,
  title="Maryland Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in Maryland? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. Baltimore to Howard County.",
  lede="Own a business, work 1099 or consult? Qualify in Bethesda, Annapolis, Howard County, Baltimore and across Maryland with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Small business owners", "Contractors and trades", "Consultants and contractors", "1099 healthcare workers", "Realtors and agents", "Rideshare and gig workers"],
  markets=[("Bethesda &amp; Chevy Chase", "/bethesda-chevy-chase-md-mortgage"), ("Potomac &amp; Rockville", "/potomac-rockville-md-mortgage"),
           ("Annapolis &amp; Severna Park", "/annapolis-severna-park-md-mortgage"), ("Columbia &amp; Clarksville", "/columbia-clarksville-md-mortgage"),
           ("Ellicott City", "/ellicott-city-md-mortgage"), ("Towson &amp; Lutherville", "/towson-lutherville-md-mortgage"), ("Frederick", "/frederick-md-mortgage"),
           ("Baltimore", "/baltimore-md-mortgage"), ("Eldersburg", "/eldersburg-md-mortgage"), ("All of Maryland", "/maryland-mortgage")],
  extra=[("Are no doc loans available in Maryland?",
          "<p>No. No doc programs aren't offered in Maryland, but bank statement, 1099, P&amp;L, asset-based and DSCR loans are, and they don't need tax returns either.</p>"),
         ("Do first-time buyer tax breaks apply if I'm self-employed?",
          "<p>Yes. How you earn your income doesn't change Maryland's first-time buyer transfer tax break: if you've never owned a home in Maryland, the state transfer tax drops to 0.25% and the seller pays it.</p>")]),
 dict(st="AZ", slug="self-employed-loans-arizona", short="az", name="Arizona", es="Arizona", hi=False,
  title="Arizona Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in Arizona? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. From our Mesa headquarters.",
  lede="Own a business, work 1099 or build homes? Qualify in Phoenix, Mesa, Tucson and across Arizona with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Contractors and builders", "Realtors and agents", "Small business owners", "Solar and trades", "Rideshare and gig workers", "Investors"],
  markets=[("Mesa", "/mesa-az-mortgage"), ("Phoenix", "/phoenix-az-mortgage"), ("Tucson", "/tucson-az-mortgage"), ("All of Arizona", "/arizona-mortgage")],
  extra=[("Can my spouse's W-2 income help me qualify?",
          "<p>On many programs, yes. A co-borrower can qualify with pay stubs and W-2s while you qualify on bank statements. Arizona is a community property state, so your spouse may need to sign some documents even if they're not on the loan.</p>"),
         ("Can I use a bank statement loan for a new build in Arizona?",
          "<p>Yes, for a home that's finished at closing, including new construction from a builder. Compare the builder's incentives with our quote before you commit to their lender.</p>")]),
 dict(st="MN", slug="self-employed-loans-minnesota", short="mn", name="Minnesota", es="Minnesota", hi=False,
  title="Minnesota Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in Minnesota? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. Across the Twin Cities.",
  lede="Own a business, work 1099 or consult? Qualify in Minneapolis, St. Paul and across the Twin Cities with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Small business owners", "Contractors and trades", "Consultants and IT", "Realtors and agents", "1099 healthcare workers", "Rideshare and gig workers"],
  markets=[("Minneapolis", "/minneapolis-mn-mortgage"), ("St. Paul", "/st-paul-mn-mortgage"), ("Lakeville", "/lakeville-mn-mortgage"), ("Shakopee", "/shakopee-mn-mortgage"), ("Blaine", "/blaine-mn-mortgage"), ("All of Minnesota", "/minnesota-mortgage")],
  extra=[("Can I use Minnesota Housing down payment help with a bank statement loan?",
          "<p>Usually not. Minnesota Housing's Start Up and Step Up programs pair with conventional and government loans that use standard income documents. If your tax returns show enough income, they may fit; if not, a bank statement loan with a larger down payment is the usual path. We'll compare both.</p>"),
         ("Does being self-employed change Minnesota's mortgage registry tax?",
          "<p>No. Buyers pay the 0.23% mortgage registry tax on the loan amount (0.24% in Hennepin and Ramsey counties) no matter how they qualify.</p>")]),
 dict(st="OH", slug="self-employed-loans-ohio", short="oh", name="Ohio", es="Ohio", hi=False,
  title="Ohio Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in Ohio? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. From Youngstown to Cincinnati.",
  lede="Own a business, work 1099 or run a trade? Qualify in Youngstown and across Ohio with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Small business owners", "Contractors and trades", "Truckers and owner-operators", "Realtors and agents", "1099 healthcare workers", "Investors"],
  markets=[("Youngstown", "/youngstown-oh-mortgage"), ("All of Ohio", "/ohio-mortgage")],
  extra=[("Can I use OHFA down payment help with a bank statement loan?",
          "<p>Usually not. OHFA's programs pair with conventional, FHA, VA and USDA loans that use standard income documents. If your tax returns show enough income, they may fit; if not, a bank statement loan with a larger down payment is the usual path.</p>"),
         ("Can I finance a rental in Ohio without tax returns?",
          "<p>Yes. A <a href=\"/dscr\">DSCR loan</a> qualifies you on the property's rent instead of your income, and works for single-family and 2–4 unit rentals.</p>")]),
 dict(st="CA", slug="self-employed-loans-california", short="ca", name="California", es="California", hi=False,
  title="California Self-Employed Mortgage Loans: No Tax Returns | Moxie",
  desc="Self-employed in California? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. Jumbo sizes available.",
  lede="Founder, consultant or 1099 contractor? Qualify in Silicon Valley and across California with bank statements, 1099s, a P&L or your assets instead of tax returns.",
  who=["Startup founders", "1099 tech contractors", "Consultants", "Small business owners", "Realtors and agents", "Investors"],
  markets=[("Silicon Valley", "/silicon-valley-mortgage"), ("San Jose", "/san-jose-mortgage"), ("Palo Alto &amp; Menlo Park", "/palo-alto-menlo-park-mortgage"),
           ("Mountain View &amp; Sunnyvale", "/mountain-view-sunnyvale-mortgage"), ("Cupertino &amp; Santa Clara", "/cupertino-santa-clara-mortgage")],
  extra=[("Can I get a jumbo-size loan without tax returns in California?",
          "<p>Often, yes. Many bank statement and asset-based programs lend well above the $1,283,100 high-balance limit that applies in Santa Clara and San Mateo counties. Larger loans usually need a bigger down payment and more reserves.</p>"),
         ("I'm a founder paid mostly in equity. Can I qualify?",
          "<p>Possibly. If your company is private, its stock usually can't count as income. An asset-based loan can qualify you on your savings and investment accounts instead, and a bank statement loan can work if you take regular draws from your business.</p>")]),
]

exec(open('/home/claude/build/nat_se.py', encoding='utf-8').read())
exec(open('/home/claude/build/top_se.py', encoding='utf-8').read())

COMMON_FAQ = lambda n: [
 (f"Can I get a mortgage in {n} if I'm self-employed?",
  f"<p>Yes. Self-employed buyers in {n} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Traditional loans work too if your tax returns show enough income.</p>"),
 ("How do lenders calculate income on a bank statement loan?",
  "<p>They add up your deposits over 12 or 24 months, take out transfers and one-time deposits, and apply an expense factor for business accounts. The result is your monthly income. Try our <a href=\"/self-employed-calculator\">self-employed calculator</a> for an estimate.</p>"),
 ("Can I use personal or business bank statements?",
  "<p>Either. Personal statements usually count all regular deposits, while business statements have an expense factor applied. We'll run both to see which gives you more qualifying income.</p>"),
 ("How long do I need to be self-employed?",
  "<p>Most programs look for two years in business. Some accept one year if you worked in the same line of work before.</p>"),
 ("Are rates higher on self-employed loans?",
  "<p>Usually somewhat higher than a conventional loan, and down payments often start around 10%, depending on the program and your credit. Many borrowers refinance into a conventional loan later, once their tax returns show their income.</p>"),
]

SE_CSS = """
.mxp .se-quick{background:#fff;border:1px solid #E1EAF0;border-left:5px solid #1C97AE;border-radius:18px;padding:24px 26px;box-shadow:0 8px 24px rgba(14,42,71,.06);max-width:900px}
.mxp .se-quick h2{font-size:22px !important;margin:0 0 8px !important}
.mxp .se-quick p{margin:0 !important;font-size:17px;line-height:1.6}
.mxp .se-cmp{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px;background:#fff;border:1px solid #E1EAF0;border-radius:18px;overflow:hidden;font-size:16px}
.mxp .se-cmp th,.mxp .se-cmp td{padding:14px 18px;text-align:left;vertical-align:top;border-top:1px solid #E1EAF0}
.mxp .se-cmp thead th{border-top:0;background:#F2F7FA;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:#4A5868}
.mxp .se-cmp tbody th{font-weight:800;color:#0E2A47;width:22%}
.mxp .se-cmp td.se-us{background:#F2FAFC;color:#0E2A47;font-weight:600}
.mxp .se-mk{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px;margin-top:24px}
.mxp .se-mk a{display:block;text-decoration:none !important;color:#0E2A47 !important;background:#fff;border:1px solid #E1EAF0;border-radius:16px;padding:18px 20px;font-weight:800;box-shadow:0 6px 18px rgba(14,42,71,.05)}
.mxp .se-mk a span{display:block;font-weight:600;font-size:14px;color:#127C8F;margin-top:4px}
.mxp .se-mk a:hover{border-color:#1C97AE}
"""

def build(m):
    page, root = m['slug'], 'mx-se-' + m['short']
    path = '/' + page
    tel, ph = (HI_TEL, HI_PHONE) if m['hi'] else (PHONE_TEL, PHONE)
    n = m['name']
    cta = lambda pos, text, cls='mx-btn mx-btn-p': f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={page}_{pos}">{text}</a>'
    call = lambda pos, cls='mx-btn mx-btn-o', pre='Call ': f'<a class="{cls}" data-call="{pos}" href="tel:{tel}">{pre}{ph}</a>'
    _nd = SE_NODOC if m['st'] not in ('TX', 'CO', 'CT') else ("No doc loans", f"No income documents. {n} adds some state-specific rules, which we'll walk you through.", "/no-doc-loans")
    opts = SE_OPTS + [SE_CALC if m['st'] in ('MD', 'MN', 'OH', 'CA', 'WA', 'PA') else _nd]
    glance = [("Tax returns", "Not required"), ("Bank statements", "12 or 24 months"), ("Time in business", "Usually 2 years"), ("Call us", ph)]
    glance_html = ''.join(f'<div><dt>{a}</dt><dd>{f"<a data-call=\"card\" href=\"tel:{tel}\">{b}</a>" if b == ph else b}</dd></div>' for a, b in glance)
    faqs = COMMON_FAQ(n)[:1] + m['extra'] + COMMON_FAQ(n)[1:]
    markets = ''.join(f'<a href="{u}">{x}<span>Local loan guide →</span></a>' for x, u in m['markets'])
    quick = (f"Yes. In {n}, self-employed borrowers can qualify for a mortgage without tax returns by using 12 or 24 months of bank statements, "
             "1099 forms, a CPA-prepared profit and loss statement or their assets. Moxie is a wholesale lender, so we compare these programs across many lenders for you.")
    rows = [("Income proof", "Two years of personal and business tax returns", "12 or 24 months of bank statements, 1099s or a P&amp;L"),
            ("Income used", "What's left after write-offs", "Your deposits, minus a business expense factor"),
            ("Best for", "Steady income that shows on your returns", "Strong cash flow and big write-offs"),
            ("Down payment", "As little as 3% to 5%", "Often around 10% or more, by program")]
    table = ('<div class="mx-tbl-box" style="overflow-x: auto"><table class="se-cmp"><thead><tr><th scope="col"><span style="position: absolute; left: -9999px">Feature</span></th>'
             '<th scope="col">Traditional loan</th><th scope="col">Bank statement loan</th></tr></thead><tbody>' +
             ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="se-us">{c}</td></tr>' for a, b, c in rows) + '</tbody></table></div>')
    src_note = f' No doc loans are not offered in {n}.' if m['st'] in ('MD', 'WA', 'PA') else (f' No doc loans in {n} carry extra state-specific rules.' if m['st'] in ('TX', 'CO', 'CT') else '')
    body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{LOC_CSS.strip()}{SE_CSS.strip()}</style>
<section class="ss-hero" aria-labelledby="se-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow">Self-employed home loans · {n}</p>
      <h1 id="se-h1" class="ss-h1 lc-h1" data-es="Préstamos hipotecarios para independientes en&nbsp;<span class=&quot;ss-grad&quot;>{m['es']}</span>">Self-employed mortgage loans in&nbsp;<span class="ss-grad">{n}</span></h1>
      <p class="ss-lede">{m['lede']}</p>
      <div class="mx-btns">{cta('hero', 'See if you qualify')}{call('hero', 'mx-btn mx-btn-w')}</div>
      <p class="ss-trust"><span>No tax returns needed</span><span>Bank statement loans</span><span>1099 and P&amp;L loans</span></p>
    </div>
    <div class="ss-stage">
      <div class="ss-card lc-card"><small>At a glance</small><div class="lc-pin"><i>{PIN}</i><span>{n}</span></div>
        <dl class="lc-dl">{glance_html}</dl>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="se-quick" style="padding-top:48px;padding-bottom:48px">
  <div class="mx-wrap" style="display:block">
    <div class="se-quick"><h2 id="se-quick" class="mx-h2">Can you get a mortgage in {n} if you're self-employed?</h2><p class="se-speak">{quick}</p></div>
  </div>
</section>

<section id="lc-se" class="mx-sec lc-se" aria-labelledby="lc-se-h">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Loan options</p>
    <h2 id="lc-se-h" class="mx-h2">Ways to qualify without tax&nbsp;returns</h2>
    <p class="lc-se-lede">Pick the one that shows your income best. We'll run more than one and compare them across lenders.</p>
    <div class="lc-who"><b>Who we help</b>{''.join(f'<span>{w}</span>' for w in m['who'])}</div>
    <div class="lc-seg ss-rv">{''.join(f'<a href="{u}"><h3>{h}</h3><p>{p}</p><span>Learn more →</span></a>' for h, p, u in opts)}</div>
    <div class="mx-btns">{cta('se', 'See if you qualify')}<a class="mx-btn mx-btn-w" data-cta="se_calc" href="/self-employed-calculator">Self-employed calculator</a></div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="se-cmp">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Compare</p>
    <h2 id="se-cmp" class="mx-h2">Traditional loan vs. bank statement loan</h2>
    {table}
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="se-how">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="se-how" class="mx-h2">From bank statements to keys</h2>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><span class="ss-num">01</span><h3>Send your statements</h3><p>Share 12 or 24 months of bank statements, your 1099s or a P&amp;L. Call us at {ph} or apply online.</p></article>
      <article class="mx-card"><span class="ss-num">02</span><h3>We calculate your income</h3><p>We figure your qualifying income each way and show you which program gives you the most buying power.</p></article>
      <article class="mx-card"><span class="ss-num">03</span><h3>Compare and close</h3><p>We price your loan across wholesale lenders, then keep you and your agent updated through closing.</p></article>
    </div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="se-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="se-faq" class="mx-h2">Self-employed mortgage&nbsp;questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
      <p class="lc-rev">{REVIEW}</p>
    </div>
    {faq_details(faqs)}
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="se-mk">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Local guides</p>
    <h2 id="se-mk" class="mx-h2">Buying somewhere specific in&nbsp;{n}?</h2>
    <div class="se-mk">{markets}<a href="/nonqm">All self-employed loans<span>Nationwide →</span></a></div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="se-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="se-cta" class="mx-h2" style="color:#fff">Self-employed and ready to buy in&nbsp;{n}?</h2>
        <p>See how much you qualify for without tax returns.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'See if you qualify')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>Program availability, down payment, credit and reserve requirements vary by lender and can change.{src_note} This is not a commitment to lend; all loans are subject to credit approval.</p>
      <p>Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.</p>
    </div>
  </div>
</section>
"""
    body = re.sub(r'<(h1|h2|h3)([^>]*)>(.*?)</\1>', tie, body, flags=re.S)
    script = f"""
root.classList.add('ss-js');
var PAGE = '{page}';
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
      {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": m['title'], "description": m['desc'],
       "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
       "about": {"@id": SITE + path + "#service"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + path + "#breadcrumb"}, "dateModified": DATE,
       "lastReviewed": DATE, "reviewedBy": PERSON,
       "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".se-speak"]}},
      {"@type": "Service", "@id": SITE + path + "#service", "serviceType": "Self-employed mortgage loans", "name": f"Self-employed mortgage loans in {n}",
       "description": f"Bank statement, 1099, P&L, asset-based and DSCR loans for self-employed borrowers in {n}.",
       "provider": {"@id": SITE + "/#org"}, "url": SITE + path, "telephone": "+1-" + ph.replace('.', '-'),
       "audience": {"@type": "Audience", "audienceType": "Self-employed borrowers"}, "areaServed": {"@type": "State", "name": n},
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Self-employed loan programs",
                           "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": plain(h), "url": SITE + u}} for h, p, u in opts if u != '/self-employed-calculator']}},
      {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Self-employed loans", "item": SITE + "/nonqm"},
        {"@type": "ListItem", "position": 3, "name": n, "item": SITE + path}]},
      faq_schema([(q, plain(a)) for q, a in faqs])]
    out = wrap(root, body, script, jsonld(graph), f'SELF-EMPLOYED LOANS · {n.upper()} ({path})')
    out = out.replace(f'<div class="mxp" id="{root}">', f'<div class="mxp ss-js" id="{root}">', 1)
    fn = f'/home/claude/build/out/moxie-se-{m["short"]}-embed.html'
    open(fn, 'w', encoding='utf-8').write(out)
    print(f'{page:30} {root:10} {len(out)//1024:3} KB | title {len(m["title"])} | desc {len(m["desc"])}')

if __name__ == '__main__':
    for m in S: build(m)
