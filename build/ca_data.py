# Silicon Valley local pages. exec'd inside local.py right after mnoh_data.py (uses money, PHONE).
# Facts checked Dec 20, 2026:
# - 2027 conforming high-balance limit: $1,283,100 in Santa Clara and San Mateo counties (FHFA, cll2027.json).
# - Transfer tax: Santa Clara and San Mateo counties $1.10 per $1,000 (customarily seller in Santa Clara County).
#   San Jose, Palo Alto and Mountain View add $3.30 per $1,000, customarily split buyer/seller. Menlo Park, Sunnyvale,
#   Cupertino and Santa Clara add no city tax beyond the county rate.
# - San Jose Measure E: 0.75% over $2.3M to $5M, 1.0% $5M-$10M, 1.5% over $10M (threshold $2.3M since Jul 1, 2025).
# - Mountain View: $15 per $1,000 on transfers over $6M (city site).
# - Prop 13: 1% base rate of assessed value + local levies; assessed value rises at most 2%/yr; supplemental bill after purchase.
# - CalHFA Dream For All: up to 20% of price, max $150,000, first-generation buyers, lottery.
# - RSUs (Fannie B3-3.3-07, Freddie 5303): vested and distributed; time-based 12 mo history, performance-based 24 mo;
#   continuance 3 yrs; Freddie uses 200-day moving average and requires publicly traded stock; sign-on RSUs don't count.
# - Non-permanent residents legally present (SSN + valid work visa/EAD) eligible on same terms (Fannie B2-2-02, Freddie 5103.2).
# - Medians (Zillow median sale price, all home types, mid-2026): San Jose $1,346,167; Santa Clara $1,691,667;
#   Sunnyvale $1,787,933 (Jun); Mountain View $1,886,333 (Jun); Cupertino $3,175,333 (Jun); Palo Alto $3,315,833;
#   Menlo Park $2,771,333 (Sep); Santa Clara County $1,625,000 (Jun).
#   Single-family Jan-Aug 2026 (MLSListings via Palo Alto Online): Palo Alto ~$4.1M, Menlo Park ~$3.58M.

HB = 1283100
CA_KNOW = {
 "hb": ("High-balance limit", "In Santa Clara and San Mateo counties, the 2027 conforming limit is $1,283,100, so a bigger down payment can keep you out of jumbo territory."),
 "tax": ("Transfer taxes", "Santa Clara County charges $1.10 per $1,000 of the price, usually paid by the seller. San Jose, Palo Alto and Mountain View add $3.30 per $1,000, often split between buyer and seller."),
 "prop13": ("Property taxes", "California's base property tax is 1% of your purchase price plus local bonds and fees, and your assessed value can rise at most 2% a year. Expect a supplemental tax bill a few months after closing."),
 "compete": ("Competitive offers", "Most homes here sell at or over asking. A fully underwritten pre-approval and a plan for the appraisal gap make your offer stronger."),
 "dpa": ("Down payment help", "CalHFA's Dream For All program offers first-generation buyers up to 20% of the price, capped at $150,000, through a lottery. Income limits apply."),
}
CA_RSU_FAQ = ("Can I use RSU income to qualify for a mortgage?",
  "<p>Often, yes. Vested RSUs in a publicly traded company can count as income once you have about 12 months of history at your current employer "
  "(24 months for performance-based awards) and your vesting schedule shows they'll continue for at least three more years. "
  "Lenders average the value using a longer-term stock price, not today's price. See our <a href=\"/tech-employee-mortgage\">tech pay home loan guide</a>.</p>")
CA_TAX_FAQ = ("Who pays transfer tax in Santa Clara County?",
  "<p>The county tax of $1.10 per $1,000 is usually paid by the seller. San Jose, Palo Alto and Mountain View add a city tax of $3.30 per $1,000 that buyers "
  "and sellers often split, and San Jose adds its Measure E tax on sales over $2.3 million. Who pays what is negotiable in your contract.</p>")
CA_LIM_FAQ = lambda county: (f"What is the 2027 conforming loan limit in {county}?",
  "<p>$1,283,100 for a one-unit home. Loans up to that amount can be conforming high-balance loans; above it, you'll need a jumbo loan.</p>")
CA_SUPP_FAQ = ("What is a supplemental property tax bill?",
  "<p>When you buy a home in California, the county reassesses it at your purchase price. A few months after closing you'll get a supplemental bill for the "
  "difference between the old and new assessed value for the rest of the tax year. It usually isn't paid through your escrow account, so plan for it.</p>")
SV_LINKS = ("<a href=\"/san-jose-mortgage\">San Jose</a>, <a href=\"/palo-alto-menlo-park-mortgage\">Palo Alto and Menlo Park</a>, "
            "<a href=\"/mountain-view-sunnyvale-mortgage\">Mountain View and Sunnyvale</a> and <a href=\"/cupertino-santa-clara-mortgage\">Cupertino and Santa Clara</a>")
SV_NEAR = [("Silicon Valley", "/silicon-valley-mortgage"), ("San Jose", "/san-jose-mortgage"), ("Palo Alto &amp; Menlo Park", "/palo-alto-menlo-park-mortgage"),
           ("Mountain View &amp; Sunnyvale", "/mountain-view-sunnyvale-mortgage"), ("Cupertino &amp; Santa Clara", "/cupertino-santa-clara-mortgage"),
           ("Tech pay home loans", "/tech-employee-mortgage")]
near_ex = lambda slug: [x for x in SV_NEAR if x[1] != '/' + slug]

CA_M = [
 dict(slug="silicon-valley-mortgage", es="Silicon&nbsp;Valley", pre="in Silicon Valley", short="sv", hi=False, st="CA", name="Silicon Valley", area="Silicon Valley", kind="Region",
  title="Silicon Valley Mortgage Lender: Tech & Jumbo Home Loans | Moxie",
  desc="Silicon Valley home loans for tech employees: qualify with RSUs, bonuses and stock. Jumbo, high-balance and self-employed loans without tax returns.",
  eyebrow="Silicon Valley · Santa Clara and San Mateo counties", h1a="Silicon Valley", h1b="mortgage&nbsp;lender",
  lede="Buy in San Jose, Palo Alto, Mountain View, Sunnyvale, Cupertino or Santa Clara with a wholesale lender that knows how to count RSUs, bonuses and stock, and shops jumbo lenders for you.",
  trust=["RSU and bonus income", "Jumbo loans"],
  glance=[("2027 high-balance limit", money(HB)), ("Santa Clara County median", "$1,625,000"), ("Base property tax", "1% plus local"), ("Call us", PHONE)],
  stats=[("$1.28M", "2027 conforming high-balance limit in Santa Clara and San Mateo counties"), ("$1.63M", "median sale price in Santa Clara County, June 2026"),
         ("12 months", "of history can be enough to count time-based RSUs as income")],
  tech="Most Silicon Valley buyers earn a big share of their pay in RSUs and bonuses. Here's how lenders count it.",
  loans=["tech", "jumbo", "conv", "heloc", "dscr", "refi"],
  know=[CA_KNOW["hb"], CA_KNOW["tax"], CA_KNOW["prop13"], CA_KNOW["compete"]],
  faqs=[CA_LIM_FAQ("Santa Clara County"), CA_RSU_FAQ, CA_TAX_FAQ,
        ("How much do I need to put down on a jumbo loan?",
         "<p>Many jumbo lenders start at 10% to 20% down, depending on the loan size, your credit and your reserves. Keeping your loan at or under $1,283,100 lets you use a conforming high-balance loan instead, which can need less down.</p>"),
        ("Which Silicon Valley cities do you lend in?", f"<p>All of them. We have local guides for {SV_LINKS}, and we lend across Santa Clara and San Mateo counties and the rest of California.</p>")],
  near=near_ex("silicon-valley-mortgage") + [("Self-employed loans in California", "/self-employed-loans-california")],
  places=["San Jose", "Santa Clara", "Sunnyvale", "Mountain View", "Cupertino", "Palo Alto", "Menlo Park", "Los Altos", "Los Gatos", "Saratoga", "Campbell", "Milpitas", "Redwood City"],
  cards_title="Home prices across Silicon Valley", cards_note="Recent median sale prices, all home types. Choose a city for local loan options.",
  cards=[("San Jose", "Santa Clara County", "$1,346,000", "/san-jose-mortgage"), ("Santa Clara", "Santa Clara County", "$1,692,000", "/cupertino-santa-clara-mortgage"),
         ("Sunnyvale", "Santa Clara County", "$1,788,000", "/mountain-view-sunnyvale-mortgage"), ("Mountain View", "Santa Clara County", "$1,886,000", "/mountain-view-sunnyvale-mortgage"),
         ("Cupertino", "Santa Clara County", "$3,175,000", "/cupertino-santa-clara-mortgage"), ("Palo Alto", "Santa Clara County", "$3,316,000", "/palo-alto-menlo-park-mortgage")],
  src="Median prices: Zillow median sale prices, all home types, mid-2026 (Santa Clara County, Sunnyvale, Mountain View and Cupertino as of June 2026)."),

 dict(slug="san-jose-mortgage", es="San&nbsp;José", pre="in San Jose", short="sj", hi=False, st="CA", name="San Jose", area="San Jose, CA", kind="City",
  title="San Jose Mortgage Lender: Tech, Jumbo & RSU Home Loans | Moxie",
  desc="San Jose home loans for tech employees and self-employed buyers. Qualify with RSUs, bonuses or bank statements. High-balance and jumbo loans.",
  eyebrow="San Jose · Santa Clara County", h1a="San&nbsp;Jose", h1b="mortgage&nbsp;lender",
  lede="From a condo near downtown to a house in Willow Glen, Almaden or Evergreen, we shop wholesale lenders to finance your San Jose home, and we know how to count your RSUs and bonus.",
  trust=["RSU and bonus income", "High-balance loans"],
  glance=[("San Jose median sale price", "$1,346,000"), ("2027 high-balance limit", money(HB)), ("20% down at the median", "$269,200"), ("Call us", PHONE)],
  stats=[("$1.35M", "median sale price in San Jose, mid-2026"), (money(HB), "2027 conforming high-balance limit in Santa Clara County"),
         ("$2.3M", "San Jose's Measure E transfer tax applies above this price")],
  tech="Whether you're at a chipmaker in North San Jose or a startup downtown, RSUs and bonuses can count toward your income.",
  loans=["tech", "conv", "jumbo", "fha", "va", "dscr", "refi"],
  know=[("Measure E", "San Jose adds a transfer tax on sales over $2.3 million: 0.75% up to $5 million, 1% up to $10 million and 1.5% above that, on top of the regular city and county taxes."),
        CA_KNOW["tax"], CA_KNOW["prop13"], CA_KNOW["compete"]],
  faqs=[("How much do I need to put down on a house in San Jose?",
         "<p>As little as 3% to 5% on a conventional loan, 3.5% on FHA and 0% on VA, within loan limits. At San Jose's median of about $1,346,000, 20% down is about $269,200, which keeps the loan under the $1,283,100 high-balance limit.</p>"),
        ("What is San Jose's Measure E transfer tax?",
         "<p>A city transfer tax on sales over $2.3 million: 0.75% of the price up to $5 million, 1% from $5 million to $10 million, and 1.5% above $10 million. It's on top of San Jose's regular $3.30 per $1,000 city tax and the county's $1.10 per $1,000.</p>"),
        CA_RSU_FAQ, CA_LIM_FAQ("Santa Clara County"), CA_TAX_FAQ],
  near=near_ex("san-jose-mortgage"),
  places=["San Jose", "Willow Glen", "Almaden Valley", "Evergreen", "Berryessa", "Campbell", "Milpitas", "Los Gatos", "Santa Clara"],
  src="Median price: Zillow, median sale price in San Jose, all home types, mid-2026."),

 dict(slug="palo-alto-menlo-park-mortgage", es="Palo&nbsp;Alto y Menlo&nbsp;Park", pre="in Palo Alto and Menlo Park", short="pa", hi=False, st="CA", name="Palo Alto and Menlo Park", area="Palo Alto & Menlo Park", kind="City",
  title="Palo Alto & Menlo Park Mortgage Lender: Jumbo Loans | Moxie",
  desc="Palo Alto and Menlo Park jumbo home loans for tech executives, founders and self-employed buyers. Qualify with RSUs, bonuses, assets or bank statements.",
  eyebrow="Palo Alto · Menlo Park · Midpeninsula", h1a="Palo&nbsp;Alto &amp; Menlo&nbsp;Park", h1b="mortgage&nbsp;lender",
  lede="With median single-family prices near $4 million, most buyers here need a jumbo loan. We shop jumbo lenders that count RSUs, bonuses and investment accounts the way your pay actually works.",
  trust=["Jumbo loans", "RSU and asset income"],
  glance=[("Palo Alto single-family median", "$4.1M"), ("Menlo Park single-family median", "$3.58M"), ("2027 high-balance limit", money(HB)), ("Call us", PHONE)],
  stats=[("$4.1M", "median single-family price in Palo Alto, January to August 2026"), ("$3.58M", "median single-family price in Menlo Park, January to August 2026"),
         ("$1.10", "per $1,000: Menlo Park's only transfer tax, the county rate")],
  tech="Executives, founders and early employees often hold more in stock than they earn in salary. Here's how lenders count it.",
  loans=["tech", "jumbo", "heloc", "conv", "dscr", "refi"],
  know=[("Jumbo is the norm", "At these prices most loans are jumbo. Lenders look closely at reserves, so plan to show several months of payments in savings or investment accounts after closing."),
        ("Two counties, two tax rules", "Palo Alto is in Santa Clara County and adds a $3.30 per $1,000 city transfer tax. Menlo Park is in San Mateo County and charges only the $1.10 per $1,000 county rate."),
        ("Asset-based options", "If your wealth is mostly in stock or investment accounts, an asset-based loan can qualify you on those balances instead of your paycheck."),
        CA_KNOW["prop13"]],
  faqs=[("How much do I need to put down on a jumbo loan in Palo Alto?",
         "<p>Many jumbo lenders start at 10% to 20% down. At Palo Alto's single-family median of about $4.1 million, 20% down is about $820,000. Your credit, reserves and loan size set the exact requirement.</p>"),
        ("Can I qualify on my stock portfolio instead of my salary?",
         "<p>Yes. An asset-based loan can qualify you on your investment and retirement balances, and vested RSUs can count as income. Many buyers combine salary, RSUs and assets to qualify for the loan they want.</p>"),
        ("Is there a city transfer tax in Menlo Park?",
         "<p>No. Menlo Park charges only San Mateo County's $1.10 per $1,000. Palo Alto adds a city tax of $3.30 per $1,000, which buyers and sellers often split.</p>"),
        CA_RSU_FAQ, CA_SUPP_FAQ],
  near=near_ex("palo-alto-menlo-park-mortgage"),
  places=["Palo Alto", "Menlo Park", "Atherton", "Los Altos", "Los Altos Hills", "Portola Valley", "Woodside", "Redwood City", "Stanford"],
  src="Median prices: MLSListings single-family data for January through August 2026, as reported by Palo Alto Online."),

 dict(slug="mountain-view-sunnyvale-mortgage", es="Mountain&nbsp;View y Sunnyvale", pre="in Mountain View and Sunnyvale", short="mv", hi=False, st="CA", name="Mountain View and Sunnyvale", area="Mountain View & Sunnyvale", kind="City",
  title="Mountain View & Sunnyvale Mortgage Lender: RSU Loans | Moxie",
  desc="Mountain View and Sunnyvale home loans for tech employees. Qualify with RSUs, bonuses or bank statements. High-balance, jumbo and condo loans.",
  eyebrow="Mountain View · Sunnyvale · Santa Clara County", h1a="Mountain&nbsp;View &amp; Sunnyvale", h1b="mortgage&nbsp;lender",
  lede="From townhomes near Castro Street to single-family homes in Cherry Chase or Ortega Park, we shop wholesale lenders and count your RSUs and bonus the way lenders allow.",
  trust=["RSU and bonus income", "Townhomes and condos"],
  glance=[("Mountain View median", "$1,886,000"), ("Sunnyvale median", "$1,788,000"), ("2027 high-balance limit", money(HB)), ("Call us", PHONE)],
  stats=[("$1.89M", "median sale price in Mountain View, June 2026"), ("$1.79M", "median sale price in Sunnyvale, June 2026"),
         (money(HB), "2027 conforming high-balance limit in Santa Clara County")],
  tech="If you work at one of the big campuses along Highway 101, much of your pay likely comes as RSUs. Here's how lenders count it.",
  loans=["tech", "conv", "jumbo", "nwc", "heloc", "dscr", "refi"],
  know=[("City transfer taxes", "Mountain View adds $3.30 per $1,000 on top of the county's $1.10, rising to $15 per $1,000 on sales over $6 million. Sunnyvale charges only the county rate."),
        ("Townhomes and condos", "Many homes here are in HOAs. We'll check the HOA budget and insurance early, since they can affect which loans fit."),
        CA_KNOW["hb"], CA_KNOW["compete"]],
  faqs=[("How much do I need to put down in Mountain View or Sunnyvale?",
         "<p>As little as 3% to 5% on a conventional loan within loan limits, but most homes here need a high-balance or jumbo loan. At Sunnyvale's median of about $1,788,000, a $1,283,100 high-balance loan needs about $505,000 down; a jumbo loan can need less, depending on the lender.</p>"),
        ("Is there a city transfer tax in Sunnyvale?",
         "<p>No. Sunnyvale charges only Santa Clara County's $1.10 per $1,000. Mountain View adds $3.30 per $1,000, and $15 per $1,000 on sales over $6 million.</p>"),
        CA_RSU_FAQ, CA_LIM_FAQ("Santa Clara County"),
        ("Can I buy a townhome or condo with a low down payment?",
         "<p>Often, yes, if the HOA meets Fannie Mae or Freddie Mac rules. For condos that don't, we offer <a href=\"/nonwarrantable\">non-warrantable condo loans</a>, which usually need a larger down payment.</p>")],
  near=near_ex("mountain-view-sunnyvale-mortgage"),
  places=["Mountain View", "Sunnyvale", "Los Altos", "Cupertino", "Santa Clara", "Palo Alto"],
  src="Median prices: Zillow, median sale prices in Mountain View and Sunnyvale, all home types, June 2026."),

 dict(slug="cupertino-santa-clara-mortgage", es="Cupertino y Santa&nbsp;Clara", pre="in Cupertino and Santa Clara", short="cup", hi=False, st="CA", name="Cupertino and Santa Clara", area="Cupertino & Santa Clara", kind="City",
  title="Cupertino & Santa Clara Mortgage Lender: RSU & Jumbo | Moxie",
  desc="Cupertino and Santa Clara home loans for tech employees. Qualify with RSUs, bonuses or bank statements. Jumbo, high-balance and self-employed loans.",
  eyebrow="Cupertino · Santa Clara · Santa Clara County", h1a="Cupertino &amp; Santa&nbsp;Clara", h1b="mortgage&nbsp;lender",
  lede="From Cupertino's sought-after school neighborhoods to Santa Clara homes near Levi's Stadium and the chip campuses, we shop wholesale lenders and count your RSUs and bonus.",
  trust=["RSU and bonus income", "Jumbo loans"],
  glance=[("Cupertino median", "$3,175,000"), ("Santa Clara median", "$1,692,000"), ("2027 high-balance limit", money(HB)), ("Call us", PHONE)],
  stats=[("$3.18M", "median sale price in Cupertino, June 2026"), ("$1.69M", "median sale price in Santa Clara, mid-2026"),
         ("$1.10", "per $1,000: the only transfer tax in either city, the county rate")],
  tech="From Apple Park to the chip and cloud campuses in Santa Clara, equity is a big part of pay here. Here's how lenders count it.",
  loans=["tech", "jumbo", "conv", "heloc", "dscr", "refi"],
  know=[("No city transfer tax", "Neither Cupertino nor Santa Clara adds a city transfer tax. You'll see only Santa Clara County's $1.10 per $1,000, usually paid by the seller."),
        ("Jumbo in Cupertino", "At a median above $3 million, most Cupertino loans are jumbo. Lenders look closely at reserves, so plan to keep savings after closing."),
        CA_KNOW["hb"], CA_KNOW["prop13"]],
  faqs=[("How much do I need to put down in Cupertino?",
         "<p>Many jumbo lenders start at 10% to 20% down. At Cupertino's median of about $3,175,000, 20% down is about $635,000. In Santa Clara, where the median is about $1,692,000, a high-balance loan of $1,283,100 needs about $409,000 down.</p>"),
        ("Is there a city transfer tax in Cupertino or Santa Clara?",
         "<p>No. Both cities charge only Santa Clara County's $1.10 per $1,000, which the seller usually pays.</p>"),
        CA_RSU_FAQ, CA_LIM_FAQ("Santa Clara County"), CA_SUPP_FAQ],
  near=near_ex("cupertino-santa-clara-mortgage"),
  places=["Cupertino", "Santa Clara", "Sunnyvale", "Saratoga", "West San Jose", "Los Altos", "Campbell"],
  src="Median prices: Zillow, median sale prices in Cupertino (June 2026) and Santa Clara (mid-2026), all home types."),
]
M += CA_M

SE.update({
 'silicon-valley-mortgage': ("Silicon Valley is full of founders, consultants and contractors whose tax returns show far less than they really earn.",
   ['Startup founders', 'Consultants and contractors', 'Realtors and agents', 'Small business owners', '1099 tech workers']),
 'san-jose-mortgage': ("San Jose has thousands of small business owners, contractors and consultants whose write-offs shrink their taxable income.",
   ['Small business owners', 'Contractors and trades', 'Consultants', 'Realtors and agents', 'Rideshare and gig workers']),
 'palo-alto-menlo-park-mortgage': ("Founders, investors and consultants here often have income that's real but irregular, or mostly in assets.",
   ['Startup founders', 'Investors', 'Consultants', 'Physicians in private practice', 'Business owners']),
 'mountain-view-sunnyvale-mortgage': ("Contractors and consultants who work for the big tech campuses are often paid on 1099s, and their tax returns rarely show what they earn.",
   ['1099 tech contractors', 'Consultants', 'Startup founders', 'Small business owners', 'Realtors and agents']),
 'cupertino-santa-clara-mortgage': ("Independent engineers, consultants and small business owners here often earn more than their tax returns show.",
   ['1099 tech contractors', 'Consultants', 'Small business owners', 'Startup founders', 'Realtors and agents']),
})
