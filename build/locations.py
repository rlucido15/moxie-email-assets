"""/locations hub: where Moxie lends (51 states and territories) + featured local guides.
States from the About page map (Dec 2026): every state except New York and Massachusetts.
usage: python3 locations.py -> out/moxie-locations-embed.html
"""
import re
from common import *
from phys_shared import EXTRA_CSS
from ss_style import SS_CSS, SS_JS
from local import LOC_CSS, PIN, plain, tie, DATE

PAGE, ROOT, PATH = 'locations', 'mx-locations', '/locations'
TITLE = "Where We Lend: 51 States & Territories | Moxie Mortgage"
DESC = "Moxie Mortgage lends in 51 states and territories from our Mesa, AZ headquarters, with local loan guides for 19 states and Washington, D.C."
STATES = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii",
          "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Michigan", "Minnesota",
          "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico", "North Carolina",
          "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota", "Tennessee",
          "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"]
assert len(STATES) == 48
LINKED = {"Hawaii": "/hawaii-mortgage", "Arizona": "/arizona-mortgage", "Maryland": "/maryland-mortgage", "Minnesota": "/minnesota-mortgage", "Ohio": "/ohio-mortgage", "California": "/silicon-valley-mortgage",
          "Florida": "/florida-mortgage", "Texas": "/texas-mortgage", "Washington": "/washington-mortgage", "Virginia": "/virginia-mortgage",
          "North Carolina": "/north-carolina-mortgage", "Colorado": "/colorado-mortgage", "Tennessee": "/tennessee-mortgage", "Utah": "/utah-mortgage",
          "New Jersey": "/new-jersey-mortgage", "Pennsylvania": "/pennsylvania-mortgage", "Georgia": "/georgia-mortgage", "Connecticut": "/connecticut-mortgage", "Montana": "/montana-mortgage"}
GROUPS = [
 ("Hawaii", "/hawaii-mortgage", "Every island, with a Hawaii loan team at 808.818.5618.",
  [("Oahu", "/oahu-mortgage"), ("Honolulu", "/honolulu-mortgage"), ("Kailua and Kaneohe", "/kailua-kaneohe-mortgage"), ("Hawaii Kai", "/hawaii-kai-mortgage"), ("Maui", "/maui-mortgage"), ("Big Island", "/big-island-mortgage"), ("Kauai", "/kauai-mortgage"),
   ("Self-employed loans in Hawaii", "/self-employed-loans-hawaii")]),
 ("Arizona", "/arizona-mortgage", "Our headquarters is in Mesa, so Arizona is home.",
  [("Mesa", "/mesa-az-mortgage"), ("Phoenix and Maricopa County", "/phoenix-az-mortgage"), ("Tucson and Pima County", "/tucson-az-mortgage"), ("Scottsdale and Paradise Valley", "/scottsdale-az-mortgage"),
   ("Self-employed loans in Arizona", "/self-employed-loans-arizona")]),
 ("California", "/silicon-valley-mortgage", "Silicon Valley, Orange County, San Diego and San Francisco.",
  [("San Jose", "/san-jose-mortgage"), ("Palo Alto and Menlo Park", "/palo-alto-menlo-park-mortgage"),
   ("Mountain View and Sunnyvale", "/mountain-view-sunnyvale-mortgage"), ("Cupertino and Santa Clara", "/cupertino-santa-clara-mortgage"),
   ("Orange County and Irvine", "/orange-county-irvine-mortgage"), ("San Diego", "/san-diego-mortgage"), ("San Francisco", "/san-francisco-mortgage"),
   ("Home loans for tech employees", "/tech-employee-mortgage"), ("Self-employed loans in California", "/self-employed-loans-california")]),
 ("Maryland", "/maryland-mortgage", "From Bethesda and Potomac to Annapolis and Baltimore.",
  [("Bethesda and Chevy Chase", "/bethesda-chevy-chase-md-mortgage"), ("Potomac and Rockville", "/potomac-rockville-md-mortgage"),
   ("Annapolis and Severna Park", "/annapolis-severna-park-md-mortgage"), ("Columbia and Clarksville", "/columbia-clarksville-md-mortgage"),
   ("Ellicott City", "/ellicott-city-md-mortgage"), ("Towson and Lutherville", "/towson-lutherville-md-mortgage"), ("Frederick", "/frederick-md-mortgage"),
   ("Baltimore", "/baltimore-md-mortgage"), ("Eldersburg", "/eldersburg-md-mortgage"), ("Self-employed loans in Maryland", "/self-employed-loans-maryland")]),
 ("Minnesota", "/minnesota-mortgage", "Across the Twin Cities metro.",
  [("Minneapolis and Hennepin County", "/minneapolis-mn-mortgage"), ("St. Paul and Ramsey County", "/st-paul-mn-mortgage"),
   ("Lakeville and Dakota County", "/lakeville-mn-mortgage"), ("Shakopee and Scott County", "/shakopee-mn-mortgage"),
   ("Blaine and Anoka County", "/blaine-mn-mortgage"), ("Edina and Wayzata", "/edina-wayzata-mn-mortgage"), ("Self-employed loans in Minnesota", "/self-employed-loans-minnesota")]),
 ("Ohio", "/ohio-mortgage", "From the Mahoning Valley across the state.",
  [("Youngstown and Mahoning County", "/youngstown-oh-mortgage"), ("Self-employed loans in Ohio", "/self-employed-loans-ohio")]),
 ("Florida", "/florida-mortgage", "From South Florida to Tampa Bay, Orlando, Naples and Jacksonville.",
  [("Miami", "/miami-mortgage"), ("Fort Lauderdale", "/fort-lauderdale-mortgage"), ("Boca Raton and Palm Beach", "/boca-raton-palm-beach-mortgage"),
   ("Tampa and St. Petersburg", "/tampa-st-petersburg-mortgage"), ("Orlando", "/orlando-mortgage"), ("Naples", "/naples-mortgage"), ("Jacksonville", "/jacksonville-mortgage"),
   ("Self-employed loans in Florida", "/self-employed-loans-florida")]),
 ("Texas", "/texas-mortgage", "From Austin tech to the Dallas suburbs and Houston.",
  [("Austin", "/austin-tx-mortgage"), ("Frisco and Plano", "/frisco-plano-tx-mortgage"), ("Houston", "/houston-tx-mortgage"),
   ("Self-employed loans in Texas", "/self-employed-loans-texas")]),
 ("Washington", "/washington-mortgage", "Seattle and the Eastside, with loans built for tech pay.",
  [("Seattle", "/seattle-wa-mortgage"), ("Bellevue and Redmond", "/bellevue-redmond-wa-mortgage"), ("Self-employed loans in Washington", "/self-employed-loans-washington")]),
 ("Virginia and D.C.", "/virginia-mortgage", "Northern Virginia and the District.",
  [("Arlington", "/arlington-va-mortgage"), ("McLean and Great Falls", "/mclean-va-mortgage"), ("Loudoun County", "/loudoun-county-va-mortgage"),
   ("Washington, D.C.", "/washington-dc-mortgage"), ("Self-employed loans in Virginia", "/self-employed-loans-virginia")]),
 ("North Carolina", "/north-carolina-mortgage", "The Research Triangle and beyond.",
  [("Raleigh-Durham and Cary", "/raleigh-durham-nc-mortgage"), ("Self-employed loans in North Carolina", "/self-employed-loans-north-carolina")]),
 ("Colorado", "/colorado-mortgage", "Denver, Boulder and the Front Range.",
  [("Denver and Boulder", "/denver-boulder-co-mortgage"), ("Self-employed loans in Colorado", "/self-employed-loans-colorado")]),
 ("Tennessee", "/tennessee-mortgage", "Nashville, Brentwood and Franklin.",
  [("Nashville and Brentwood", "/nashville-tn-mortgage"), ("Self-employed loans in Tennessee", "/self-employed-loans-tennessee")]),
 ("Utah", "/utah-mortgage", "Salt Lake City and the Silicon Slopes.",
  [("Salt Lake City and Lehi", "/salt-lake-lehi-ut-mortgage"), ("Self-employed loans in Utah", "/self-employed-loans-utah")]),
 ("New Jersey", "/new-jersey-mortgage", "Hudson County, Princeton and Bergen County.",
  [("Hoboken and Jersey City", "/hoboken-jersey-city-nj-mortgage"), ("Princeton", "/princeton-nj-mortgage"), ("Bergen County", "/bergen-county-nj-mortgage"),
   ("Self-employed loans in New Jersey", "/self-employed-loans-new-jersey")]),
 ("Pennsylvania", "/pennsylvania-mortgage", "Philadelphia, the Main Line and Pittsburgh.",
  [("Philadelphia", "/philadelphia-mortgage"), ("The Main Line", "/main-line-pa-mortgage"), ("Pittsburgh", "/pittsburgh-mortgage"),
   ("Self-employed loans in Pennsylvania", "/self-employed-loans-pennsylvania")]),
 ("Georgia", "/georgia-mortgage", "Atlanta, Buckhead and North Fulton.",
  [("Atlanta and Buckhead", "/atlanta-mortgage"), ("Alpharetta and Milton", "/alpharetta-milton-ga-mortgage"), ("Self-employed loans in Georgia", "/self-employed-loans-georgia")]),
 ("Connecticut", "/connecticut-mortgage", "Fairfield County to the Hartford suburbs.",
  [("Greenwich and Stamford", "/greenwich-stamford-ct-mortgage"), ("West Hartford", "/west-hartford-ct-mortgage"), ("Self-employed loans in Connecticut", "/self-employed-loans-connecticut")]),
 ("Montana", "/montana-mortgage", "Bozeman, Big Sky and the Flathead Valley.",
  [("Bozeman and Big Sky", "/bozeman-big-sky-mt-mortgage"), ("Whitefish and Kalispell", "/whitefish-kalispell-mt-mortgage"), ("Self-employed loans in Montana", "/self-employed-loans-montana")]),
 ("Doctor loans", "/doctor-loans", "0% down and no PMI near major medical centers.",
  [("Baltimore", "/doctor-loans-baltimore"), ("Bethesda", "/doctor-loans-bethesda"), ("Philadelphia", "/doctor-loans-philadelphia"), ("Pittsburgh", "/doctor-loans-pittsburgh"),
   ("New Brunswick", "/doctor-loans-new-brunswick"), ("New Haven", "/doctor-loans-new-haven"), ("Cleveland", "/doctor-loans-cleveland"), ("Columbus", "/doctor-loans-columbus"),
   ("Atlanta", "/doctor-loans-atlanta"), ("Durham and Chapel Hill", "/doctor-loans-durham-chapel-hill"), ("Miami", "/doctor-loans-miami"), ("Nashville", "/doctor-loans-nashville"),
   ("Houston", "/doctor-loans-houston"), ("Dallas", "/doctor-loans-dallas"), ("Rochester, Minnesota", "/doctor-loans-rochester-mn"), ("Denver", "/doctor-loans-denver"),
   ("Salt Lake City", "/doctor-loans-salt-lake-city"), ("Phoenix", "/doctor-loans-phoenix"), ("Seattle", "/doctor-loans-seattle"), ("Hawaii", "/doctor-loans-hawaii")]),
]
FAQS = [
 ("Where does Moxie Mortgage lend?",
  "<p>Moxie lends in 51 states and U.S. territories, including Puerto Rico. In New York, we offer business-purpose loans only for now, like DSCR loans for rentals. We're not licensed in Massachusetts yet.</p>"),
 ("Do I need to live near your office to work with you?",
  "<p>No. Our headquarters is in Mesa, Arizona, but most of our clients never visit an office. You can apply online, sign electronically and close with a local title or escrow company where you're buying.</p>"),
 ("Do you have local loan guides for my area?",
  "<p>We have guides for 19 states and Washington, D.C., including <a href=\"/florida-mortgage\">Florida</a>, <a href=\"/texas-mortgage\">Texas</a>, <a href=\"/silicon-valley-mortgage\">California</a>, <a href=\"/virginia-mortgage\">Virginia</a>, <a href=\"/maryland-mortgage\">Maryland</a> and <a href=\"/hawaii-mortgage\">Hawaii</a>, with more on the way. Wherever you are, we compare loan programs across wholesale lenders for you.</p>"),
 ("Can I get a self-employed loan in my state?",
  "<p>Bank statement, 1099, P&amp;L and DSCR loans are available in most of the places we lend. No doc loans aren't available in every state, including Maryland, Washington and D.C. See <a href=\"/nonqm\">self-employed loans</a> or call 480.660.2518.</p>"),
]

CSS = """
.mxp .lo-groups{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:28px}
.mxp .lo-g{background:#fff;border:1px solid #E1EAF0;border-radius:20px;padding:24px 24px 20px;box-shadow:0 8px 24px rgba(14,42,71,.06);min-width:0}
.mxp .lo-g h3{margin:0 0 6px !important;font-size:24px}
.mxp .lo-g h3 a{color:#0E2A47 !important;text-decoration:none !important}
.mxp .lo-g p{color:#5B7085;margin:0 0 14px !important}
.mxp .lo-g ul{list-style:none !important;margin:0 !important;padding:0 !important;display:flex;flex-direction:column;gap:2px}
.mxp .lo-g li{margin:0 !important;padding:0 !important}.mxp .lo-g li::before{content:none !important}
.mxp .lo-g li a{display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-top:1px solid #EEF3F6;color:#127C8F !important;font-weight:700;text-decoration:none !important}
.mxp .lo-g li a:hover{color:#0E2A47 !important}
@media (max-width:980px){.mxp .lo-groups{grid-template-columns:1fr}}
.mxp .lo-states{columns:4 180px;column-gap:24px;margin:26px 0 0 !important;padding:0 !important;list-style:none !important}
.mxp .lo-states li{break-inside:avoid;margin:0 !important;padding:6px 0 !important;border-bottom:1px solid #EEF3F6;font-weight:600;color:#0E2A47}
.mxp .lo-states li::before{content:none !important}
.mxp .lo-states a{color:#127C8F !important;text-decoration:none !important}
.mxp .lo-note{margin-top:18px !important;color:#5B7085}
"""

def build():
    tel, ph = PHONE_TEL, PHONE
    cta = lambda pos, text, cls='mx-btn mx-btn-p': f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={PAGE}_{pos}">{text}</a>'
    call = lambda pos, cls='mx-btn mx-btn-o', pre='Call ': f'<a class="{cls}" data-call="{pos}" href="tel:{tel}">{pre}{ph}</a>'
    glance = [("Headquarters", "Mesa, Arizona"), ("States and territories", "51"), ("Hawaii loan team", HI_PHONE), ("Call us", ph)]
    glance_html = ''.join(f'<div><dt>{a}</dt><dd>{f"<a data-call=\"card\" href=\"tel:{tel}\">{b}</a>" if b == ph else (f"<a href=\"tel:{HI_TEL}\">{b}</a>" if b == HI_PHONE else b)}</dd></div>' for a, b in glance)
    groups = ''.join(f'<div class="lo-g"><h3>{f"<a href=\"{u}\">{n}</a>" if u else n}</h3><p>{d}</p><ul>' + ''.join(f'<li><a href="{lu}">{ln}<span aria-hidden="true">→</span></a></li>' for ln, lu in links) + '</ul></div>' for n, u, d, links in GROUPS)
    states = ''.join(f'<li><a href="{LINKED[s]}">{s}</a></li>' if s in LINKED else f'<li>{s}</li>' for s in STATES)
    body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{LOC_CSS.strip()}{CSS.strip()}</style>
<section class="ss-hero" aria-labelledby="lo-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow">Where we lend</p>
      <h1 id="lo-h1" class="ss-h1 lc-h1" data-es="Prestamista hipotecario en <span class=&quot;ss-grad&quot;>51 estados y&nbsp;territorios</span>">Mortgage lender in <span class="ss-grad">51 states and territories</span></h1>
      <p class="ss-lede">Moxie Mortgage is a wholesale lender headquartered in Mesa, Arizona. We help buyers and homeowners across the country, with local guides for 19 states and Washington,&nbsp;D.C.</p>
      <div class="mx-btns">{cta('hero', 'Get pre-approved')}{call('hero', 'mx-btn mx-btn-w')}</div>
      <p class="ss-trust"><span>48 states</span><span>Puerto Rico and U.S. territories</span><span>Self-employed loans</span></p>
    </div>
    <div class="ss-stage">
      <div class="ss-card lc-card"><small>At a glance</small><div class="lc-pin"><i>{PIN}</i><span>Moxie Mortgage</span></div>
        <dl class="lc-dl">{glance_html}</dl>
      </div>
    </div>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="lo-guides">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Local guides</p>
    <h2 id="lo-guides" class="mx-h2">Local mortgage guides</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">Loan limits, home prices, local programs and self-employed options for the markets we know best.</p>
    <div class="lo-groups ss-rv">{groups}</div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="lo-states">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Coverage</p>
    <h2 id="lo-states" class="mx-h2">States we lend in</h2>
    <ul class="lo-states">{states}</ul>
    <p class="lo-note">Plus Puerto Rico and other U.S. territories. In New York, we offer business-purpose loans only for now, like DSCR loans for rentals. We're not licensed in Massachusetts yet.</p>
  </div>
</section>

<section class="mx-sec mx-soft" aria-labelledby="lo-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="lo-faq" class="mx-h2">Where we lend: your&nbsp;questions</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
    </div>
    {faq_details(FAQS)}
  </div>
</section>

<section class="mx-sec" aria-labelledby="lo-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="lo-cta" class="mx-h2" style="color:#fff">Ready to see what you qualify&nbsp;for?</h2>
        <p>Get pre-approved wherever you're buying.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>Licensing and program availability vary by state. This is not a commitment to lend; all loans are subject to credit approval.</p>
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
{SS_JS.strip()}
"""
    pages = [(ln, lu) for n, u, d, links in GROUPS for ln, lu in ([(n, u)] if u else []) + links]
    seen, items = set(), []
    for n, u in pages:
        if u in seen: continue
        seen.add(u); items.append({"@type": "ListItem", "position": len(items) + 1, "name": n, "url": SITE + u})
    graph = [ORG,
      {"@type": "WebPage", "@id": SITE + PATH + "#webpage", "url": SITE + PATH, "name": TITLE, "description": DESC,
       "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
       "inLanguage": "en-US", "dateModified": DATE, "mainEntity": {"@id": SITE + PATH + "#guides"}},
      {"@type": "Service", "@id": SITE + PATH + "#service", "serviceType": "Mortgage lending", "name": "Moxie Mortgage home loans",
       "provider": {"@id": SITE + "/#org"}, "url": SITE + PATH,
       "areaServed": [{"@type": "State", "name": s} for s in STATES] + [{"@type": "Place", "name": "Puerto Rico"}]},
      {"@type": "ItemList", "@id": SITE + PATH + "#guides", "name": "Moxie local mortgage guides", "itemListElement": items},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                     {"@type": "ListItem", "position": 2, "name": "Where we lend", "item": SITE + PATH}]},
      faq_schema([(q, plain(a)) for q, a in FAQS])]
    out = wrap(ROOT, body, script, jsonld(graph), f'WHERE WE LEND ({PATH})')
    out = out.replace(f'<div class="mxp" id="{ROOT}">', f'<div class="mxp ss-js" id="{ROOT}">', 1)
    open('/home/claude/build/out/moxie-locations-embed.html', 'w', encoding='utf-8').write(out)
    print('locations', len(out) // 1024, 'KB | title', len(TITLE), '| desc', len(DESC))

if __name__ == '__main__':
    build()
