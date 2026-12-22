# Self-employed state pages for the national expansion. exec'd in se_state.py right after the S list.
import natr as _natr
from natr import tr
def _f(q, a): return (tr(*q), tr(*a))
def SEP(st, slug, short, name, es, title, desc, lede, who, markets, extra):
    _natr.META['se'].append({'st': st, 'name': name, 'es': es})
    return dict(st=st, slug=slug, short=short, name=name, es=es, hi=False, title=title, desc=desc, lede=tr(*lede),
                who=[tr(*w) for w in who], markets=[(tr(*n), u) for n, u in markets], extra=[_f(q, a) for q, a in extra])
ALLOF = lambda n, nes, u: ((f"All of {n}", f"Todo {nes}"), u)
_SB = ("Small business owners", "Dueños de pequeños negocios"); _RE = ("Realtors and agents", "Realtors y agentes"); _IV = ("Investors", "Inversionistas")
_CT = ("Contractors and trades", "Contratistas y oficios"); _CS = ("Consultants", "Consultores"); _HC = ("1099 healthcare workers", "Trabajadores de salud 1099")
_GG = ("Rideshare and gig workers", "Conductores y trabajadores de plataformas"); _FD = ("Startup founders", "Fundadores de startups"); _TC = ("1099 tech contractors", "Contratistas de tecnología 1099")
_BLD = ("Contractors and builders", "Contratistas y constructores")
_NODOC_NO = lambda n, nes: ((f"Are no doc loans available in {n}?", f"¿Hay préstamos sin documentos en {nes}?"),
    (f"<p>No. No doc programs aren't offered in {n}, but bank statement, 1099, P&amp;L, asset-based and DSCR loans are, and they don't need tax returns either.</p>",
     f"<p>No. Los programas sin documentos no se ofrecen en {nes}, pero sí los préstamos con estados de cuenta, 1099, pérdidas y ganancias, basados en activos y DSCR, que tampoco requieren declaraciones de impuestos.</p>"))
_NODOC_R = lambda n, nes: ((f"Can I get a no doc loan in {n}?", f"¿Puedo obtener un préstamo sin documentos en {nes}?"),
    (f"<p>Yes, though {n} adds some state-specific rules to no doc loans. We'll match you with a lender that offers them here, or compare a bank statement loan, which uses your deposits instead of tax returns.</p>",
     f"<p>Sí, aunque {nes} agrega algunas reglas estatales a los préstamos sin documentos. Te conectamos con un prestamista que los ofrezca aquí, o comparamos un préstamo con estados de cuenta, que usa tus depósitos en lugar de declaraciones de impuestos.</p>"))
_NODOC_Y = lambda n, nes: ((f"Are no doc loans available in {n}?", f"¿Hay préstamos sin documentos en {nes}?"),
    (f"<p>Yes. A <a href=\"/no-doc-loans\">no doc loan</a> skips income documents entirely and qualifies you on your credit, assets and the home. It usually needs a larger down payment than a bank statement loan, so we compare both.</p>",
     f"<p>Sí. Un <a href=\"/no-doc-loans\">préstamo sin documentos</a> omite por completo los documentos de ingresos y te califica con tu crédito, tus activos y la casa. Suele requerir un pago inicial mayor que un préstamo con estados de cuenta, así que comparamos ambos.</p>"))
_RENT = lambda n, nes: ((f"Can I finance a rental in {n} without tax returns?", f"¿Puedo financiar un alquiler en {nes} sin declaraciones de impuestos?"),
    ("<p>Yes. A <a href=\"/dscr\">DSCR loan</a> qualifies you on the property's rent instead of your income, and works for single-family and 2–4 unit rentals.</p>",
     "<p>Sí. Un <a href=\"/dscr\">préstamo DSCR</a> te permite calificar con la renta de la propiedad en lugar de tus ingresos, y funciona para alquileres unifamiliares y de 2 a 4 unidades.</p>"))
_ASSET = ((f"Can I qualify on my investments instead of income?", "¿Puedo calificar con mis inversiones en lugar de mis ingresos?"),
    ("<p>Yes. An asset-based loan qualifies you on your savings, brokerage and retirement accounts instead of income, which helps founders, retirees and business owners with uneven income.</p>",
     "<p>Sí. Un préstamo basado en activos te califica con tus cuentas de ahorro, de inversión y de jubilación en lugar de tus ingresos, lo que ayuda a fundadores, jubilados y dueños de negocios con ingresos irregulares.</p>"))
_LEDE = lambda who_en, who_es, where_en, where_es: (f"{who_en}? Qualify in {where_en} with bank statements, 1099s, a P&L or your assets instead of tax returns.",
                                                    f"¿{who_es}? Califica en {where_es} con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.")
_D = lambda n, extra: f"Self-employed in {n}? Qualify for a mortgage with bank statements, 1099s, a P&L or your assets instead of tax returns. {extra}"
S += [
 SEP("FL", "self-employed-loans-florida", "fl", "Florida", "Florida", "Florida Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Florida", "No doc loans too."),
     _LEDE("Own a business, sell real estate or invest", "Tienes un negocio, vendes bienes raíces o inviertes", "Miami, Fort Lauderdale, Boca Raton and across Florida", "Miami, Fort Lauderdale, Boca Raton y en todo Florida"),
     [_SB, _RE, _CT, ("Hospitality and tourism", "Hotelería y turismo"), ("Importers and exporters", "Importadores y exportadores"), _IV],
     [(("Miami", "Miami"), "/miami-mortgage"), (("Fort Lauderdale", "Fort Lauderdale"), "/fort-lauderdale-mortgage"), (("Boca Raton &amp; Palm Beach", "Boca Raton y Palm Beach"), "/boca-raton-palm-beach-mortgage"), ALLOF("Florida", "Florida", "/florida-mortgage")],
     [_NODOC_Y("Florida", "Florida"),
      (("Can I use a bank statement loan for a Florida condo?", "¿Puedo usar un préstamo con estados de cuenta para un condominio en Florida?"),
       ("<p>Often, yes. Many self-employed programs finance condos, including some <a href=\"/nonwarrantable\">non-warrantable condos</a> and condotels, usually with a larger down payment. Send us the building and we'll match it to a program.</p>",
        "<p>A menudo, sí. Muchos programas para independientes financian condominios, incluidos algunos <a href=\"/nonwarrantable\">condominios no garantizables</a> y condohoteles, normalmente con un pago inicial mayor. Envíanos el edificio y te diremos qué programa encaja.</p>"))]),
 SEP("TX", "self-employed-loans-texas", "tx", "Texas", "Texas", "Texas Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Texas", "Austin to Houston."),
     _LEDE("Own a business, build homes or work 1099", "Tienes un negocio, construyes casas o trabajas con 1099", "Austin, Dallas-Fort Worth, Houston and across Texas", "Austin, Dallas-Fort Worth, Houston y en todo Texas"),
     [_BLD, _SB, _RE, ("Energy consultants", "Consultores de energía"), ("Truckers and owner-operators", "Camioneros y propietarios-operadores"), _FD],
     [(("Austin", "Austin"), "/austin-tx-mortgage"), (("Frisco &amp; Plano", "Frisco y Plano"), "/frisco-plano-tx-mortgage"), (("Houston", "Houston"), "/houston-tx-mortgage"), ALLOF("Texas", "Texas", "/texas-mortgage")],
     [_NODOC_R("Texas", "Texas"),
      (("Can I take cash out of my Texas home without tax returns?", "¿Puedo retirar efectivo de mi casa en Texas sin declaraciones de impuestos?"),
       ("<p>Sometimes. Texas caps cash-out loans at 80% of the home's value and adds a 12-day waiting period, and fewer non-QM lenders offer Texas cash-out. We'll tell you which lenders can do it.</p>",
        "<p>A veces. Texas limita los préstamos con retiro de efectivo al 80% del valor de la casa y agrega un periodo de espera de 12 días, y menos prestamistas non-QM ofrecen retiro de efectivo en Texas. Te diremos qué prestamistas pueden hacerlo.</p>"))]),
 SEP("WA", "self-employed-loans-washington", "wa", "Washington", "Washington", "Washington Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Washington", "Seattle to Spokane."),
     _LEDE("Founder, consultant or 1099 contractor", "Fundador, consultor o contratista 1099", "Seattle, Bellevue and across Washington", "Seattle, Bellevue y en todo Washington"),
     [_FD, _TC, _CS, _BLD, _SB, _RE],
     [(("Seattle", "Seattle"), "/seattle-wa-mortgage"), (("Bellevue &amp; Redmond", "Bellevue y Redmond"), "/bellevue-redmond-wa-mortgage"), ALLOF("Washington", "Washington", "/washington-mortgage")],
     [_NODOC_NO("Washington", "Washington"), _ASSET]),
 SEP("VA", "self-employed-loans-virginia", "va", "Virginia", "Virginia", "Virginia Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Virginia", "Arlington to Richmond."),
     _LEDE("Own a business, consult or contract", "Tienes un negocio, eres consultor o contratista", "Arlington, McLean, Loudoun County and across Virginia", "Arlington, McLean, el condado de Loudoun y en todo Virginia"),
     [("Federal contractors", "Contratistas federales"), _CS, _SB, _HC, _RE, _IV],
     [(("Arlington", "Arlington"), "/arlington-va-mortgage"), (("McLean", "McLean"), "/mclean-va-mortgage"), (("Loudoun County", "Condado de Loudoun"), "/loudoun-county-va-mortgage"),
      (("Washington, D.C.", "Washington, D.C."), "/washington-dc-mortgage"), ALLOF("Virginia", "Virginia", "/virginia-mortgage")],
     [_NODOC_Y("Virginia", "Virginia"),
      (("Are no doc loans available in Washington, D.C.?", "¿Hay préstamos sin documentos en Washington, D.C.?"),
       ("<p>No. No doc programs aren't offered in DC, but bank statement, 1099, P&amp;L, asset-based and DSCR loans are, so self-employed buyers across the river have plenty of options.</p>",
        "<p>No. Los programas sin documentos no se ofrecen en DC, pero sí los préstamos con estados de cuenta, 1099, pérdidas y ganancias, basados en activos y DSCR, así que los compradores independientes al otro lado del río tienen muchas opciones.</p>"))]),
 SEP("NC", "self-employed-loans-north-carolina", "nc", "North Carolina", "Carolina del Norte", "North Carolina Self-Employed Mortgage Loans | Moxie", _D("North Carolina", "No doc loans too."),
     _LEDE("Own a business, build homes or work 1099", "Tienes un negocio, construyes casas o trabajas con 1099", "Raleigh, Durham and across North Carolina", "Raleigh, Durham y en todo Carolina del Norte"),
     [_BLD, _SB, _CS, _TC, _RE, _IV],
     [(("Raleigh-Durham", "Raleigh-Durham"), "/raleigh-durham-nc-mortgage"), ALLOF("North Carolina", "Carolina del Norte", "/north-carolina-mortgage")],
     [_NODOC_Y("North Carolina", "Carolina del Norte"), _RENT("North Carolina", "Carolina del Norte")]),
 SEP("CO", "self-employed-loans-colorado", "co", "Colorado", "Colorado", "Colorado Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Colorado", "Denver to Boulder."),
     _LEDE("Founder, builder or 1099 contractor", "Fundador, constructor o contratista 1099", "Denver, Boulder and across Colorado", "Denver, Boulder y en todo Colorado"),
     [_FD, _BLD, ("Outdoor and tourism businesses", "Negocios al aire libre y de turismo"), _CS, _RE, _IV],
     [(("Denver &amp; Boulder", "Denver y Boulder"), "/denver-boulder-co-mortgage"), ALLOF("Colorado", "Colorado", "/colorado-mortgage")],
     [_NODOC_R("Colorado", "Colorado"), _RENT("Colorado", "Colorado")]),
 SEP("TN", "self-employed-loans-tennessee", "tn", "Tennessee", "Tennessee", "Tennessee Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Tennessee", "Nashville and beyond."),
     _LEDE("Musician, business owner or 1099 contractor", "Músico, dueño de negocio o contratista 1099", "Nashville, Brentwood, Franklin and across Tennessee", "Nashville, Brentwood, Franklin y en todo Tennessee"),
     [("Musicians and songwriters", "Músicos y compositores"), _SB, _BLD, _HC, _RE, _IV],
     [(("Nashville", "Nashville"), "/nashville-tn-mortgage"), ALLOF("Tennessee", "Tennessee", "/tennessee-mortgage")],
     [_NODOC_Y("Tennessee", "Tennessee"),
      (("Can royalty or touring income help me qualify?", "¿Pueden los ingresos por regalías o giras ayudarme a calificar?"),
       ("<p>Often, yes. Royalties usually count with a history and proof they'll continue, and touring or session income can show up in a bank statement loan. We'll look at every way to count it.</p>",
        "<p>A menudo, sí. Las regalías suelen contar con un historial y prueba de que continuarán, y los ingresos por giras o sesiones pueden reflejarse en un préstamo con estados de cuenta. Revisaremos todas las formas de contarlos.</p>"))]),
 SEP("UT", "self-employed-loans-utah", "ut", "Utah", "Utah", "Utah Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Utah", "Salt Lake to Lehi."),
     _LEDE("Founder, builder or 1099 contractor", "Fundador, constructor o contratista 1099", "Salt Lake City, Lehi and across Utah", "Salt Lake City, Lehi y en todo Utah"),
     [_FD, _TC, _BLD, ("Direct sales leaders", "Líderes de ventas directas"), _SB, _RE],
     [(("Salt Lake City &amp; Lehi", "Salt Lake City y Lehi"), "/salt-lake-lehi-ut-mortgage"), ALLOF("Utah", "Utah", "/utah-mortgage")],
     [_NODOC_Y("Utah", "Utah"), _RENT("Utah", "Utah")]),
]
# New markets on existing state pages.
for _s in S:
    if _s['st'] == 'AZ':
        _s['markets'] = _s['markets'][:-1] + [(tr("Scottsdale", "Scottsdale"), "/scottsdale-az-mortgage")] + _s['markets'][-1:]
    if _s['st'] == 'MN':
        _s['markets'] = _s['markets'][:-1] + [(tr("Edina &amp; Wayzata", "Edina y Wayzata"), "/edina-wayzata-mn-mortgage")] + _s['markets'][-1:]
    if _s['st'] == 'CA':
        _s['markets'] = _s['markets'] + [(tr("Orange County &amp; Irvine", "Orange County e Irvine"), "/orange-county-irvine-mortgage"),
                                         (tr("San Diego", "San Diego"), "/san-diego-mortgage"), (tr("San Francisco", "San Francisco"), "/san-francisco-mortgage")]
_natr.dump('_nat_se_auto')
