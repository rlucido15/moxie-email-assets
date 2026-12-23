"""Local market landing pages (Hawaii statewide + islands, Baltimore, Eldersburg, Ellicott City).

Market facts checked Dec 18, 2026:
- 2027 conforming loan limits (one unit): FHFA / Fannie Mae LL-2026-10. Baseline $855,400; Hawaii $1,283,100; Maui County $1,299,500.
- Hawaii medians: October 2026 single-family medians (HI Central MLS for Oahu; Title Guaranty / county boards for the others),
  as used on /doctor-loans-hawaii.
- Baltimore City ($225K) and Howard County ($633K): Redfin, median sale price for the three months ending November 2026.
- Maryland first-time buyer transfer tax: Tax-Property 13-203(b) and Real Property 14-104 (state transfer tax 0.25%, paid by the seller).
- No doc loans aren't offered in Maryland (program restriction), so the Maryland pages don't link to /no-doc-loans.
usage: python3 local.py   (writes every page to out/moxie-local-<slug>-embed.html)
"""
import json, re, html
from common import *
from phys_shared import ICO, EXTRA_CSS
from ss_style import SS_CSS, SS_JS

DATE = "2026-12-19"
money = lambda n: "${:,.0f}".format(n)
LOANS = {
 "conv": ("Conventional loans", "As little as 3% down for first-time buyers, with PMI that comes off as you build equity.", "/loanoptions#conventional-30"),
 "fha": ("FHA loans", "3.5% down with a 580 credit score, and more flexible debt-to-income limits.", "/loanoptions#fha"),
 "va": ("VA loans", "0% down and no monthly mortgage insurance for veterans and active-duty service members.", "/loanoptions#va"),
 "jumbo": ("Jumbo loans", "For loans above the conforming limit, with fixed and adjustable options.", "/loanoptions#jumbo"),
 "usda": ("USDA loans", "0% down in eligible rural areas, with income limits.", "/loanoptions#usda"),
 "dpa": ("Down payment assistance", "State and local programs that can help with your down payment and closing costs.", "/loanoptions#down-payment-assistance"),
 "reno": ("Renovation loans", "Finance the home and the repairs or upgrades in one loan.", "/loanoptions#renovation-loan"),
 "self": ("Self-employed loans", "Qualify on 12 or 24 months of bank deposits instead of tax returns.", "/nonqm"),
 "dscr": ("DSCR loans", "Buy a rental and qualify on its rent instead of your income.", "/dscr"),
 "nwc": ("Non-warrantable condo loans", "For condos and condotels that don't meet Fannie Mae's rules.", "/nonwarrantable"),
 "nodoc": ("No doc loans", "No tax returns, W-2s or pay stubs. Qualify on your credit, assets and the home.", "/no-doc-loans"),
 "doc_hi": ("Doctor loans", "As little as 0% down and no PMI for doctors, dentists and other medical professionals.", "/doctor-loans-hawaii"),
 "doc": ("Doctor loans", "As little as 0% down and no PMI for doctors, dentists and other medical professionals.", "/doctor-loans"),
 "heloc": ("HELOCs", "Tap your equity without touching your first mortgage, with funding in as few as 3 days.", "/heloc"),
 "tech": ("RSU and tech pay loans", "Qualify with vested RSUs, bonuses and stock, the way tech compensation really works.", "/tech-employee-mortgage"),
 "refi": ("Refinancing", "Lower your payment, shorten your term or take cash out.", "/refinance"),
}
HI_MED = {"oahu": 1150000, "maui": 1179000, "kauai": 1300000, "big": 509000}
HI_LIM, MAUI_LIM, BASE_LIM = 1283100, 1299500, 855400
FT_TAX = ("First-time buyer tax break",
          "If you've never owned a home in Maryland, the state transfer tax drops from 0.5% to 0.25% and the seller pays it. "
          "Make sure your contract includes the first-time buyer addendum.")

M = [
 dict(slug="hawaii-mortgage", es="Hawái", pre="in Hawaii", short="hi", hi=True, name="Hawaii", area="Hawaii", kind="State",
  title="Hawaii Mortgage Lender: Home Loans on Every Island | Moxie",
  desc="Hawaii home loans on Oahu, Maui, Kauai and the Big Island. Conventional, VA, jumbo, condo and leasehold financing from a wholesale lender. 808.818.5618.",
  eyebrow="Hawaii home loans · Every island", h1a="Hawaii", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance on Oahu, Maui, Kauai or the Big Island. We shop wholesale lenders for you and know the condo, leasehold and jumbo questions that come up in Hawaii.",
  trust=["Every island", "Condos and leasehold", "Jumbo loans"],
  glance=[("2027 conforming limit", money(HI_LIM)), ("Maui County limit", money(MAUI_LIM)), ("Oahu median home price", money(HI_MED['oahu'])), ("Hawaii loan team", HI_PHONE)],
  stats=[(money(HI_LIM), "2027 conforming loan limit in Honolulu, Kauai and Hawaii counties"), ("4", "islands we lend on every day"), ("0%", "down for eligible veterans with a VA loan")],
  loans=["conv", "va", "jumbo", "fha", "nwc", "doc_hi", "dscr", "self"],
  know=[("Fee simple or leasehold", "Many Hawaii condos and some homes sit on leased land. Most loan programs need the lease to run at least five years past the end of the loan, so send us the listing early."),
        ("Condos and condotels", "A lot of Hawaii's inventory is condos. If a building isn't Fannie Mae warrantable or allows short-term rentals, we have non-warrantable and condotel loans."),
        ("Higher loan limits", "Hawaii's 2027 conforming limit is $1,283,100, or $1,299,500 in Maui County, so many island buyers can skip a jumbo loan."),
        ("Insurance first", "Hurricane, flood and, on the Big Island, lava zone insurance can change your payment. We'll estimate it before you make an offer.")],
  islands=True,
  faqs=[("What is the conforming loan limit in Hawaii for 2027?",
         "<p>$1,283,100 for a one-unit home in Honolulu, Kauai and Hawaii counties, and $1,299,500 in Maui County. Loans above those amounts are jumbo loans.</p>"),
        ("Can I get a mortgage on a leasehold property in Hawaii?",
         "<p>Often, yes. Most programs need the lease to run at least five years past the loan's maturity date, and the lease terms have to be acceptable to the lender. Send us the listing and the lease, and we'll confirm which loans fit.</p>"),
        ("How much do I need to put down on a home in Hawaii?",
         "<p>As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan for eligible veterans. Jumbo loans usually need 10% or more.</p>"),
        ("Do you lend on every island?",
         "<p>Yes. We help buyers on <a href=\"/oahu-mortgage\">Oahu</a>, <a href=\"/maui-mortgage\">Maui</a>, <a href=\"/kauai-mortgage\">Kauai</a> and the <a href=\"/big-island-mortgage\">Big Island</a>, plus Molokai and Lanai.</p>"),
        ("Can I buy a home in Hawaii before I move from the mainland?",
         "<p>Yes. Get pre-approved first, tour with a Hawaii agent by video, and close remotely. If you're relocating for work, some programs let you qualify on a signed offer letter.</p>"),
        ("Is Moxie a Hawaii lender?",
         f"<p>Yes. Moxie is a wholesale lender with a Hawaii loan team you can reach at {HI_PHONE} or aloha@moxiemortgage.com. We compare wholesale lenders for every loan, so you get more options than a single bank can offer.</p>")],
  near=[("Oahu", "/oahu-mortgage"), ("Maui", "/maui-mortgage"), ("Kauai", "/kauai-mortgage"), ("Big Island", "/big-island-mortgage")],
  places=["Oahu", "Maui", "Kauai", "the Big Island", "Molokai", "Lanai"]),

 dict(slug="oahu-mortgage", es="Oahu", pre="on Oahu", short="oahu", hi=True, name="Oahu", area="Oahu (Honolulu County)", kind="Island",
  title="Oahu Mortgage Lender: Honolulu Home Loans | Moxie",
  desc="Oahu and Honolulu home loans: condos, leasehold, VA and jumbo financing from a wholesale lender. 2027 limit $1,283,100. Call 808.818.5618.",
  eyebrow="Oahu · Honolulu County", h1a="Oahu", h1b="mortgage&nbsp;lender",
  lede="From a Kakaako condo to a house in Kailua or Kapolei, we shop wholesale lenders to finance your Oahu home, including condos, leasehold and VA loans.",
  trust=["Condos and leasehold", "VA for military families", "Jumbo loans"],
  glance=[("Median home price (Oct 2026)", money(HI_MED['oahu'])), ("2027 conforming limit", money(HI_LIM)), ("20% down at the median", money(HI_MED['oahu'] * .2)), ("Hawaii loan team", HI_PHONE)],
  stats=[(money(HI_MED['oahu']), "median single-family price on Oahu, October 2026"), (money(HI_LIM), "2027 conforming loan limit in Honolulu County"), ("0%", "down for eligible veterans with a VA loan")],
  loans=["conv", "va", "nwc", "jumbo", "fha", "doc_hi", "dscr", "heloc"],
  know=[("Condos are most of the market", "In Honolulu, many buyers start with a condo. We check whether the building is warrantable, and if it isn't, our non-warrantable and condotel loans can still finance it."),
        ("Leasehold units", "Some Oahu condos are leasehold. Most loans need the lease to run at least five years past the end of the loan, so we review the lease before you write an offer."),
        ("Military families", "Stationed at Pearl Harbor-Hickam, Schofield Barracks or Kaneohe Bay? A VA loan lets you buy with 0% down and no monthly mortgage insurance."),
        ("Jumbo above $1,283,100", "Oahu's median single-family home is close to the 2027 conforming limit. Above it, we compare jumbo options side by side.")],
  faqs=[("Do you offer self-employed loans in Kapolei and West Oahu?",
         "<p>Yes. We finance self-employed buyers in Kapolei, Ewa Beach, Makakilo and Waipahu with bank statement, 1099, P&amp;L and asset-based loans instead of tax returns. See <a href=\"/self-employed-loans-hawaii\">self-employed loans in Hawaii</a>, or call our Hawaii loan team at " + HI_PHONE + ".</p>"),
        ("What is the 2027 conforming loan limit on Oahu?",
         "<p>$1,283,100 for a one-unit home in Honolulu County. Two- to four-unit homes have higher limits. Loans above the limit are jumbo loans.</p>"),
        ("Can I get a loan for a condo in Honolulu?",
         "<p>Yes. Most warrantable condos qualify for conventional, FHA or VA loans. If a building doesn't meet Fannie Mae's rules, for example because of short-term rentals or pending litigation, see our <a href=\"/nonwarrantable\">non-warrantable condo loans</a>.</p>"),
        ("Can I use a VA loan on Oahu?",
         "<p>Yes. Veterans and active-duty service members with full entitlement can buy with 0% down and no VA loan limit. Many condos are VA approved too, and we'll check the building for you.</p>"),
        ("What does it cost to buy a home on Oahu?",
         f"<p>The median single-family home sold for {money(HI_MED['oahu'])} in October 2026. With 20% down, that's {money(HI_MED['oahu'] * .2)} plus closing costs. Condos and first-time buyer programs can bring the cash you need much lower.</p>"),
        ("Do you work with Oahu real estate agents?",
         f"<p>Yes. We work with your agent, or can introduce you to one. Call our Hawaii loan team at {HI_PHONE}.</p>")],
  near=[("All of Hawaii", "/hawaii-mortgage"), ("Maui", "/maui-mortgage"), ("Kauai", "/kauai-mortgage"), ("Big Island", "/big-island-mortgage")],
  places=["Oahu", "Honolulu", "Kailua", "Kapolei", "Makakilo", "Kaneohe", "Ewa Beach", "Mililani", "Pearl City", "Aiea", "Waipahu", "Hawaii Kai"]),

 dict(slug="maui-mortgage", es="Maui", pre="on Maui", short="maui", hi=True, name="Maui", area="Maui County", kind="Island",
  title="Maui Mortgage Lender: Home Loans on Maui | Moxie",
  desc="Maui home loans from a wholesale lender: conventional, jumbo, second home and condo financing. 2027 Maui County limit $1,299,500. Call 808.818.5618.",
  eyebrow="Maui · Molokai · Lanai", h1a="Maui", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance on Maui with a lender that knows Maui County's higher loan limits, condo and condotel rules, and today's insurance questions.",
  trust=["$1,299,500 conforming limit", "Second homes", "Condotels"],
  glance=[("Median home price (Oct 2026)", money(HI_MED['maui'])), ("2027 conforming limit", money(MAUI_LIM)), ("20% down at the median", money(HI_MED['maui'] * .2)), ("Hawaii loan team", HI_PHONE)],
  stats=[(money(MAUI_LIM), "2027 conforming loan limit in Maui County, the highest in Hawaii"), (money(HI_MED['maui']), "median single-family price on Maui, October 2026"), ("3%", "minimum down for first-time buyers on a conventional loan")],
  loans=["conv", "jumbo", "nwc", "va", "fha", "doc_hi", "dscr", "heloc"],
  know=[("A higher loan limit", "Maui County's 2027 conforming limit is $1,299,500, higher than the rest of Hawaii. That keeps more Maui buyers out of jumbo pricing."),
        ("Condos and condotels", "Many Maui condos rent to visitors. If a project is non-warrantable or a condotel, our non-warrantable condo loans can still finance it."),
        ("Insurance and rebuilding", "Since the 2023 wildfires, insurance can take longer to place on Maui. We'll help you line it up early so it doesn't delay closing."),
        ("Second homes and rentals", "Buying a getaway or a rental? We compare second home and DSCR loans, and you should check the property's short-term rental rules before counting on rental income.")],
  faqs=[("What is the 2027 conforming loan limit on Maui?",
         "<p>$1,299,500 for a one-unit home in Maui County, which includes Maui, Molokai and Lanai. It's the highest conforming limit in Hawaii.</p>"),
        ("Can I finance a condotel or vacation rental condo on Maui?",
         "<p>Often, yes. Condotels and many resort condos are non-warrantable, so they need a specialty loan. See our <a href=\"/nonwarrantable\">non-warrantable condo loans</a>, which start at 20% down.</p>"),
        ("Can I buy a second home on Maui?",
         "<p>Yes. Conventional second home loans start at 10% down, and jumbo second home loans are available too. The home has to be for your own use part of the year, not a full-time rental.</p>"),
        ("Is homeowners insurance hard to get on Maui?",
         "<p>It can take longer than it used to, especially in wildfire areas. Start shopping for insurance as soon as you're under contract. We'll include an estimate in your payment from the start.</p>"),
        ("Do you lend on Molokai and Lanai?",
         f"<p>Yes. Both are part of Maui County and share its loan limits. Call our Hawaii loan team at {HI_PHONE}.</p>")],
  near=[("All of Hawaii", "/hawaii-mortgage"), ("Oahu", "/oahu-mortgage"), ("Kauai", "/kauai-mortgage"), ("Big Island", "/big-island-mortgage")],
  places=["Maui", "Kahului", "Wailuku", "Kihei", "Wailea", "Lahaina", "Kapalua", "Makawao", "Pukalani", "Kula", "Paia", "Molokai", "Lanai"]),

 dict(slug="big-island-mortgage", es="la Isla&amp;nbsp;Grande", pre="on the Big Island", short="bigisland", hi=True, name="the Big Island", area="Hawaii County", kind="Island",
  title="Big Island Mortgage Lender: Kona & Hilo Home Loans | Moxie",
  desc="Big Island home loans in Kona, Hilo, Waimea and Puna: conventional, VA, FHA and USDA financing from a wholesale lender. Call 808.818.5618.",
  eyebrow="Hawaii Island · Kona · Hilo", h1a="Big Island", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance in Kona, Hilo, Waimea or Puna. We know the lava zone, water and rural property questions that come up on Hawaii Island.",
  trust=["Kona to Hilo", "Lava zone guidance", "FHA, VA and USDA"],
  glance=[("Median home price (Oct 2026)", money(HI_MED['big'])), ("2027 conforming limit", money(HI_LIM)), ("20% down at the median", money(HI_MED['big'] * .2)), ("Hawaii loan team", HI_PHONE)],
  stats=[(money(HI_MED['big']), "median single-family price on the Big Island, October 2026"), (money(HI_LIM), "2027 conforming loan limit in Hawaii County"), ("0%", "down with a VA or USDA loan, if you're eligible")],
  loans=["conv", "fha", "va", "usda", "jumbo", "doc_hi", "dscr", "reno"],
  know=[("Lava hazard zones", "Homes in lava zones 1 and 2 can be hard to insure, and some loan programs won't finance them. We'll check the zone before you make an offer."),
        ("Water and utilities", "Catchment water, off-grid power and private roads are common in some areas. Lenders may ask for extra inspections, so tell us early."),
        ("Rural areas", "Parts of the island are eligible for USDA loans with 0% down. We'll check the address and your household income."),
        ("The most affordable island", "The Big Island's median home price is well below the rest of Hawaii, so FHA and conventional loans fit many buyers.")],
  faqs=[("Can I get a mortgage in lava zone 1 or 2?",
         "<p>It's harder. Many lenders and insurers limit financing in lava zones 1 and 2, and some programs exclude them. Homes in zones 3 to 9 usually finance normally. Send us the address and we'll check your options before you write an offer.</p>"),
        ("Can I use a USDA loan on the Big Island?",
         "<p>In many rural areas, yes. USDA loans need 0% down, but the home must be in an eligible area and your household income must be under the program's limit.</p>"),
        ("Can I finance a home with catchment water?",
         "<p>Often, yes. Expect the appraiser and lender to look at the water system, and some programs need a water test. Off-grid homes can be harder to finance, so call us first.</p>"),
        ("What is the 2027 conforming loan limit on the Big Island?",
         "<p>$1,283,100 for a one-unit home in Hawaii County. Loans above that are jumbo loans.</p>"),
        ("Do you lend in both Kona and Hilo?",
         f"<p>Yes, and everywhere in between, including Waimea, Waikoloa, Puna and Ka'u. Call our Hawaii loan team at {HI_PHONE}.</p>")],
  near=[("All of Hawaii", "/hawaii-mortgage"), ("Oahu", "/oahu-mortgage"), ("Maui", "/maui-mortgage"), ("Kauai", "/kauai-mortgage")],
  places=["Hawaii Island", "Kailua-Kona", "Hilo", "Waimea", "Waikoloa", "Pahoa", "Puna", "Volcano", "Captain Cook", "Honokaa"]),

 dict(slug="kauai-mortgage", es="Kauai", pre="on Kauai", short="kauai", hi=True, name="Kauai", area="Kauai County", kind="Island",
  title="Kauai Mortgage Lender: Home Loans on Kauai | Moxie",
  desc="Kauai home loans in Lihue, Kapaa, Poipu and Princeville: conventional, jumbo, VA and condo financing from a wholesale lender. Call 808.818.5618.",
  eyebrow="Kauai County", h1a="Kauai", h1b="mortgage&nbsp;lender",
  lede="From Lihue and Kapaa to Poipu and Princeville, we shop wholesale lenders to finance your Kauai home, including jumbo and second home loans.",
  trust=["Jumbo and second homes", "Condo financing", "VA loans"],
  glance=[("Median home price (Oct 2026)", money(HI_MED['kauai'])), ("2027 conforming limit", money(HI_LIM)), ("20% down at the median", money(HI_MED['kauai'] * .2)), ("Hawaii loan team", HI_PHONE)],
  stats=[(money(HI_MED['kauai']), "median single-family price on Kauai, October 2026"), (money(HI_LIM), "2027 conforming loan limit in Kauai County"), ("10%", "down on a conventional second home loan")],
  loans=["jumbo", "conv", "nwc", "va", "fha", "doc_hi", "dscr", "heloc"],
  know=[("Jumbo is common", "Kauai's median single-family price is above the $1,283,100 conforming limit, so many buyers need a jumbo loan. We compare jumbo lenders for you."),
        ("Flood zones", "Some areas, especially on the North Shore, are in flood zones that need flood insurance. We'll check the map and include it in your payment."),
        ("Vacation rental rules", "Kauai limits vacation rentals to certain areas. Check the property's status before counting on rental income."),
        ("Condos and resorts", "Resort condos can be non-warrantable. Our non-warrantable condo loans can finance them with 20% down.")],
  faqs=[("What is the 2027 conforming loan limit on Kauai?",
         "<p>$1,283,100 for a one-unit home in Kauai County. Kauai's median single-family price is above that, so many buyers use a jumbo loan.</p>"),
        ("How much do I need for a jumbo loan on Kauai?",
         "<p>Jumbo loans usually need 10% to 20% down, a credit score of 680 or higher and several months of payments in reserve. We'll compare lenders to find the best fit.</p>"),
        ("Do I need flood insurance on Kauai?",
         "<p>If the home is in a special flood hazard area and you have a mortgage, yes. We check the flood map early so the cost is part of your budget.</p>"),
        ("Can I buy a vacation rental on Kauai?",
         "<p>You can finance a rental with a DSCR or investment loan, but Kauai only allows vacation rentals in certain areas. Confirm the property's permitted use before you count on rental income.</p>"),
        ("Do you work with Kauai real estate agents?",
         f"<p>Yes. We work with your agent, or can introduce you to one. Call our Hawaii loan team at {HI_PHONE}.</p>")],
  near=[("All of Hawaii", "/hawaii-mortgage"), ("Oahu", "/oahu-mortgage"), ("Maui", "/maui-mortgage"), ("Big Island", "/big-island-mortgage")],
  places=["Kauai", "Lihue", "Kapaa", "Poipu", "Koloa", "Princeville", "Hanalei", "Kilauea", "Waimea", "Hanapepe"]),

 dict(slug="baltimore-md-mortgage", es="Baltimore", pre="in Baltimore", short="bmore", hi=False, name="Baltimore", area="Baltimore, MD", kind="City",
  title="Baltimore Mortgage Lender: Home Loans in Baltimore | Moxie",
  desc="Baltimore home loans from a wholesale lender: FHA, conventional, VA, renovation and DSCR financing for buyers and investors. Call 480.660.2518.",
  eyebrow="Baltimore, Maryland", h1a="Baltimore", h1b="mortgage&nbsp;lender",
  lede="Buy your first rowhome, upgrade in the county or add a rental. We shop wholesale lenders for Baltimore buyers and investors.",
  trust=["First-time buyers", "Renovation loans", "DSCR for investors"],
  glance=[("Median sale price (fall 2026)", "$225,000"), ("2027 conforming limit", money(BASE_LIM)), ("3.5% down at the median", "$7,875"), ("Call us", PHONE)],
  stats=[("$225K", "median sale price in Baltimore City, September to November 2026"), ("0.25%", "state transfer tax for first-time Maryland buyers, paid by the seller"), ("3.5%", "minimum down with an FHA loan")],
  loans=["fha", "conv", "dpa", "reno", "va", "dscr", "self", "refi"],
  know=[FT_TAX,
        ("Rowhomes and older homes", "Much of Baltimore's housing is older. A renovation loan can roll repairs into your mortgage, and we'll flag inspection issues that could affect financing."),
        ("Property taxes", "Baltimore City's property tax rate is higher than the surrounding counties, so we include taxes in every payment estimate."),
        ("Investing in Baltimore", "We continue to offer DSCR financing in Baltimore and surrounding areas, so you can qualify on a rental's rent instead of your income.")],
  faqs=[("How much do I need to put down on a house in Baltimore?",
         "<p>As little as 3.5% with an FHA loan, 3% on a conventional loan for first-time buyers, or 0% with a VA loan. Down payment assistance can cover more of the cash you need.</p>"),
        ("Do first-time buyers in Maryland pay transfer tax?",
         "<p>First-time Maryland buyers who'll live in the home get a reduced state transfer tax of 0.25%, and the seller pays it. Local transfer and recordation taxes still apply unless your county offers its own exemption.</p>"),
        ("Can I finance a rowhome that needs work?",
         "<p>Yes. A renovation loan combines the purchase and the repairs in one mortgage. Homes with major safety issues may need repairs before closing, so share the inspection report with us.</p>"),
        ("Do you offer DSCR loans for Baltimore rentals?",
         "<p>Yes. A <a href=\"/dscr\">DSCR loan</a> qualifies you on the property's rent instead of your personal income, and works for single-family and 2–4 unit rentals across Baltimore.</p>"),
        ("What is the 2027 conforming loan limit in Baltimore?",
         "<p>$855,400 for a one-unit home in Baltimore City and Baltimore County. Loans above that are jumbo loans.</p>")],
  near=[("Ellicott City", "/ellicott-city-md-mortgage"), ("Eldersburg", "/eldersburg-md-mortgage")],
  places=["Baltimore", "Canton", "Fells Point", "Federal Hill", "Hampden", "Roland Park", "Towson", "Catonsville", "Dundalk", "Parkville"]),

 dict(slug="eldersburg-md-mortgage", es="Eldersburg", pre="in Eldersburg", short="elders", hi=False, name="Eldersburg", area="Eldersburg, MD", kind="City",
  title="Eldersburg Mortgage Lender: Sykesville Home Loans | Moxie",
  desc="Eldersburg and Sykesville home loans from a wholesale lender: conventional, FHA, VA, USDA and jumbo financing in Carroll County. Call 480.660.2518.",
  eyebrow="Eldersburg · Sykesville · Carroll County", h1a="Eldersburg", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance in Eldersburg, Sykesville and the rest of Carroll County, from new construction to homes on well and septic.",
  trust=["New construction", "Well and septic homes", "VA and USDA"],
  glance=[("County", "Carroll County"), ("2027 conforming limit", money(BASE_LIM)), ("First-time buyer transfer tax", "Seller pays"), ("Call us", PHONE)],
  stats=[(money(BASE_LIM), "2027 conforming loan limit in Carroll County"), ("0.25%", "state transfer tax for first-time Maryland buyers, paid by the seller"), ("0%", "down with a VA loan, or a USDA loan in eligible areas")],
  loans=["conv", "fha", "va", "usda", "jumbo", "dpa", "self", "refi"],
  know=[FT_TAX,
        ("Well and septic", "Many homes around Eldersburg aren't on public water and sewer. Plan for well and septic inspections, and a water test some loans require."),
        ("New construction", "Building or buying new? We can lock your rate for longer and work with the builder's timeline."),
        ("Room to grow", "Homes in Carroll County often have more land than closer to Baltimore. We'll check that the property type and acreage fit your loan.")],
  faqs=[("What is the 2027 conforming loan limit in Carroll County?",
         "<p>$855,400 for a one-unit home. Above that, we compare jumbo loans.</p>"),
        ("Can I buy a home with a well and septic system?",
         "<p>Yes. Most loans allow private wells and septic systems. Some, including FHA and VA, may require a water test or septic inspection, so plan for those in your timeline.</p>"),
        ("Can I use a USDA loan near Eldersburg?",
         "<p>Some parts of Carroll County may qualify. USDA eligibility depends on the address and your household income, so send us the property and we'll check.</p>"),
        ("Do first-time buyers in Maryland pay transfer tax?",
         "<p>First-time Maryland buyers who'll live in the home pay no state transfer tax: the rate drops to 0.25% and the seller pays it. Local transfer and recordation taxes still apply.</p>"),
        ("Do you finance new construction in Eldersburg?",
         "<p>Yes. We finance new homes from local builders and can offer longer rate locks to match your build schedule.</p>")],
  near=[("Ellicott City", "/ellicott-city-md-mortgage"), ("Baltimore", "/baltimore-md-mortgage")],
  places=["Eldersburg", "Sykesville", "Westminster", "Finksburg", "Woodbine", "Mount Airy", "Hampstead", "Carroll County"]),

 dict(slug="ellicott-city-md-mortgage", es="Ellicott&amp;nbsp;City", pre="in Ellicott City", short="ec", hi=False, name="Ellicott City", area="Ellicott City, MD", kind="City",
  title="Ellicott City Mortgage Lender: Howard County Loans | Moxie",
  desc="Ellicott City and Howard County home loans from a wholesale lender: conventional, jumbo, VA and doctor loans. 2027 limit $855,400. Call 480.660.2518.",
  eyebrow="Ellicott City · Howard County", h1a="Ellicott City", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance in Ellicott City and across Howard County, with jumbo, conventional and VA loans compared side by side.",
  trust=["Jumbo loans", "Move-up buyers", "Doctor loans"],
  glance=[("Howard County median (fall 2026)", "$633,000"), ("2027 conforming limit", money(BASE_LIM)), ("Room under the limit at the median", "$222,400"), ("Call us", PHONE)],
  stats=[("$633K", "median sale price in Howard County, September to November 2026"), (money(BASE_LIM), "2027 conforming loan limit in Howard County"), ("0.25%", "state transfer tax for first-time Maryland buyers, paid by the seller")],
  loans=["conv", "jumbo", "va", "doc", "fha", "self", "heloc", "refi"],
  know=[("Jumbo is common", "Many detached homes in Ellicott City sell above the $855,400 conforming limit. We compare jumbo lenders for you, so you see every option side by side."),
        ("Flood-prone areas", "Parts of historic Ellicott City and homes near streams are in flood zones. We check the flood map early so insurance is part of your budget."),
        ("Selling and buying", "Moving up within Howard County? Ask about options that help you buy before your current home sells."),
        FT_TAX],
  faqs=[("What is the 2027 conforming loan limit in Howard County?",
         "<p>$855,400 for a one-unit home. Loans above that are jumbo loans, which we compare across wholesale lenders.</p>"),
        ("How much do I need for a jumbo loan in Ellicott City?",
         "<p>Many jumbo programs start at 10% to 20% down, with a credit score of 680 or higher and several months of payments in reserve.</p>"),
        ("Do I need flood insurance in Ellicott City?",
         "<p>Only if the home is in a special flood hazard area, which includes parts of the historic district along the Patapsco River and its streams. We'll check the address for you.</p>"),
        ("Can I buy my next home before selling my current one?",
         "<p>Often, yes. Depending on your income and equity, you may qualify to carry both payments, or use a bridge loan or a HELOC on your current home for the down payment.</p>"),
        ("Do doctors get special mortgage options in Howard County?",
         "<p>Yes. Our <a href=\"/doctor-loans\">doctor loans</a> offer as little as 0% down and no PMI for physicians, dentists and other medical professionals.</p>")],
  near=[("Eldersburg", "/eldersburg-md-mortgage"), ("Baltimore", "/baltimore-md-mortgage")],
  places=["Ellicott City", "Columbia", "Clarksville", "Elkridge", "Marriottsville", "West Friendship", "Woodstock", "Howard County"]),
]
AZ_KNOW = {
 "tax": ("No transfer tax", "Arizona's constitution bans real estate transfer taxes. You'll pay a small recording fee instead, so closing costs run lower than in many states."),
 "cp": ("Community property", "Arizona is a community property state. If you're married, your spouse may need to sign some documents, and on FHA and VA loans their debts can count even if they're not on the loan."),
 "hoa": ("HOAs and solar", "Many Arizona homes have an HOA or leased solar panels. We review HOA dues and any solar lease or loan early, since both affect your payment and approval."),
 "dpa": ("Down payment help", "Arizona's HOME+PLUS program offers up to 4% toward the down payment or closing costs in every county, with income limits. Ask us whether it or another option fits you."),
}
AZ_TAX_FAQ = ("Is there a transfer tax when you buy a home in Arizona?",
  "<p>No. Arizona's constitution bans real estate transfer taxes. The county charges a small fee to record the deed, and your other closing costs still apply.</p>")
AZ_CP_FAQ = ("Does my spouse have to be on the loan in Arizona?",
  "<p>No, but Arizona is a community property state. Your spouse may need to sign certain closing documents, and on FHA and VA loans their monthly debts are counted even if they're not on the loan.</p>")
AZ_M = [
 dict(slug="arizona-mortgage", es="Arizona", pre="in Arizona", short="az", hi=False, st="AZ", name="Arizona", area="Arizona", kind="State",
  title="Arizona Mortgage Lender: Mesa-Based Home Loans | Moxie",
  desc="Arizona home loans from a Mesa-based wholesale lender, including self-employed loans without tax returns. FHA, VA, conventional and jumbo. 480.660.2518.",
  eyebrow="Arizona home loans · Based in Mesa", h1a="Arizona", h1b="mortgage&nbsp;lender",
  lede="Buy or refinance anywhere in Arizona with a wholesale lender headquartered in Mesa. We shop lenders for you and know the HOA, solar and new construction questions that come up here.",
  trust=["Headquartered in Mesa", "New construction", "VA loans"],
  glance=[("2027 conforming limit", money(BASE_LIM)), ("Phoenix metro median (2026)", "$464,000"), ("Tucson metro median (2026)", "$367,000"), ("Call us", PHONE)],
  stats=[(money(BASE_LIM), "2027 conforming loan limit in every Arizona county"), ("$0", "state or local transfer tax on Arizona home sales"), ("Up to 4%", "down payment help statewide through HOME+PLUS, with income limits")],
  loans=["conv", "fha", "va", "jumbo", "dpa", "nodoc", "dscr", "refi"],
  know=[AZ_KNOW["tax"], AZ_KNOW["cp"], AZ_KNOW["hoa"], AZ_KNOW["dpa"]],
  faqs=[("What is the conforming loan limit in Arizona for 2027?",
         "<p>$855,400 for a one-unit home in every Arizona county. Loans above that amount are jumbo loans.</p>"),
        AZ_TAX_FAQ, AZ_CP_FAQ,
        ("Is there down payment assistance in Arizona?",
         "<p>Yes. Arizona's HOME+PLUS program offers up to 4% of the loan amount toward the down payment or closing costs in every county, with income and credit requirements. Some cities and counties run their own programs too. Ask us which options fit you.</p>"),
        ("Is Moxie an Arizona lender?",
         "<p>Yes. Moxie is headquartered at 5559 S Sossaman Rd in Mesa. We lend across Arizona, including <a href=\"/phoenix-az-mortgage\">Phoenix and Maricopa County</a>, <a href=\"/mesa-az-mortgage\">Mesa</a> and <a href=\"/tucson-az-mortgage\">Tucson and Pima County</a>.</p>")],
  near=[("Mesa", "/mesa-az-mortgage"), ("Phoenix", "/phoenix-az-mortgage"), ("Tucson", "/tucson-az-mortgage")],
  places=["Phoenix", "Mesa", "Tucson", "Chandler", "Gilbert", "Scottsdale", "Tempe", "Glendale", "Peoria", "Flagstaff", "Prescott", "Yuma"]),

 dict(slug="mesa-az-mortgage", es="Mesa", pre="in Mesa", short="mesa", hi=False, st="AZ", name="Mesa", area="Mesa, AZ", kind="City",
  title="Mesa Mortgage Lender: Local Home Loans in Mesa, AZ | Moxie",
  desc="Mesa home loans from a lender headquartered in Mesa, including self-employed loans without tax returns. FHA, VA, conventional, jumbo and new builds.",
  eyebrow="Mesa, Arizona · Our home office", h1a="Mesa", h1b="mortgage&nbsp;lender",
  lede="We're headquartered in Mesa. Buy your first home, move up in East Mesa or build new in Eastmark, with a wholesale lender right down the road.",
  trust=["Headquartered in Mesa", "New construction", "First-time buyers"],
  glance=[("Our office", "5559 S Sossaman Rd"), ("Median sale price (Sept 2026)", "$427,000"), ("2027 conforming limit", money(BASE_LIM)), ("Call us", PHONE)],
  stats=[("$427K", "median sale price in Mesa, September 2026"), (money(BASE_LIM), "2027 conforming loan limit in Maricopa County"), ("3.5%", "minimum down with an FHA loan")],
  loans=["conv", "fha", "va", "dpa", "jumbo", "nodoc", "dscr", "refi"],
  know=[("Building new", "Builders in East Mesa and Eastmark often offer incentives if you use their lender. We'll compare their offer with ours so you can see the real cost."),
        AZ_KNOW["hoa"], AZ_KNOW["cp"], AZ_KNOW["tax"]],
  faqs=[("Where is Moxie's Mesa office?",
         "<p>Our headquarters is at 5559 S Sossaman Rd, Bldg 1, Ste 101, Mesa, AZ 85212. Call 480.660.2518 to talk with our team.</p>"),
        ("Should I use the builder's lender in Mesa?",
         "<p>Not automatically. Builder incentives can be worth it, but they sometimes come with a higher rate or fees. Get a quote from us too, and we'll compare both offers line by line before you decide.</p>"),
        ("How much do I need to put down on a house in Mesa?",
         "<p>As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. Arizona's HOME+PLUS program can help cover the down payment and closing costs.</p>"),
        ("What is the 2027 conforming loan limit in Mesa?",
         "<p>$855,400 for a one-unit home in Maricopa County. Loans above that are jumbo loans.</p>"),
        AZ_TAX_FAQ],
  near=[("All of Arizona", "/arizona-mortgage"), ("Phoenix", "/phoenix-az-mortgage"), ("Tucson", "/tucson-az-mortgage")],
  places=["Mesa", "East Mesa", "Eastmark", "Las Sendas", "Red Mountain", "Dobson Ranch", "Gilbert", "Queen Creek", "Chandler", "Apache Junction"]),

 dict(slug="phoenix-az-mortgage", es="Phoenix", pre="in Phoenix", short="phx", hi=False, st="AZ", name="Phoenix", area="Phoenix & Maricopa County", kind="City",
  title="Phoenix Mortgage Lender: Maricopa County Home Loans | Moxie",
  desc="Phoenix and Maricopa County home loans, including self-employed loans without tax returns. FHA, VA, conventional, jumbo and DSCR. Based in Mesa.",
  eyebrow="Phoenix · Maricopa County", h1a="Phoenix", h1b="mortgage&nbsp;lender",
  lede="From a condo in Midtown to a house in Scottsdale, Gilbert or Peoria, we shop wholesale lenders to finance your home anywhere in Maricopa County.",
  trust=["All of Maricopa County", "Jumbo loans", "VA loans"],
  glance=[("Metro median price (2026)", "$464,000"), ("2027 conforming limit", money(BASE_LIM)), ("3.5% down at the median", "$16,240"), ("Call us", PHONE)],
  stats=[("$464K", "median sale price in metro Phoenix, January to June 2026"), (money(BASE_LIM), "2027 conforming loan limit in Maricopa County"), ("0%", "down for eligible veterans with a VA loan")],
  loans=["conv", "fha", "va", "jumbo", "dpa", "dscr", "nodoc", "refi"],
  know=[AZ_KNOW["hoa"],
        ("Pools", "Pools are common here. Appraisers note whether the pool and its equipment are safe and working, so flag any issues from your inspection early."),
        ("Military families", "VA loans work well for families near Luke Air Force Base: 0% down and no monthly mortgage insurance."),
        AZ_KNOW["cp"]],
  faqs=[("How much do I need to put down on a house in Phoenix?",
         "<p>As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At the metro median of about $464,000, 3.5% down is about $16,240.</p>"),
        ("What is the 2027 conforming loan limit in Maricopa County?",
         "<p>$855,400 for a one-unit home. Loans above that are jumbo loans, which are common in Scottsdale, Paradise Valley and parts of Gilbert and Chandler.</p>"),
        ("Do you lend in Scottsdale, Chandler and Gilbert?",
         "<p>Yes. We lend across Maricopa County, including Phoenix, Scottsdale, Tempe, Chandler, Gilbert, Glendale, Peoria, Surprise and Queen Creek. Our office is in <a href=\"/mesa-az-mortgage\">Mesa</a>.</p>"),
        ("Can I buy a home with leased solar panels?",
         "<p>Yes, in most cases. The lender reviews the solar lease or loan, and the payment may count toward your debts. Send us the solar agreement early so it doesn't hold up closing.</p>"),
        AZ_TAX_FAQ],
  near=[("All of Arizona", "/arizona-mortgage"), ("Mesa", "/mesa-az-mortgage"), ("Tucson", "/tucson-az-mortgage")],
  places=["Phoenix", "Scottsdale", "Tempe", "Chandler", "Gilbert", "Glendale", "Peoria", "Surprise", "Goodyear", "Queen Creek", "Cave Creek"]),

 dict(slug="tucson-az-mortgage", es="Tucson", pre="in Tucson", short="tuc", hi=False, st="AZ", name="Tucson", area="Tucson & Pima County", kind="City",
  title="Tucson Mortgage Lender: Pima County Home Loans | Moxie",
  desc="Tucson and Pima County home loans, including self-employed loans without tax returns. FHA, VA, conventional, USDA and DPA options. Call 480.660.2518.",
  eyebrow="Tucson · Pima County", h1a="Tucson", h1b="mortgage&nbsp;lender",
  lede="From midtown Tucson to Oro Valley, Marana and Sahuarita, we shop wholesale lenders to finance your home anywhere in Pima County.",
  trust=["All of Pima County", "VA for military families", "First-time buyers"],
  glance=[("Metro median price (2026)", "$367,000"), ("2027 conforming limit", money(BASE_LIM)), ("3.5% down at the median", "$12,845"), ("Call us", PHONE)],
  stats=[("$367K", "median sale price in metro Tucson, January to June 2026"), (money(BASE_LIM), "2027 conforming loan limit in Pima County"), ("0%", "down with a VA loan, or a USDA loan in eligible areas")],
  loans=["conv", "fha", "va", "usda", "dpa", "dscr", "nodoc", "refi"],
  know=[("Military families", "VA loans work well for families at Davis-Monthan Air Force Base: 0% down and no monthly mortgage insurance."),
        ("Wells and septic", "Homes outside city limits, like parts of Vail and Picture Rocks, may have a well or septic system that needs extra inspections."),
        AZ_KNOW["hoa"], AZ_KNOW["cp"]],
  faqs=[("How much do I need to put down on a house in Tucson?",
         "<p>As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan or a USDA loan in eligible areas. At the metro median of about $367,000, 3.5% down is about $12,845.</p>"),
        ("Can I use a VA loan near Davis-Monthan Air Force Base?",
         "<p>Yes. Eligible veterans and active-duty service members can buy with 0% down and no monthly mortgage insurance anywhere in the Tucson area.</p>"),
        ("Are there USDA loans near Tucson?",
         "<p>Yes, in eligible rural areas outside the city. USDA loans need 0% down, but the home must be in an eligible area and your household income must be under the program's limit.</p>"),
        ("Can I finance a rental near the University of Arizona?",
         "<p>Yes. A <a href=\"/dscr\">DSCR loan</a> qualifies you on the property's rent instead of your personal income, and works for single-family and 2–4 unit rentals.</p>"),
        AZ_TAX_FAQ],
  near=[("All of Arizona", "/arizona-mortgage"), ("Mesa", "/mesa-az-mortgage"), ("Phoenix", "/phoenix-az-mortgage")],
  places=["Tucson", "Oro Valley", "Marana", "Sahuarita", "Vail", "Green Valley", "Catalina Foothills", "Rita Ranch", "Tanque Verde"]),
]
for _m in AZ_M: _m['src'] = {
  "arizona-mortgage": "Median prices: Redfin, metro Phoenix and Tucson, January to June 2026.",
  "mesa-az-mortgage": "Median price: Zillow, median sale price in Mesa, September 2026.",
  "phoenix-az-mortgage": "Median price: Redfin, metro Phoenix, January to June 2026.",
  "tucson-az-mortgage": "Median price: Redfin, metro Tucson, January to June 2026."}[_m['slug']]
M += AZ_M

SE = {'hawaii-mortgage': ('Hawaii runs on small business, from tour operators and contractors to Realtors and vacation rental hosts.', ['Business owners', 'Realtors and agents', 'Contractors and builders', 'Tourism and hospitality', 'Vacation rental hosts', '1099 and gig workers']), 'oahu-mortgage': ('From Honolulu business owners to contractors, Realtors and 1099 workers in Kapolei and West Oahu, we finance self-employed buyers across the island.', ['Small business owners', 'Realtors and agents', 'Contractors and trades', 'Tech and consultants', 'Restaurant and retail owners', '1099 workers']), 'maui-mortgage': ('Many Maui buyers own a business, build homes or work in tourism, and their tax returns rarely show what they really earn.', ['Business owners', 'Realtors and agents', 'Builders and contractors', 'Tourism and hospitality', 'Vacation rental owners', 'Consultants']), 'big-island-mortgage': ('From Kona tour operators to Hilo contractors and Waimea ranchers, plenty of Big Island buyers work for themselves.', ['Business owners', 'Contractors and builders', 'Farmers and ranchers', 'Tourism and hospitality', 'Realtors and agents', '1099 workers']), 'kauai-mortgage': ('Many Kauai buyers run their own business, build homes or work remotely as consultants, and their tax returns rarely show what they really earn.', ['Business owners', 'Realtors and agents', 'Builders and contractors', 'Tourism and hospitality', 'Vacation rental owners', 'Remote consultants']), 'baltimore-md-mortgage': ('From contractors and small business owners to rideshare drivers and 1099 healthcare workers, we finance self-employed buyers across Baltimore.', ['Small business owners', 'Contractors and trades', 'Rideshare and gig workers', '1099 healthcare workers', 'Realtors and agents', 'Investors']), 'eldersburg-md-mortgage': ('Carroll County has plenty of contractors, builders and small business owners, and their tax returns rarely show what they really earn.', ['Contractors and builders', 'Small business owners', 'Realtors and agents', 'Consultants', 'Sales professionals', '1099 workers']), 'ellicott-city-md-mortgage': ('Howard County is full of consultants, IT contractors and business owners whose write-offs make tax returns look smaller than their real income.', ['Business owners', 'Consultants and contractors', 'Tech and IT', 'Private practice doctors', 'Sales professionals', 'Realtors and agents'])}
DESC = {'hawaii-mortgage': 'Hawaii home loans on every island, including self-employed loans without tax returns. Conventional, VA, jumbo, condo and leasehold financing. 808.818.5618.', 'oahu-mortgage': 'Oahu and Honolulu home loans, including self-employed loans without tax returns. Condo, leasehold, VA and jumbo financing from a wholesale lender.', 'maui-mortgage': 'Maui home loans, including self-employed loans without tax returns. Conventional, jumbo, second home and condo financing. 2027 Maui limit $1,299,500.', 'big-island-mortgage': 'Big Island home loans in Kona, Hilo and Puna, including self-employed loans without tax returns. Conventional, VA, FHA and USDA. Call 808.818.5618.', 'kauai-mortgage': 'Kauai home loans in Lihue, Kapaa, Poipu and Princeville, including self-employed loans without tax returns. Jumbo, VA and condo financing.', 'baltimore-md-mortgage': 'Baltimore home loans, including self-employed loans without tax returns. FHA, conventional, VA, renovation and DSCR financing. Call 480.660.2518.', 'eldersburg-md-mortgage': 'Eldersburg and Sykesville home loans, including self-employed loans without tax returns. Conventional, FHA, VA, USDA and jumbo in Carroll County.', 'ellicott-city-md-mortgage': 'Ellicott City and Howard County home loans, including self-employed loans without tax returns. Conventional, jumbo, VA and doctor loans.'}
SE.update({'arizona-mortgage': ('Arizona runs on builders, contractors, Realtors and small business owners, and their tax returns rarely show what they really earn.', ['Contractors and builders', 'Realtors and agents', 'Small business owners', 'Solar and trades', 'Rideshare and gig workers', 'Investors']), 'mesa-az-mortgage': ('Mesa is home to us and to plenty of self-employed buyers, from East Valley contractors and builders to Realtors and small business owners.', ['Contractors and builders', 'Small business owners', 'Realtors and agents', 'Sales professionals', 'Tech and consultants', '1099 workers']), 'phoenix-az-mortgage': ('From Scottsdale business owners to Phoenix contractors, Realtors and 1099 tech workers, we finance self-employed buyers across Maricopa County.', ['Business owners', 'Realtors and agents', 'Contractors and trades', 'Tech and consultants', 'Rideshare and gig workers', 'Investors']), 'tucson-az-mortgage': ('From Tucson contractors and small business owners to 1099 healthcare workers and Realtors, we finance self-employed buyers across Pima County.', ['Small business owners', 'Contractors and trades', '1099 healthcare workers', 'Realtors and agents', 'Consultants', 'Investors'])})
exec(open('/home/claude/build/mnoh_data.py', encoding='utf-8').read())
exec(open('/home/claude/build/ca_data.py', encoding='utf-8').read())
exec(open('/home/claude/build/md_data.py', encoding='utf-8').read())
exec(open('/home/claude/build/nat_data.py', encoding='utf-8').read())
exec(open('/home/claude/build/top_data.py', encoding='utf-8').read())
SE_OPTS = [
 ("Bank statement loans", "Qualify on 12 or 24 months of personal or business bank deposits. No tax returns needed.", "/nonqm"),
 ("1099 loans", "Paid on 1099s? Qualify on what your 1099s show, not what's left after write-offs.", "/nonqm"),
 ("P&amp;L loans", "Qualify with a profit and loss statement prepared by your CPA or tax preparer.", "/nonqm"),
 ("Asset-based loans", "Qualify on your savings, investments and retirement accounts instead of income.", "/nonqm"),
 ("DSCR loans", "Buying a rental? Qualify on the property's rent instead of your income.", "/dscr"),
]
SE_NODOC = ("No doc loans", "No income documents at all. Qualify on your credit, your assets and the home.", "/no-doc-loans")
SE_CALC = ("Self-employed income calculator", "See how lenders may count your self-employed income before you apply.", "/self-employed-calculator")
for _m in M:
    _m.setdefault('st', 'HI' if _m['hi'] else 'MD')
    _m['desc'] = DESC.get(_m['slug'], _m['desc'])
    _m['loans'] = ['self'] + [k for k in _m['loans'] if k != 'self'][:7]
    _m['trust'] = ['Self-employed loans'] + _m['trust']
    _m['faqs'] = _m['faqs'][:1] + [
      (f"Can I get a mortgage {_m['pre']} if I'm self-employed?",
       f"<p>Yes. Self-employed buyers {_m['pre']} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Most programs look for two years in business, and some accept one. See all <a href=\"/nonqm\">self-employed loan options</a>.</p>"),
      (f"What do self-employed buyers {_m['pre']} need to apply?",
       "<p>Usually 12 or 24 months of personal or business bank statements, proof that you're in business (such as a business license, CPA letter or website) and savings for the down payment and reserves. Credit, down payment and reserve requirements vary by program, so we compare them across lenders for you.</p>")] + _m['faqs'][1:]

STATE_NAME = {'HI': 'Hawaii', 'MD': 'Maryland', 'AZ': 'Arizona', 'MN': 'Minnesota', 'OH': 'Ohio', 'CA': 'California', 'FL': 'Florida', 'TX': 'Texas',
              'WA': 'Washington', 'VA': 'Virginia', 'DC': 'District of Columbia', 'NC': 'North Carolina', 'CO': 'Colorado', 'TN': 'Tennessee', 'UT': 'Utah'}
ST_HUB = {'HI': ('Hawaii', '/hawaii-mortgage'), 'AZ': ('Arizona', '/arizona-mortgage'), 'MN': ('Minnesota', '/minnesota-mortgage'), 'OH': ('Ohio', '/ohio-mortgage'), 'CA': ('Silicon Valley', '/silicon-valley-mortgage'), 'MD': ('Maryland', '/maryland-mortgage'),
          'FL': ('Florida', '/florida-mortgage'), 'TX': ('Texas', '/texas-mortgage'), 'WA': ('Washington State', '/washington-mortgage'), 'VA': ('Virginia', '/virginia-mortgage'),
          'NC': ('North Carolina', '/north-carolina-mortgage'), 'CO': ('Colorado', '/colorado-mortgage'), 'TN': ('Tennessee', '/tennessee-mortgage'), 'UT': ('Utah', '/utah-mortgage')}
NO_NODOC = ('MD', 'MN', 'OH', 'CA', 'WA', 'DC')
NODOC_RULES = {'TX': 'Texas', 'CO': 'Colorado'}
SE_GUIDE = {'DC': ('/nonqm', 'Full guide: self-employed loans&nbsp;→')}
STATE_NAME.update({'NJ': 'New Jersey', 'PA': 'Pennsylvania', 'GA': 'Georgia', 'CT': 'Connecticut', 'MT': 'Montana'})
ST_HUB.update({'NJ': ('New Jersey', '/new-jersey-mortgage'), 'PA': ('Pennsylvania', '/pennsylvania-mortgage'), 'GA': ('Georgia', '/georgia-mortgage'),
               'CT': ('Connecticut', '/connecticut-mortgage'), 'MT': ('Montana', '/montana-mortgage')})
NO_NODOC = NO_NODOC + ('PA',)
NODOC_RULES.update({'CT': 'Connecticut'})
M += DOC_M
TECH_CARDS = [
 ("RSUs", "Vested RSUs in a publicly traded company can count as income, usually after 12 months of history at your current employer and with at least three more years on your vesting schedule."),
 ("Bonuses", "Annual bonuses usually count once you have a two-year history with them. With a strong file, a shorter history can work."),
 ("ESPP and vested stock", "Shares you already own can fund your down payment or count as reserves. If you sell, we'll document the sale and the deposit."),
 ("Starting a new job", "Relocating for a new role? Many programs let you close on a signed offer letter before your first paycheck."),
 ("H-1B and other visas", "If you have a valid work visa and a Social Security number, you can get a conventional loan on the same terms as a U.S. citizen."),
 ("Stock-rich, salary-light", "Founders and early employees can qualify on investment balances with an asset-based loan, instead of salary."),
]
TECH_CSS = ".mxp .lc-tech{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:28px}.mxp .lc-tech .mx-card{padding:22px 20px !important}.mxp .lc-tech h3{font-size:19px !important}@media (max-width:980px){.mxp .lc-tech{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:620px){.mxp .lc-tech{grid-template-columns:1fr}}"

def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s.replace('</p><p>', ' ')))).strip().replace(' .', '.').replace(' ,', ',')

def tie(m):
    inner = m.group(3)
    if '<' in inner or ' ' not in inner.strip(): return m.group(0)
    a, b = inner.rstrip().rsplit(' ', 1)
    if len(a.rsplit(' ', 1)[-1] + b) > 16: return m.group(0)
    return f'<{m.group(1)}{m.group(2)}>{a}&nbsp;{b}</{m.group(1)}>'

LOC_CSS = """
.mxp .lc-se{background:linear-gradient(135deg,#0E2A47 0%,#061A30 60%,#020215 100%);color:#fff}
.mxp .lc-se .mx-eyebrow{color:#7FDCEC !important}
.mxp .lc-se .mx-h2{color:#fff !important}
.mxp .lc-se .lc-se-lede{color:#D7E6EE !important;max-width:820px;margin-top:12px !important;font-size:18px;line-height:1.55}
.mxp .lc-who{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:22px}
.mxp .lc-who b{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#7FDCEC;margin-right:6px}
.mxp .lc-who span{padding:7px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.05);font-size:14px;font-weight:700;color:#fff;margin:0 !important}
.mxp .lc-seg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:28px}
.mxp .lc-seg a{display:flex;flex-direction:column;min-width:0;text-decoration:none !important;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:22px 20px;transition:background .2s,border-color .2s}
.mxp .lc-seg a:hover{background:rgba(255,255,255,.1);border-color:#1C97AE}
.mxp .lc-seg h3{margin:0 0 6px !important;font-size:19px;color:#fff !important;text-wrap:balance}
.mxp .lc-seg p{margin:0 0 12px !important;color:#C9DCE5 !important;flex:1;overflow-wrap:anywhere}
.mxp .lc-seg span{font-weight:800;color:#7FDCEC}
@media (max-width:980px){.mxp .lc-seg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.mxp .lc-seg{grid-template-columns:1fr}}
.mxp .lc-se .mx-btns{margin-top:28px}
.mxp .lc-jump{display:inline-block;margin:18px 0 8px;font-weight:800;color:#7FDCEC !important;text-decoration:none !important;border-bottom:2px solid rgba(127,220,236,.4)}
.mxp .lc-jump:hover{border-color:#7FDCEC}
.mxp .lc-rev{font-size:14px;color:#5B7085;margin-top:18px !important}
.mxp .lc-h1,.mxp .mx-h2,.mxp .lc-loans h3,.mxp .ss-tips h3,.mxp .ss-ways h3,.mxp .mx-faq h3{text-wrap:balance}
.mxp .lc-card{left:50%;top:50%;width:min(400px,92%);transform:translate(-50%,-50%);padding:24px 26px !important}
.mxp .lc-card small{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#7FDCEC;margin-bottom:6px}
.mxp .lc-pin{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800;color:#fff;margin-bottom:10px}
.mxp .lc-pin i{width:34px;height:34px;border-radius:10px;background:#1C97AE;display:grid;place-items:center;font-style:normal;flex:none}
.mxp .lc-pin i svg{width:18px;height:18px}
.mxp .lc-dl{margin:0 !important;padding:0 !important}
.mxp .lc-dl div{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 12px;padding:11px 0;border-top:1px solid rgba(255,255,255,.12)}
.mxp .lc-dl dt{font-size:14px;color:#C9DCE5;margin:0}
.mxp .lc-dl dd{font-size:17px;font-weight:800;color:#fff;margin:0;white-space:nowrap}
.mxp .lc-dl a{color:#fff !important;text-decoration:none}
@media (max-width:980px){.mxp .lc-card{grid-column:1/-1;transform:none !important;left:auto;top:auto}}
.mxp .lc-loans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:28px}
.mxp .lc-loans .mx-card{display:flex;flex-direction:column}.mxp .lc-loans h3{font-size:18px !important}.mxp .lc-loans .mx-card{padding:22px 20px !important}.mxp .lc-loans .mx-card p{flex:1}
@media (max-width:1100px){.mxp .lc-loans{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.mxp .lc-loans{grid-template-columns:1fr}}
.mxp .lc-isl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:28px}
.mxp .lc-isl a{display:block;text-decoration:none !important;color:inherit !important;background:#fff;border:1px solid #E1EAF0;border-radius:20px;padding:22px;box-shadow:0 8px 24px rgba(14,42,71,.06);transition:transform .2s,box-shadow .2s}
.mxp .lc-isl a:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(14,42,71,.12)}
.mxp .lc-isl h3{margin:0 0 4px !important;font-size:21px}
.mxp .lc-isl .lc-m{font-size:26px;font-weight:800;color:#127C8F;margin:10px 0 2px}
.mxp .lc-isl span{display:block;font-size:14px;color:#5B7085}
@media (max-width:1100px){.mxp .lc-isl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.mxp .lc-isl{grid-template-columns:1fr}}
@media (min-width:1101px){.mxp .lc-isl3{grid-template-columns:repeat(3,minmax(0,1fr))}}
.mxp .lc-near{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.mxp .lc-near a{display:inline-flex;align-items:center;padding:10px 16px;border-radius:999px;border:1px solid #CFE0E8;background:#fff;font-weight:700;color:#0E2A47 !important;text-decoration:none !important}
.mxp .lc-near a:hover{border-color:#1C97AE;color:#127C8F !important}
.mxp .lc-areas{color:#5B7085;margin-top:14px !important}
.mxp .ss-tips li{background:#fff !important;-webkit-backdrop-filter:none;backdrop-filter:none;border:1px solid #E1EAF0 !important;box-shadow:0 8px 24px rgba(14,42,71,.06)}
"""
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>'
TIP_IC = [ICON['home'], ICON['grid'], ICON['shield'], ICON['pct']]

def build(m):
    page, root = m['slug'], 'mx-loc-' + m['short']
    path = '/' + page
    tel, ph = (HI_TEL, HI_PHONE) if m['hi'] else (PHONE_TEL, PHONE)
    cta = lambda pos, text, cls='mx-btn mx-btn-p': f'<a class="{cls}" data-cta="{pos}" href="{APPLY}?src={page}_{pos}">{text}</a>'
    call = lambda pos, cls='mx-btn mx-btn-o', pre='Call ': f'<a class="{cls}" data-call="{pos}" href="tel:{tel}">{pre}{ph}</a>'
    glance = ''.join(f'<div><dt>{a}</dt><dd>{f"<a data-call=\"card\" href=\"tel:{tel}\">{b}</a>" if b == ph else b}</dd></div>' for a, b in m['glance'])
    stats = ''.join(f'<li><b>{v}</b><span>{l}</span></li>' for v, l in m['stats'])
    loans = ''.join(f'<div class="mx-card"><h3>{LOANS[k][0]}</h3><p>{LOANS[k][1]}</p><a class="mx-more" href="{LOANS[k][2]}">Learn more →</a></div>' for k in m['loans'])
    tips = ''.join(f'<li><span class="ss-tip-ic">{TIP_IC[i % 4]}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, (h, p) in enumerate(m['know']))
    near = ''.join(f'<a href="{u}">{n}</a>' for n, u in m['near'])
    areas = ', '.join(m['places'][:-1]) + (' and ' + m['places'][-1] if len(m['places']) > 1 else m['places'][0])
    team = 'our Hawaii loan team' if m['hi'] else 'our team'
    isl = ''
    if m.get('islands'):
        cards = [("Oahu", "Honolulu County", HI_MED['oahu'], "/oahu-mortgage"), ("Maui", "Maui County", HI_MED['maui'], "/maui-mortgage"),
                 ("Kauai", "Kauai County", HI_MED['kauai'], "/kauai-mortgage"), ("Big Island", "Hawaii County", HI_MED['big'], "/big-island-mortgage")]
        isl = f"""
<section class="mx-sec" aria-labelledby="lc-isl">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">By island</p>
    <h2 id="lc-isl" class="mx-h2">Home prices across Hawaii</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">Median single-family sale prices, October 2026. Choose an island for local loan options.</p>
    <div class="lc-isl ss-rv">{''.join(f'<a href="{u}"><h3>{n}</h3><span>{c}</span><div class="lc-m">{money(v)}</div><span>median single-family price</span></a>' for n, c, v, u in cards)}</div>
  </div>
</section>"""
    if m.get('cards'):
        isl = f"""
<section class="mx-sec" aria-labelledby="lc-isl">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">By city</p>
    <h2 id="lc-isl" class="mx-h2">{m['cards_title']}</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">{m['cards_note']}</p>
    <div class="lc-isl lc-isl3 ss-rv">{''.join(f'<a href="{u}"><h3>{n}</h3><span>{c}</span><div class="lc-m">{v}</div><span>median sale price</span></a>' for n, c, v, u in m['cards'])}</div>
  </div>
</section>"""
    bg = ['mx-soft', ''] if isl else ['', 'mx-soft']
    se_lede, who = SE[page] if not m.get('doc') else ('', [])
    _nd = SE_NODOC if m['st'] not in NODOC_RULES else ("No doc loans", f"No income documents. {NODOC_RULES[m['st']]} adds some state-specific rules, which we'll walk you through.", "/no-doc-loans")
    opts = SE_OPTS + [SE_CALC if m['st'] in NO_NODOC else _nd]
    _sg = SE_GUIDE.get(m['st'], ('/self-employed-loans-' + STATE_NAME.get(m['st'], '').lower().replace(' ', '-'), f"Full guide: self-employed loans in {STATE_NAME.get(m['st'], '')}&nbsp;→"))
    se = f"""
<section id="lc-se" class="mx-sec lc-se" aria-labelledby="lc-se-h">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Self-employed home loans</p>
    <h2 id="lc-se-h" class="mx-h2">Self-employed? Buy {m['pre']} without tax&nbsp;returns</h2>
    <p class="lc-se-lede">{se_lede} Instead of tax returns, you can qualify on bank deposits, 1099s, a profit and loss statement or your assets.</p>
    <div class="lc-who"><b>Who we help</b>{''.join(f'<span>{w}</span>' for w in who)}</div>
    <div class="lc-seg ss-rv">{''.join(f'<a href="{u}"><h3>{h}</h3><p>{p}</p><span>Learn more →</span></a>' for h, p, u in opts)}</div>
    <div class="mx-btns">{cta('se', 'See if you qualify')}<a class="mx-btn mx-btn-w" data-cta="se_calc" href="/self-employed-calculator">Self-employed calculator</a></div>
    <a class="lc-jump" href="{_sg[0]}">{_sg[1]}</a>
  </div>
</section>"""
    if m.get('doc'):
        d = m['doc']
        se = f"""
<section id="lc-doc" class="mx-sec lc-se" aria-labelledby="lc-doc-h">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">{d['eyebrow']}</p>
    <h2 id="lc-doc-h" class="mx-h2">{d['h2']}</h2>
    <p class="lc-se-lede">{d['lede']}</p>
    <div class="lc-who"><b>{d['who_h']}</b>{''.join(f'<span data-mx-noi18n>{w}</span>' for w in d['meds'])}</div>
    <div class="lc-seg ss-rv">{''.join(f'<a href="{u}"><h3>{h}</h3><p>{p}</p><span>Learn more →</span></a>' for h, p, u in d['cards'])}</div>
    <div class="mx-btns">{cta('doc', 'See if you qualify')}<a class="mx-btn mx-btn-w" data-cta="doc_guide" href="/doctor-loans">Doctor loan guide</a></div>
    <a class="lc-jump" href="/doctor-loans">{d['guide']}</a>
  </div>
</section>"""
    tech = ''
    if m.get('tech'):
        tech = f"""
<section id="lc-tech" class="mx-sec" aria-labelledby="lc-tech-h">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Tech compensation</p>
    <h2 id="lc-tech-h" class="mx-h2">Paid in RSUs? Here's how lenders count&nbsp;it</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:780px">{m['tech']}</p>
    <div class="lc-tech ss-rv">{''.join(f'<div class="mx-card"><h3>{h}</h3><p>{p}</p></div>' for h, p in TECH_CARDS)}</div>
    <div class="mx-btns" style="margin-top:26px">{cta('tech', 'Get pre-approved')}<a class="mx-btn mx-btn-o" data-cta="tech_guide" href="/tech-employee-mortgage">Tech pay loan guide</a></div>
  </div>
</section>"""
    md_note = m.get('note') or {'MD': ' Maryland transfer tax rules from the Annotated Code of Maryland.', 'AZ': ' Arizona transfer tax: Arizona Constitution, Art. IX, Sec. 24.',
               'MN': ' Minnesota deed and mortgage registry tax rates from the Minnesota Department of Revenue; down payment programs from Minnesota Housing.',
               'OH': ' Ohio conveyance fee rates from Ohio Revised Code 319.54 and 322.02; down payment programs from the Ohio Housing Finance Agency.',
               'CA': ' Transfer tax rates from the cities of San Jose and Mountain View and county recorders; RSU rules from the Fannie Mae and Freddie Mac guides.'}.get(m['st'], '')
    src = m.get('src') or ('Median prices: October 2026 single-family medians from local MLS and title company reports.' if m['hi']
           else 'Median prices: Redfin, three months ending November 2026.')
    body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{LOC_CSS.strip()}{TECH_CSS if tech else ''}</style>
<section class="ss-hero" aria-labelledby="lc-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow">{m['eyebrow']}</p>
      <h1 id="lc-h1" class="ss-h1 lc-h1" data-es="{m.get('h1es') or ('Prestamista hipotecario en&nbsp;<span class=&quot;ss-grad&quot;>' + m['es'] + '</span>')}"><span class="ss-grad">{m['h1a']}</span> {m['h1b']}</h1>
      <p class="ss-lede">{m['lede']}</p>
      <div class="mx-btns">{cta('hero', 'Get pre-approved')}{call('hero', 'mx-btn mx-btn-w')}</div>
      {('<a class="lc-jump" href="#lc-doc" data-cta="doc_jump">' + m['doc']['jump'] + '</a>') if m.get('doc') else ('<a class="lc-jump" href="#lc-tech" data-cta="tech_jump">Paid in RSUs? See how they count&nbsp;↓</a>' if tech else '<a class="lc-jump" href="#lc-se" data-cta="se_jump">Self-employed? Skip the tax returns&nbsp;↓</a>')}
      <p class="ss-trust">{''.join(f'<span>{t}</span>' for t in m['trust'])}</p>
    </div>
    <div class="ss-stage">
      <div class="ss-card lc-card"><small>At a glance</small><div class="lc-pin"><i>{PIN}</i><span>{m['area']}</span></div>
        <dl class="lc-dl">{glance}</dl>
      </div>
    </div>
  </div>
</section>

<section class="ss-band ss-band-soft" aria-label="{m['name'][0].upper() + m['name'][1:]} market highlights">
  <div class="mx-wrap" style="flex-direction:column;align-items:stretch">
    <ul class="ss-stats ss-rv">{stats}</ul>
  </div>
</section>
{tech}
{se}
{isl}
<section class="mx-sec {bg[0]}" aria-labelledby="lc-loans">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Loan options</p>
    <h2 id="lc-loans" class="mx-h2">Home loans {m['pre']}</h2>
    <p class="mx-muted" style="margin-top:10px !important;max-width:760px">As a wholesale lender, we compare programs from many lenders for every loan, so you're not stuck with one bank's rates or rules.</p>
    <div class="lc-loans ss-rv">{loans}</div>
  </div>
</section>

<section class="mx-sec {bg[1]}" aria-labelledby="lc-know">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Local know-how</p>
    <h2 id="lc-know" class="mx-h2">Buying {m['pre']}: what to know</h2>
    <ul class="ss-tips ss-rv">{tips}</ul>
  </div>
</section>

<section class="mx-sec {bg[0]}" aria-labelledby="lc-how">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">How it works</p>
    <h2 id="lc-how" class="mx-h2">From pre-approval to keys</h2>
    <div class="ss-ways ss-rv">
      <article class="mx-card"><span class="ss-num">01</span><h3>Get pre-approved</h3><p>Apply online, or call {team} at {ph}. You'll know your budget before you tour.</p></article>
      <article class="mx-card"><span class="ss-num">02</span><h3>Compare your options</h3><p>We price your loan across wholesale lenders and walk you through the payment, cash to close and trade-offs.</p></article>
      <article class="mx-card"><span class="ss-num">03</span><h3>Close with confidence</h3><p>We keep you, your agent and escrow updated from offer to closing day.</p></article>
    </div>
  </div>
</section>

<section class="mx-sec {bg[1]}" aria-labelledby="lc-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div>
      <p class="mx-eyebrow">FAQs</p>
      <h2 id="lc-faq" class="mx-h2">{m.get('faqh') or (m['name'][0].upper() + m['name'][1:] + ' mortgage&nbsp;questions')}</h2>
      <p class="mx-muted" style="margin-top:14px !important">Don't see yours? Call {call('faq', 'mx-nowrap', '')}.</p>
      <p class="lc-rev">Reviewed by Robert Lucido Jr., Founder, NMLS #2549484. Scotsman Guide Top Originator and 40 Under 40 Top Emerging Star. Updated December&nbsp;2026.</p>
    </div>
    {faq_details(m['faqs'])}
  </div>
</section>

<section class="mx-sec {bg[0]}" aria-labelledby="lc-near">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">Areas we serve</p>
    <h2 id="lc-near" class="mx-h2">Nearby markets</h2>
    <p class="mx-muted lc-areas">We help buyers in {areas}.</p>
    <div class="lc-near">{near}<a href="/loanoptions">All loan options</a></div>
  </div>
</section>

<section class="mx-sec" aria-labelledby="lc-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta">
      <div style="flex:1 1 420px">
        <h2 id="lc-cta" class="mx-h2" style="color:#fff">Ready to buy {m['pre']}?</h2>
        <p>Get pre-approved and see what you can afford.</p>
      </div>
      <div class="mx-btns">{cta('cta', 'Get pre-approved')}{call('cta', 'mx-btn mx-btn-w')}</div>
    </div>
    <div class="mx-fineprint mx-fine">
      <p>{src} 2027 conforming loan limits from the FHFA.{md_note} Programs, limits and requirements can change. This is not a commitment to lend; all loans are subject to credit approval.</p>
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
    hub = m['hub'] if 'hub' in m else ST_HUB.get(m['st'])
    hi_crumb = [{"@type": "ListItem", "position": 2, "name": hub[0], "item": SITE + hub[1]}] if hub and path != hub[1] else []
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}] + hi_crumb
    crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": m['area'], "item": SITE + path})
    region = m['st']
    graph = [ORG,
      {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": m['title'], "description": m['desc'],
       "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
       "about": [{"@id": SITE + path + "#service"}, {"@id": SITE + path + "#self-employed"}], "inLanguage": "en-US", "breadcrumb": {"@id": SITE + path + "#breadcrumb"}, "dateModified": DATE,
       "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".lc-se-lede"]},
       "lastReviewed": DATE, "reviewedBy": {"@type": "Person", "name": "Robert Lucido Jr.", "jobTitle": "Founder & Managing Director",
         "worksFor": {"@id": SITE + "/#org"}, "identifier": "NMLS #2549484",
         "award": ["Scotsman Guide Top Originator", "Scotsman Guide 40 Under 40 Top Emerging Stars (2026)"]}},
      {"@type": "Service", "@id": SITE + path + "#service", "serviceType": "Mortgage lending", "name": plain(m['h1a']) + " home loans",
       "provider": {"@id": SITE + "/#org"}, "url": SITE + path, "telephone": "+1-" + ph.replace('.', '-'),
       "areaServed": [{"@type": "AdministrativeArea" if m['kind'] != "City" else "City", "name": p.replace('the ', ''),
                       "containedInPlace": {"@type": "State", "name": STATE_NAME[m['st']]}} for p in m['places']]},
      {"@type": "Service", "@id": SITE + path + "#self-employed", "serviceType": "Self-employed mortgage loans",
       "name": "Self-employed home loans " + m['pre'], "description": "Bank statement, 1099, P&L, asset-based and DSCR loans for self-employed borrowers " + m['pre'] + ".",
       "provider": {"@id": SITE + "/#org"}, "url": SITE + path + "#lc-se", "audience": {"@type": "Audience", "audienceType": "Self-employed borrowers"},
       "areaServed": {"@type": "State", "name": STATE_NAME[m['st']]}},
      {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": crumbs},
      faq_schema([(q, plain(a)) for q, a in m['faqs']])]
    if m.get('tech'):
        graph[1]["about"].append({"@id": SITE + path + "#tech"})
        graph.insert(4, {"@type": "Service", "@id": SITE + path + "#tech", "serviceType": "Mortgage loans for tech employees",
          "name": "RSU and tech pay home loans " + m['pre'], "description": "Home loans that count vested RSUs, bonuses and stock for tech employees " + m['pre'] + ".",
          "provider": {"@id": SITE + "/#org"}, "url": SITE + path + "#lc-tech", "audience": {"@type": "Audience", "audienceType": "Technology employees"},
          "areaServed": {"@type": "State", "name": STATE_NAME[m['st']]}})
    out = wrap(root, body, script, jsonld(graph), f'{m["area"].upper()} LOCAL PAGE ({path})')
    out = out.replace(f'<div class="mxp" id="{root}">', f'<div class="mxp ss-js" id="{root}">', 1)
    fn = f'/home/claude/build/out/moxie-local-{page}-embed.html'
    open(fn, 'w', encoding='utf-8').write(out)
    print(f'{page:28} {root:15} {len(out)//1024:3} KB | title {len(m["title"])} | desc {len(m["desc"])}')
    return root, fn

if __name__ == '__main__':
    for m in M: build(m)
