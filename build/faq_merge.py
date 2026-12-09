"""One-time merge: fold every page's FAQs into the FAQs page (work/faq.json), removing duplicates.
Sources: the existing faq.json, page embeds' FAQ data (/tmp/cands.json), live pages built elsewhere (/tmp/live_faqs.json),
and the doctor / no doc page sources (physician_us.py, physician.py, nodoc.py) for exact answers with links.
"""
import json, re, html, sys, importlib, io, contextlib, shutil
sys.path.insert(0, '/home/claude/build')

SRC = '/home/claude/work/faq.json'
import os
BK = '/home/claude/work/faq.before-merge.json'
if not os.path.exists(BK): shutil.copy(SRC, BK)
old = json.load(open(BK, encoding='utf-8'))
EX = {it['q']: it for c in old for it in c['items']}
cands = json.load(open('/tmp/cands.json'))
PAGE = {}
for src, q, a in cands: PAGE.setdefault(q, {})[src] = a
for d in json.load(open('/tmp/live_faqs.json')): PAGE.setdefault(d['q'], {})[d['p'].strip('/')] = d['a']

def P(t, href=None, lt=None):
    b = {'k': 'p', 't': t}
    if href: b['link'] = {'href': href, 't': lt}
    return b
def UL(*items): return [{'k': 'ul', 't': t} for t in items]
def ex(q): return EX[q]['blocks']
def pg(q, src=None):
    d = PAGE[q]; return d[src] if src else next(iter(d.values()))
def item(q, blocks): return {'q': q, 'blocks': blocks}

TWO_LINKS = {'Buying a rental or a non-warrantable condo instead? See our <a href="/dscr">DSCR loans</a> and <a href="/nonwarrantable">non-warrantable condo loans</a>.':
    [('Buying a rental instead? See our {link}.', '/dscr', 'DSCR loans'), ('Buying a non-warrantable condo? See our {link}.', '/nonwarrantable', 'non-warrantable condo loans')]}
def from_html(h):
    """<p>…</p> paragraphs (one link max each) -> blocks."""
    out = []
    for p in re.findall(r'<p>(.*?)</p>', h, flags=re.S):
        if p in TWO_LINKS: out += [P(*x) for x in TWO_LINKS[p]]; continue
        assert p.count('<a ') <= 1, p
        m = re.search(r'<a href="([^"]+)">(.*?)</a>', p)
        if m:
            t = p[:m.start()] + '{link}' + p[m.end():]
            out.append(P(html.unescape(t), m.group(1), html.unescape(m.group(2))))
        else:
            out.append(P(html.unescape(p)))
    return out
def load_faqs(mod):
    with contextlib.redirect_stdout(io.StringIO()):
        m = importlib.import_module(mod)
    return {q: from_html(a) for q, a in m.FAQS}
DOC = load_faqs('physician_us'); HI = load_faqs('physician'); ND = load_faqs('nodoc')

def keep(cat, *qs): return [item(q, ex(q)) for q in qs]

C = []
# 1. Moxie Mortgage --------------------------------------------------------------
C.append({'name': 'Moxie Mortgage', 'items': [
  item('What is Moxie Mortgage?', [P('Moxie Mortgage is a wholesale lender and full-service lending division of NEXA Lending, NMLS #1660690. We offer thousands of loan products at wholesale pricing, cut out the middlemen, and pass those savings on to you, the client.')]),
  item('Who founded Moxie Mortgage?', [P(pg('Who founded Moxie Mortgage?'))]),
  item('What kind of lender is Moxie Mortgage?', [
      P('Moxie is a nationwide correspondent lender. It combines the control and organization of a direct lender with the flexibility and product depth of wholesale lending, with access to over 300 investors at wholesale pricing.'),
      P('A correspondent lender funds its own mortgage loans and partners with large wholesale investors who assume the loan after closing. That gives Moxie clients the full range of loan options under one roof, with a streamlined approval process.')]),
  item('What is a wholesale mortgage?', [P("A wholesale mortgage is like an insider price for your home loan. Big banks and retail lenders add markups to pay for offices, managers, and ads. A wholesale lender like Moxie Mortgage skips the retail markup, shops 300+ lenders for the best deal, and passes the savings to the borrower.")]),
  item('Do wholesale lenders have more loan options than big banks?', [P(pg('Do wholesale lenders have more loan options than big banks?'))]),
  item('What states does Moxie Mortgage lend in?', ex('What states does Moxie Mortgage lend in?')),
  item('How does Moxie Mortgage offer lower rates?', [
      P("Moxie Mortgage was created to make homeownership more affordable. As a wholesale lender, we skip much of the branch, middleman and marketing overhead built into retail lenders' rates, and we compare more than 300 wholesale investors to find the best price for each borrower."),
      P('See the results in our {link}.', '/rate-study', 'rate study')]),
  item("How much lower are Moxie Mortgage's rates than Rocket Mortgage's?", [P(pg('How much lower are Moxie Mortgage’s rates than Rocket Mortgage’s?').replace('’', "'"))]),
  item("Were Moxie's rates lower every time?", [P(pg('Were Moxie’s rates lower every time?').replace('’', "'"))]),
  item('What loan scenario did the rate study compare?', [P(pg('What loan scenario did the study compare?'))]),
  item('How much could a 0.688% lower rate save me?', [P(pg('How much could a 0.688% lower rate save me?'))]),
  item('Where can I see the rate study data?', [P("Every week in the study is listed in our {link}, with Moxie's and Rocket Mortgage's rates for each loan type.", '/rate-study', 'rate study')]),
  item('How much can you save with a wholesale lender?', [P(pg('How much can you save with a wholesale lender?'))]),
  item('How fast can Moxie Mortgage close a loan?', ex('How fast can Moxie Mortgage close a loan?') + [P('Wholesale lenders like Moxie skip the red tape and long turn times of large retail banks.')]),
] + keep(None, 'Can I work with Moxie Mortgage as a real estate agent?', 'Does Moxie help buyers with low credit?',
         'Does Moxie Mortgage work with investors?', 'How do I get started with Moxie Mortgage?', 'What fees does Moxie charge?')})

# 2. General -----------------------------------------------------------------------
closing = [P('Closing costs are one-time fees paid at closing that typically range from 2% to 5% of the purchase price. Common closing costs include:')] + \
    [b for b in ex("What's included in closing costs?") if b['k'] != 'p']
C.append({'name': 'General', 'items': keep(None, 'What is a mortgage?', 'How does a mortgage work?', 'What is included in my monthly mortgage payment?') + [
  item('What are closing costs?', closing),
] + keep(None, 'Can I pay off my mortgage early?', 'What happens if I miss a mortgage payment?', 'What is an escrow account?') + [
  item('What are property taxes?', [P('Property taxes are fees paid to your local government (usually your county or city) based on the value of your home, and they fund public services. They are usually paid monthly through your mortgage escrow account, though in some cases you can pay them on your own.')]),
  item('What is homeowners insurance?', [P('Homeowners insurance protects your home and belongings. It covers damage to the house, your personal property inside it, and liability for injuries or damage to others while on your property. Lenders typically require it, and it is often paid through your escrow account.')]),
  item('What are HOA fees?', [P(pg('What are HOA fees?'))]),
  item('What is equity in a home?', ex('What is equity in a home?')),
  item('What is amortization?', [P(pg('What is amortization?'))]),
  item('What is appreciation?', [P(pg('What is appreciation?'))]),
  item('What are maintenance and repairs?', [P(pg('What are maintenance and repairs?'))]),
  item('What are the tax benefits of owning a home?', [P(pg('What are the tax benefits of owning a home?'))]),
] + keep(None, 'What is a loan estimate?', 'What are origination fees?', 'What is a rate lock and should I use one?', 'How long does it take to close a mortgage?',
         'Can I get a mortgage with a co-signer?', 'Is it safe to give my Social Security number to a lender?', 'What is a prepayment penalty?', 'What mortgage products allow prepayment penalties?')})

# 3. Applying -----------------------------------------------------------------------
C.append({'name': 'Applying for a Mortgage', 'items': keep(None, 'How can I apply for a mortgage?', 'How long does it take to apply for a mortgage?', 'How do I qualify for a mortgage?',
    'What is mortgage pre-approval?', "What's the difference between prequalification and preapproval?", 'What documents do I need to receive a preapproval?',
    'What happens if I change jobs during the mortgage process?', 'Can I get a mortgage after bankruptcy or foreclosure?')})

# 4. Loan types ----------------------------------------------------------------------
fx = [P('A fixed-rate mortgage keeps the same interest rate for the life of the loan, so your principal and interest payment never changes and you can calculate your total interest up front.'),
      P('An adjustable-rate mortgage (ARM) usually starts with a lower rate than a fixed-rate loan and holds it for a set number of years, then adjusts periodically based on market conditions. For example, a 5/1 ARM keeps the same rate for 5 years, then can change every year.')]
C.append({'name': 'Loan Types', 'items': keep(None, 'What are the main types of mortgages?') + [item('What is a fixed-rate vs. adjustable-rate mortgage?', fx)] +
    keep(None, 'What is an FHA loan?', 'What is a VA loan?', 'What is a USDA loan?', 'What is a jumbo loan?', 'Can I get a mortgage for a fixer-upper?',
         'Which mortgage loan is best for first-time homebuyers?', 'Can I switch loan types later?')})

# 5. Down payment ---------------------------------------------------------------------
dp = [P('Your down payment is the money you put toward the price of the home. The more you put down, the smaller your loan and the lower your payment. How much you need depends on the loan type:')] + \
     [b for b in ex('How much do I need for a down payment?') if b['k'] != 'p'] + [ex('How much do I need for a down payment?')[-1]]
C.append({'name': 'Down Payment + Closing Costs', 'items': [item('How much do I need for a down payment?', dp)] +
    keep(None, 'Are there programs to help with down payments?', 'Can I use gift funds for a down payment?', 'Can the seller pay my closing costs?', 'When do I need to pay my down payment and closing costs?')})

# 6. Rates and terms --------------------------------------------------------------------
C.append({'name': 'Rates and Terms', 'items': [
  item('What is mortgage insurance?', [P('Mortgage insurance protects the lender if a borrower stops making payments. It is required on FHA loans (called MIP) and typically on conventional loans with less than 20% down (called PMI).')]),
] + keep(None, 'What factors affect mortgage rates?', 'How can I get a lower rate?', 'What is a discount point?', "What's the typical loan term?",
         "What's the APR and how is it different from the interest rate?", 'How does the Federal Reserve impact mortgage rates?', "Can mortgage rates change after I'm pre-approved?",
         'What is a float-down option?', 'Can I renegotiate my rate after locking?')})

# 7. Credit / 8. Appraisal ----------------------------------------------------------------
C.append({'name': 'Credit', 'items': keep(None, 'What credit score is needed to get a mortgage?', 'Can I get a mortgage with recent late payments?', 'Do student loans affect my mortgage approval?',
    'What is a hard credit inquiry?', "What's the difference between a hard and soft credit pull?", 'How long does a hard inquiry affect my credit score?',
    'Will multiple inquiries hurt my score more?', 'How can I improve my credit score before applying?', 'Is there anyone who can help improve my credit?')})
C.append({'name': 'Appraisal', 'items': [item(it['q'], it['blocks']) for it in next(c for c in old if c['name'] == 'Appraisal')['items']]})

# 9. Refinance --------------------------------------------------------------------------------
C.append({'name': 'Refinance', 'items': keep(None, 'What is mortgage refinance?', 'What are the reasons to refinance?', 'How do I know if refinancing will save me money?',
    'What are the requirements to refinance?', 'Will I need another appraisal when refinancing?', 'Can I roll refinance closing costs into my loan?',
    'What is a streamline refinance?', 'What are the costs of refinancing?') + [
  item('What is the Moxie Client Benefit?', [P('Clients whose current mortgage closed with Moxie Mortgage pay no Moxie lender fees (origination, processing and underwriting) when they refinance that home with Moxie. Terms apply; see the {link}.', '/refinance-benefit', 'Client Benefit details')]),
  item('Which fees does the Moxie Client Benefit cover?', [P(pg('Which fees does Moxie cover?'))]),
  item('How often can I use the Moxie Client Benefit?', [P(pg('How often can I use the benefit?'))]),
  item('How do I see if I can lower my payment?', [P(pg('How do I see if I can lower my payment?'))]),
]})

# 10. Self-employed + Non-QM -------------------------------------------------------------------
NQ = lambda q: item(q, [P(pg(q, 'nonqm'))])
C.append({'name': 'Self-Employed + Non-QM', 'items': [
  item('What is a Non-QM loan?', ex('What is a Non-QM loan?')),
  item('What are common types of Non-QM loans?', ex('What are common types of Non-QM loans?')),
  item('Are Non-QM loans safe?', ex('Are Non-QM loans safe?')),
  item("Can you get a mortgage if you're self-employed?", [P(pg("Can you get a mortgage if you're self-employed?")), P('Learn more about {link}.', '/nonqm', 'self-employed loans')]),
  NQ('What is the best loan for self-employed borrowers?'), NQ('How do lenders calculate self-employed income?'),
  NQ('How many years of self-employment do I need to get a mortgage?'),
  item("Can I get a mortgage without tax returns if I'm self-employed?", [P(pg("Can I get a mortgage without tax returns if I'm self-employed?"))]),
  NQ('What is a bank statement loan?'), NQ('What is the expense factor on a bank statement loan?'),
  NQ('What credit score do I need for a self-employed mortgage?'), NQ('How much down payment do self-employed borrowers need?'),
  item('Do Non-QM loans require a down payment?', ex('Do Non-QM loans require a down payment?')),
  item('Is private mortgage insurance (PMI) required for Non-QM loans?', ex('Is private mortgage insurance (PMI) required for Non-QM loans?')),
  NQ('Do self-employed borrowers pay higher mortgage rates?'), NQ('Can I use business funds for my down payment?'),
  NQ('Can I get a personal loan if I\'m self-employed?'), NQ('Do I need a CPA to get a self-employed mortgage?'),
  item('Can I refinance from a Non-QM loan into a conventional loan later?', [
      P('Often, yes. Many borrowers buy with a bank statement, 1099 or no doc loan and refinance to a conventional loan once their tax returns support it. Check whether your loan has a prepayment penalty first; no doc loans through Moxie have none.')]),
]})

# 11. No doc --------------------------------------------------------------------------------------
REN = {"Do I need to show any income?": "Do I need to show income for a no doc loan?",
       "How much do I need to put down?": "How much do I need to put down on a no doc loan?",
       "How much do I need in reserves?": "How much do I need in reserves for a no doc loan?",
       "What kinds of homes qualify?": "What kinds of homes qualify for a no doc loan?"}
nd = []
for q, b in ND.items():
    if q == 'Can I refinance out of a no doc loan later?': continue   # merged into Non-QM refinance
    if q == 'What is a no doc loan?': b = b + [P('Learn more about {link}.', '/no-doc-loans', 'no doc loans')]
    nd.append(item(REN.get(q, q), b))
C.append({'name': 'No Doc Loans', 'items': nd})

# 12. DSCR -----------------------------------------------------------------------------------------
DS = lambda q, s='dscr': item(q, [P(pg(q, s))])
C.append({'name': 'DSCR + Investment Properties', 'items': [
  item('What is a DSCR loan?', [P(pg('What is a DSCR loan?', 'dscr')), P('Learn more about {link}.', '/dscr', 'DSCR loans')]),
  DS('How do you calculate DSCR?', 'dscr-calculator'), DS('What is a good DSCR for a rental property loan?'),
  DS("Can I get a DSCR loan if the rent doesn't cover the payment?"), DS('What rent do lenders use for DSCR?', 'dscr-calculator'),
  DS('What credit score do I need for a DSCR loan?'), DS('How much down payment does a DSCR loan require?'),
  DS('What is the maximum loan amount for a DSCR loan?'),
  item('Can I use DSCR loans to buy multifamily properties?', ex('Can I use DSCR loans to buy multifamily properties?')),
  DS('Can I use a DSCR loan for an Airbnb or short-term rental?'), DS('Can I close a DSCR loan in an LLC?'),
  DS('Do DSCR loans have prepayment penalties?'), DS('Can I use a DSCR loan for my primary residence?'),
]})

# 13. Non-warrantable condos -------------------------------------------------------------------------
NW = lambda q: item(q, [P(pg(q, 'nonwarrantable'))])
nwq = [d['q'] for d in json.load(open('/tmp/live_faqs.json')) if d['p'] == '/nonwarrantable']
nwi = [NW(q) for q in nwq]
nwi[0]['blocks'].append(P('Learn more about {link}.', '/nonwarrantable', 'non-warrantable condo loans'))
C.append({'name': 'Non-Warrantable Condos', 'items': nwi})

# 14. Doctor loans -------------------------------------------------------------------------------------
DREN = {"How much do I need to put down?": "How much do I need to put down on a doctor loan?", "Can I close before I start my new job?": "Can I close on a doctor loan before I start my new job?"}
dl = []
for q, b in DOC.items():
    if q == 'What is a doctor loan?': b = b + [P('Learn more in our {link}.', '/doctor-loans', 'doctor loan guide')]
    dl.append(item(DREN.get(q, q), b))
dl.append(item("What's the most I can borrow with a doctor loan?", HI["What's the most I can borrow with a doctor loan in Hawaii?"]))
dl.append(item('Can I use a doctor loan on a leasehold home in Hawaii?', HI['Can I use a doctor loan on a leasehold home or condo?']))
dl.append(item('Can I buy in Hawaii before I move from the mainland?', HI['Can I buy in Hawaii before I move from the mainland?']))
C.append({'name': 'Doctor Loans', 'items': dl})

# 15. HELOCs ------------------------------------------------------------------------------------------------
HREN = [("Will checking my offer affect my credit?", "Will checking my HELOC offer affect my credit?"), ("What do I need to apply?", "What do I need to apply for a HELOC?"),
        ("How fast can I get the money?", "How fast can I get money from a HELOC?"), ("Are there fees?", "Are there fees on a HELOC?"),
        ("Do I need an appraisal or an in-person closing?", "Do I need an appraisal or an in-person closing for a HELOC?"), ("Is my rate fixed?", "Is a HELOC rate fixed?"),
        ("What if my project costs more than planned?", "What if my project costs more than I planned?"), ("What kinds of homes qualify?", "What kinds of homes qualify for a HELOC?"),
        ("Can I use it for more than a renovation?", "Can I use a HELOC for more than a renovation?"), ("How much can I borrow?", "How much can I borrow with a HELOC?")]
hl = []
for a, b in HREN:
    t = pg(a, 'heloc').replace('’', "'")
    if a == 'How much can I borrow?':
        hl.append(item(b, [P(t.replace(' Try the estimator above for a quick idea.', '')), P('Try the estimator on our {link} for a quick idea.', '/heloc', 'HELOC page')]))
    else:
        hl.append(item(b, [P(t)]))
C.append({'name': 'HELOCs', 'items': hl})

# ---- checks: no duplicate questions; nothing from the old file dropped by accident -------------------------
allq = [it['q'] for c in C for it in c['items']]
dup = {q for q in allq if allq.count(q) > 1}
assert not dup, dup
MERGED = {"What's included in closing costs?", 'Can I use gift money for a down payment?', 'Do I have to pay mortgage insurance?', 'What is a physician loan?',
          'Are interest rates higher on Non-QM loans?', 'What credit score do I need for a Non-QM loan?', "Can I get a mortgage if I'm self-employed?",
          'Can I qualify for a mortgage with no tax returns or W-2s?', 'What is the Debt-Service Coverage Ratio (DSCR) and how is it used?', 'Does Moxie offer no-cost refinance?'}
lost = [q for q in EX if q not in allq and q not in MERGED]
assert not lost, lost
txt = json.dumps(C, ensure_ascii=False)
assert not re.search(r'\bbrokers?\b', txt, flags=re.I), re.findall(r'.{60}\bbroker.{20}', txt, flags=re.I)
json.dump(C, open(SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('categories', len(C), '| questions', len(allq), '(was', len(EX), ')')
for c in C: print(f"  {len(c['items']):3}  {c['name']}")
