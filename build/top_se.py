# Self-employed state pages for the top-states build (Dec 22, 2026): NJ, PA, GA, CT, MT, plus new markets on FL and HI.
# exec'd in se_state.py right after nat_se.py (which already dumped _nat_se_auto). Spanish is dumped to es/_top_se_auto.json.
_natr.ES.clear(); _natr.META['se'].clear()
S += [
 SEP("NJ", "self-employed-loans-new-jersey", "nj", "New Jersey", "Nueva Jersey", "New Jersey Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("New Jersey", "No doc loans too."),
     _LEDE("Own a business, consult or work 1099", "Tienes un negocio, eres consultor o trabajas con 1099", "Hoboken, Princeton, Bergen County and across New Jersey", "Hoboken, Princeton, el condado de Bergen y en todo Nueva Jersey"),
     [_SB, _CS, ("Finance and trading professionals", "Profesionales de finanzas y trading"), _HC, _RE, _IV],
     [(("Hoboken &amp; Jersey City", "Hoboken y Jersey City"), "/hoboken-jersey-city-nj-mortgage"), (("Princeton", "Princeton"), "/princeton-nj-mortgage"),
      (("Bergen County", "Condado de Bergen"), "/bergen-county-nj-mortgage"), ALLOF("New Jersey", "Nueva Jersey", "/new-jersey-mortgage")],
     [_NODOC_Y("New Jersey", "Nueva Jersey"),
      (("Can I use a bank statement loan above the conforming limit in New Jersey?", "¿Puedo usar un préstamo con estados de cuenta por encima del límite conforme en Nueva Jersey?"),
       ("<p>Yes. Many bank statement and asset-based programs go well above the $1,224,750 high-balance limit in North and Central Jersey, which helps in Bergen County, Hoboken and Princeton.</p>",
        "<p>Sí. Muchos programas con estados de cuenta y basados en activos superan con creces el límite de alto saldo de $1,224,750 en el norte y centro de Nueva Jersey, lo que ayuda en el condado de Bergen, Hoboken y Princeton.</p>"))]),
 SEP("PA", "self-employed-loans-pennsylvania", "pa", "Pennsylvania", "Pensilvania", "Pennsylvania Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Pennsylvania", "Philly to Pittsburgh."),
     _LEDE("Own a business, build homes or work 1099", "Tienes un negocio, construyes casas o trabajas con 1099", "Philadelphia, the Main Line, Pittsburgh and across Pennsylvania", "Filadelfia, el Main Line, Pittsburgh y en todo Pensilvania"),
     [_SB, _CT, _HC, _CS, _RE, _IV],
     [(("Philadelphia", "Filadelfia"), "/philadelphia-mortgage"), (("The Main Line", "El Main Line"), "/main-line-pa-mortgage"), (("Pittsburgh", "Pittsburgh"), "/pittsburgh-mortgage"),
      ALLOF("Pennsylvania", "Pensilvania", "/pennsylvania-mortgage")],
     [_NODOC_NO("Pennsylvania", "Pensilvania"), _RENT("Pennsylvania", "Pensilvania")]),
 SEP("GA", "self-employed-loans-georgia", "ga", "Georgia", "Georgia", "Georgia Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Georgia", "Atlanta and beyond."),
     _LEDE("Own a business, create content or work 1099", "Tienes un negocio, creas contenido o trabajas con 1099", "Atlanta, Alpharetta and across Georgia", "Atlanta, Alpharetta y en todo Georgia"),
     [_SB, ("Film and music professionals", "Profesionales del cine y la música"), _GG, _CT, _RE, _IV],
     [(("Atlanta &amp; Buckhead", "Atlanta y Buckhead"), "/atlanta-mortgage"), (("Alpharetta &amp; Milton", "Alpharetta y Milton"), "/alpharetta-milton-ga-mortgage"),
      ALLOF("Georgia", "Georgia", "/georgia-mortgage")],
     [_NODOC_Y("Georgia", "Georgia"), _RENT("Georgia", "Georgia")]),
 SEP("CT", "self-employed-loans-connecticut", "ct", "Connecticut", "Connecticut", "Connecticut Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Connecticut", "Greenwich to Hartford."),
     _LEDE("Fund manager, founder or business owner", "Gestor de fondos, fundador o dueño de negocio", "Greenwich, Stamford, West Hartford and across Connecticut", "Greenwich, Stamford, West Hartford y en todo Connecticut"),
     [("Hedge fund and finance professionals", "Profesionales de fondos de cobertura y finanzas"), _FD, _SB, _CS, _RE, _IV],
     [(("Greenwich &amp; Stamford", "Greenwich y Stamford"), "/greenwich-stamford-ct-mortgage"), (("West Hartford", "West Hartford"), "/west-hartford-ct-mortgage"),
      ALLOF("Connecticut", "Connecticut", "/connecticut-mortgage")],
     [_NODOC_R("Connecticut", "Connecticut"), _ASSET]),
 SEP("MT", "self-employed-loans-montana", "mt", "Montana", "Montana", "Montana Self-Employed Mortgage Loans: No Tax Returns | Moxie", _D("Montana", "Bozeman to Whitefish."),
     _LEDE("Own a business, build homes or run a ranch", "Tienes un negocio, construyes casas o manejas un rancho", "Bozeman, Big Sky, Whitefish and across Montana", "Bozeman, Big Sky, Whitefish y en todo Montana"),
     [_BLD, ("Outdoor and tourism businesses", "Negocios al aire libre y de turismo"), ("Farmers and ranchers", "Agricultores y ganaderos"), _SB, _RE, _IV],
     [(("Bozeman &amp; Big Sky", "Bozeman y Big Sky"), "/bozeman-big-sky-mt-mortgage"), (("Whitefish &amp; Kalispell", "Whitefish y Kalispell"), "/whitefish-kalispell-mt-mortgage"),
      ALLOF("Montana", "Montana", "/montana-mortgage")],
     [_NODOC_Y("Montana", "Montana"),
      (("Can I finance a second home or rental in Montana without tax returns?", "¿Puedo financiar una segunda vivienda o un alquiler en Montana sin declaraciones de impuestos?"),
       ("<p>Yes. Bank statement and no doc programs work for second homes, and a <a href=\"/dscr\">DSCR loan</a> qualifies a rental on its rent, which is common in Big Sky and Whitefish.</p>",
        "<p>Sí. Los programas con estados de cuenta y sin documentos funcionan para segundas viviendas, y un <a href=\"/dscr\">préstamo DSCR</a> califica un alquiler por su renta, algo común en Big Sky y Whitefish.</p>"))]),
]
for _s in S:
    if _s['st'] == 'FL':
        _s['markets'] = _s['markets'][:-1] + [(tr("Tampa &amp; St. Petersburg", "Tampa y St. Petersburg"), "/tampa-st-petersburg-mortgage"), (tr("Orlando", "Orlando"), "/orlando-mortgage"),
                                              (tr("Naples", "Naples"), "/naples-mortgage"), (tr("Jacksonville", "Jacksonville"), "/jacksonville-mortgage")] + _s['markets'][-1:]
_natr.dump('_top_se_auto')
