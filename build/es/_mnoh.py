# Spanish for the Minnesota + Ohio local pages and self-employed state pages. exec'd after es/_local.py (and es/_se.py).
_CITY = {"Minneapolis": "Minneapolis", "St. Paul": "St. Paul", "Lakeville": "Lakeville", "Shakopee": "Shakopee", "Blaine": "Blaine",
         "Youngstown": "Youngstown", "Minnesota": "Minnesota", "Ohio": "Ohio"}
_CO = {"Hennepin": "Hennepin", "Ramsey": "Ramsey", "Dakota": "Dakota", "Scott": "Scott", "Anoka": "Anoka", "Mahoning": "Mahoning"}
_PAIR = {"Minneapolis": "Hennepin", "St. Paul": "Ramsey", "Lakeville": "Dakota", "Shakopee": "Scott", "Blaine": "Anoka", "Youngstown": "Mahoning"}
_SEE_ALL = ("Sí. Los compradores independientes en {c} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, "
            "un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. La mayoría de los "
            "programas piden dos años con el negocio, y algunos aceptan uno. Consulta todas las")
_IN = " En lugar de declaraciones de impuestos, puedes calificar con depósitos bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos."
_FP_TAIL = " Los programas, límites y requisitos pueden cambiar. Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito."
_LIM = " Límites de préstamo conforme de 2027 según la FHFA."
_MN_NOTE = " Tasas del impuesto sobre escrituras y del impuesto de registro hipotecario de Minnesota según el Departamento de Ingresos de Minnesota; programas de pago inicial según Minnesota Housing."
_OH_NOTE = " Tarifas de transferencia de Ohio según el Código Revisado de Ohio 319.54 y 322.02; programas de pago inicial según la Agencia de Financiamiento de Vivienda de Ohio."
_EN_TAIL = " Programs, limits and requirements can change. This is not a commitment to lend; all loans are subject to credit approval."
_EN_LIM = " 2027 conforming loan limits from the FHFA."
_EN_MN = " Minnesota deed and mortgage registry tax rates from the Minnesota Department of Revenue; down payment programs from Minnesota Housing."
_EN_OH = " Ohio conveyance fee rates from Ohio Revised Code 319.54 and 322.02; down payment programs from the Ohio Housing Finance Agency."

_t = {}
for c, es in _CITY.items():
    _t.update({
     f"Home loans in {c}": f"Préstamos hipotecarios en {es}",
     f"Buying in {c}: what to know": f"Comprar en {es}: lo que debes saber",
     f"Ready to buy in {c}?": f"¿Listo para comprar en {es}?",
     f"{c} mortgage questions": f"Preguntas sobre hipotecas en {es}",
     f"{c} market highlights": f"Datos clave del mercado de {es}",
     f"Can I get a mortgage in {c} if I'm self-employed?": f"¿Puedo obtener una hipoteca en {es} si trabajo por mi cuenta?",
     f"What do self-employed buyers in {c} need to apply?": f"¿Qué necesitan los compradores independientes en {es} para solicitar?",
     f"Self-employed? Buy in {c} without tax returns": f"¿Trabajas por tu cuenta? Compra en {es} sin declaraciones de\u00a0impuestos",
     f"Yes. Self-employed buyers in {c} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Most programs look for two years in business, and some accept one. See all": _SEE_ALL.format(c=es),
     f"How much do I need to put down on a house in {c}?": f"¿Cuánto necesito de pago inicial para una casa en {es}?",
     f"{c} median sale price": f"Precio mediano de venta en {es}",
     c: es,
    })
for c, co in _PAIR.items():
    _t.update({
     f"{c} & {co} County": f"{c} y el condado de {co}",
     f"{c} and {co} County": f"{c} y el condado de {co}",
     f"{c} · {co} County": f"{c} · Condado de {co}",
     f"All of {co} County": f"Todo el condado de {co}",
     f"{co} County": f"Condado de {co}",
     f"2027 conforming loan limit in {co} County": f"Límite de préstamo conforme de 2027 en el condado de {co}",
    })
for st, es in (("Minnesota", "Minnesota"), ("Ohio", "Ohio")):
    _t.update({
     f"Full guide: self-employed loans in {st} →": f"Guía completa: préstamos para independientes en {es}\u00a0→",
     f"Self-employed and ready to buy in {st}?": f"¿Trabajas por tu cuenta y estás listo para comprar en {es}?",
     f"Self-employed home loans · {st}": f"Préstamos para independientes · {es}",
     f"Buying somewhere specific in {st}?": f"¿Vas a comprar en una zona específica de {es}?",
     f"Can you get a mortgage in {st} if you're self-employed?": f"¿Puedes obtener una hipoteca en {es} si trabajas por tu cuenta?",
     f"Yes. In {st}, self-employed borrowers can qualify for a mortgage without tax returns by using 12 or 24 months of bank statements, 1099 forms, a CPA-prepared profit and loss statement or their assets. Moxie is a wholesale lender, so we compare these programs across many lenders for you.":
       f"Sí. En {es}, los prestatarios independientes pueden calificar para una hipoteca sin declaraciones de impuestos usando 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos. Moxie es un prestamista al por mayor, así que comparamos estos programas entre muchos prestamistas por ti.",
     f"Yes. Self-employed buyers in {st} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Traditional loans work too if your tax returns show enough income.":
       f"Sí. Los compradores independientes en {es} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. Los préstamos tradicionales también funcionan si tus declaraciones muestran ingresos suficientes.",
     f"All of {st}": f"Todo {es}",
     f"2027 conforming loan limit in every {st} county": f"Límite de préstamo conforme de 2027 en todos los condados de {es}",
     f"What is the conforming loan limit in {st} for 2027?": f"¿Cuál es el límite de préstamo conforme en {es} para 2027?",
     f"$855,400 for a one-unit home in every {st} county. Loans above that amount are jumbo loans.": f"$855,400 para una vivienda de una unidad en todos los condados de {es}. Los préstamos por encima de ese monto son préstamos jumbo.",
    })

# self-employed ledes (local pages add the "Instead of tax returns" sentence)
_SE = {
 "Minnesota has plenty of contractors, consultants and small business owners whose write-offs make their tax returns look smaller than their real income.":
   "Minnesota tiene muchos contratistas, consultores y dueños de pequeños negocios cuyas deducciones hacen que sus declaraciones de impuestos parezcan menores que sus ingresos reales.",
 "From restaurant owners and creatives to consultants and 1099 workers, we finance self-employed buyers across Minneapolis.":
   "Desde dueños de restaurantes y creativos hasta consultores y trabajadores 1099, financiamos a compradores independientes en todo Minneapolis.",
 "From contractors and shop owners to freelancers and 1099 healthcare workers, we finance self-employed buyers across St. Paul.":
   "Desde contratistas y dueños de tiendas hasta trabajadores autónomos y profesionales de la salud 1099, financiamos a compradores independientes en todo St. Paul.",
 "Dakota County is full of business owners, builders and sales professionals whose tax returns rarely show what they really earn.":
   "El condado de Dakota está lleno de dueños de negocios, constructores y profesionales de ventas cuyas declaraciones de impuestos rara vez muestran lo que realmente ganan.",
 "From contractors and trades to small business owners and 1099 workers, we finance self-employed buyers across Scott County.":
   "Desde contratistas y oficios hasta dueños de pequeños negocios y trabajadores 1099, financiamos a compradores independientes en todo el condado de Scott.",
 "Anoka County has plenty of contractors, trades and small business owners, and their tax returns rarely show what they really earn.":
   "En el condado de Anoka hay muchos contratistas, gente de oficios y dueños de pequeños negocios, y sus declaraciones de impuestos rara vez muestran lo que realmente ganan.",
 "Ohio runs on small business, from contractors and truckers to shop owners and Realtors, and their tax returns rarely show what they really earn.":
   "Ohio funciona gracias a los pequeños negocios, desde contratistas y camioneros hasta dueños de tiendas y agentes de bienes raíces, y sus declaraciones de impuestos rara vez muestran lo que realmente ganan.",
 "From contractors and truckers to shop owners and landlords, we finance self-employed buyers across the Mahoning Valley.":
   "Desde contratistas y camioneros hasta dueños de tiendas y arrendadores, financiamos a compradores independientes en todo el valle de Mahoning.",
}
for k, v in _SE.items():
    _t[k] = v; _t[k + " Instead of tax returns, you can qualify on bank deposits, 1099s, a profit and loss statement or your assets."] = v + _IN

# fine print
_FP = {
 "Median price: Minneapolis Area REALTORS, 12-month median sale price for the city of Minneapolis, October 2026.": "Precio mediano: Minneapolis Area REALTORS, precio mediano de venta de 12 meses en la ciudad de Minneapolis, octubre de 2026.",
 "Median price: Zillow, median sale price in St. Paul, August 2026.": "Precio mediano: Zillow, precio mediano de venta en St. Paul, agosto de 2026.",
 "Median price: Redfin, median sale price in Lakeville, January 2026.": "Precio mediano: Redfin, precio mediano de venta en Lakeville, enero de 2026.",
 "Median price: Zillow, median sale price in Shakopee, August 2026.": "Precio mediano: Zillow, precio mediano de venta en Shakopee, agosto de 2026.",
 "Median price: Zillow, median sale price in Blaine, June 2026.": "Precio mediano: Zillow, precio mediano de venta en Blaine, junio de 2026.",
 "Median prices: Redfin (Twin Cities metro, January to June 2026; Lakeville, January 2026), Minneapolis Area REALTORS (Minneapolis 12-month median, October 2026) and Zillow (St. Paul and Shakopee, August 2026; Blaine, June 2026).":
   "Precios medianos: Redfin (área metropolitana de las Ciudades Gemelas, de enero a junio de 2026; Lakeville, enero de 2026), Minneapolis Area REALTORS (mediana de 12 meses de Minneapolis, octubre de 2026) y Zillow (St. Paul y Shakopee, agosto de 2026; Blaine, junio de 2026).",
}
for k, v in _FP.items(): _t[k + _EN_LIM + _EN_MN + _EN_TAIL] = v + _LIM + _MN_NOTE + _FP_TAIL
_t["Median price: Redfin, metro Youngstown, January to June 2026." + _EN_LIM + _EN_OH + _EN_TAIL] = "Precio mediano: Redfin, área metropolitana de Youngstown, de enero a junio de 2026." + _LIM + _OH_NOTE + _FP_TAIL
_t["Conveyance fee and program details checked December 2026." + _EN_LIM + _EN_OH + _EN_TAIL] = "Tarifas de transferencia y detalles de programas verificados en diciembre de 2026." + _LIM + _OH_NOTE + _FP_TAIL

_t.update({
# hero / glance / stats
"Minnesota home loans · Twin Cities metro": "Préstamos hipotecarios en Minnesota · Ciudades Gemelas",
"Ohio home loans": "Préstamos hipotecarios en Ohio",
"Buy or refinance in Minneapolis, St. Paul and the Twin Cities suburbs with a wholesale lender that shops many lenders for you and knows Minnesota's deed taxes, down payment programs and city inspections.":
  "Compra o refinancia en Minneapolis, St. Paul y los suburbios de las Ciudades Gemelas con un prestamista al por mayor que compara muchos prestamistas por ti y conoce los impuestos sobre escrituras, los programas de pago inicial y las inspecciones municipales de Minnesota.",
"Buy or refinance anywhere in Ohio, from the Mahoning Valley to Columbus and Cincinnati, with a wholesale lender that shops many lenders for you.":
  "Compra o refinancia en cualquier parte de Ohio, desde el valle de Mahoning hasta Columbus y Cincinnati, con un prestamista al por mayor que compara muchos prestamistas por ti.",
"From a condo in the North Loop to a house in Edina, Bloomington or Maple Grove, we shop wholesale lenders to finance your home anywhere in Hennepin County.":
  "Desde un condominio en North Loop hasta una casa en Edina, Bloomington o Maple Grove, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Hennepin.",
"From a classic home near Summit Avenue to a townhome in Roseville or Shoreview, we shop wholesale lenders to finance your home anywhere in Ramsey County.":
  "Desde una casa clásica cerca de Summit Avenue hasta una casa adosada en Roseville o Shoreview, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Ramsey.",
"From new construction in Lakeville to homes in Eagan, Burnsville, Apple Valley and Rosemount, we shop wholesale lenders to finance your home anywhere in Dakota County.":
  "Desde construcción nueva en Lakeville hasta casas en Eagan, Burnsville, Apple Valley y Rosemount, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Dakota.",
"From Shakopee and Savage to Prior Lake, Jordan and Belle Plaine, we shop wholesale lenders to finance your home anywhere in Scott County.":
  "Desde Shakopee y Savage hasta Prior Lake, Jordan y Belle Plaine, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Scott.",
"From Blaine and Coon Rapids to Andover, Ramsey and Ham Lake, we shop wholesale lenders to finance your home anywhere in Anoka County.":
  "Desde Blaine y Coon Rapids hasta Andover, Ramsey y Ham Lake, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Anoka.",
"From Youngstown to Boardman, Austintown, Canfield and Poland, we shop wholesale lenders to finance your home anywhere in Mahoning County.":
  "Desde Youngstown hasta Boardman, Austintown, Canfield y Poland, buscamos entre prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Mahoning.",
"Twin Cities metro": "Área de las Ciudades Gemelas", "Statewide": "En todo el estado",
"Condos and townhomes": "Condominios y casas adosadas", "Older homes": "Casas antiguas",
"Renovation loans": "Préstamos para renovación", "USDA in eligible areas": "USDA en zonas elegibles",
"OHFA down payment help": "Ayuda de OHFA para el pago inicial",
"Twin Cities median (2026)": "Mediana de las Ciudades Gemelas (2026)",
"Mortgage registry tax": "Impuesto de registro hipotecario",
"0.23% of loan": "0.23% del préstamo",
"State conveyance fee": "Tarifa estatal de transferencia",
"$1 per $1,000": "$1 por cada $1,000",
"2.5% or 5%": "2.5% o 5%",
"Minneapolis median (12 mo.)": "Mediana de Minneapolis (12 meses)",
"5% down at the median": "5% de pago inicial a la mediana",
"Metro median price (2026)": "Precio mediano metropolitano (2026)",
"Up to $18K": "Hasta $18K",
"in deferred down payment help through Minnesota Housing, with income limits": "en ayuda diferida para el pago inicial de Minnesota Housing, con límites de ingresos",
"mortgage registry tax on your loan amount": "de impuesto de registro hipotecario sobre el monto de tu préstamo",
"mortgage registry tax on your loan in Hennepin County": "de impuesto de registro hipotecario sobre tu préstamo en el condado de Hennepin",
"12-month median sale price in Minneapolis, October 2026": "precio mediano de venta de 12 meses en Minneapolis, octubre de 2026",
"median sale price in St. Paul, August 2026": "precio mediano de venta en St. Paul, agosto de 2026",
"median sale price in Lakeville, January 2026": "precio mediano de venta en Lakeville, enero de 2026",
"median sale price in Shakopee, August 2026": "precio mediano de venta en Shakopee, agosto de 2026",
"median sale price in Blaine, June 2026": "precio mediano de venta en Blaine, junio de 2026",
"median sale price in metro Youngstown, January to June 2026": "precio mediano de venta en el área metropolitana de Youngstown, de enero a junio de 2026",
"minimum down on a conventional loan for first-time buyers": "de pago inicial mínimo con un préstamo convencional para compradores primerizos",
"of the price in OHFA down payment help, forgiven after seven years": "del precio en ayuda de OHFA para el pago inicial, perdonada después de siete años",
"OHFA down payment help, forgiven after seven years": "de ayuda de OHFA para el pago inicial, perdonada después de siete años",
"By city": "Por ciudad", "Twin Cities metro": "Área de las Ciudades Gemelas", "Regional median": "Mediana regional",
"Home prices across the Twin Cities": "Precios de casas en las Ciudades Gemelas",
"Recent median sale prices. Choose a city for local loan options.": "Precios medianos de venta recientes. Elige una ciudad para ver opciones de préstamo locales.",
"median sale price": "precio mediano de venta",
# who chips
"Contractors and trades": "Contratistas y oficios", "Consultants and IT": "Consultores e informática",
"Restaurant and retail owners": "Dueños de restaurantes y tiendas", "Creatives and freelancers": "Creativos y autónomos",
"Freelancers": "Trabajadores autónomos", "Truckers and owner-operators": "Camioneros y operadores independientes",
"Landlords and investors": "Arrendadores e inversionistas",
# know-how
"Deed and mortgage taxes": "Impuestos sobre escrituras e hipotecas",
"Minnesota sellers pay a 0.33% deed tax on the price, and buyers pay a 0.23% mortgage registry tax on the loan. Hennepin and Ramsey counties add 0.01% to each.":
  "En Minnesota, los vendedores pagan un impuesto sobre escrituras de 0.33% del precio y los compradores pagan un impuesto de registro hipotecario de 0.23% del préstamo. Los condados de Hennepin y Ramsey suman 0.01% a cada uno.",
"Minnesota Housing's Start Up program for first-time buyers can pair with a deferred loan of up to $14,000, or up to $18,000 for some buyers. Income and price limits apply.":
  "El programa Start Up de Minnesota Housing para compradores primerizos se puede combinar con un préstamo diferido de hasta $14,000, o hasta $18,000 para algunos compradores. Aplican límites de ingresos y de precio.",
"Radon disclosure": "Divulgación de radón",
"Minnesota sellers must tell you what they know about radon in the home and give you the state's radon guide. Many buyers add a radon test to their inspection.":
  "En Minnesota, los vendedores deben informarte lo que saben sobre el radón en la casa y darte la guía estatal sobre el radón. Muchos compradores agregan una prueba de radón a su inspección.",
"Winter closings": "Cierres en invierno",
"New builds that close in winter may not have the landscaping or driveway finished. Some loan programs allow an escrow holdback so you can still close on time.":
  "Las casas nuevas que cierran en invierno pueden no tener terminados el jardín o la entrada. Algunos programas permiten retener fondos en depósito para que puedas cerrar a tiempo.",
"Builders often offer incentives if you use their lender. We'll compare their offer with ours so you can see the real cost before you commit.":
  "Los constructores suelen ofrecer incentivos si usas su prestamista. Comparamos su oferta con la nuestra para que veas el costo real antes de comprometerte.",
"City inspections": "Inspecciones municipales",
"Minneapolis, St. Paul and some suburbs require a Truth in Sale of Housing report when a home is listed. Read it early, since it can flag repairs that affect your offer.":
  "Minneapolis, St. Paul y algunos suburbios exigen un informe Truth in Sale of Housing cuando una casa sale a la venta. Léelo pronto, ya que puede señalar reparaciones que afectan tu oferta.",
"Truth in Sale of Housing": "Truth in Sale of Housing (inspección de venta)",
"Minneapolis requires a Truth in Sale of Housing evaluation before most houses, duplexes and townhomes can be shown. Read it before you offer, since it lists required repairs.":
  "Minneapolis exige una evaluación Truth in Sale of Housing antes de mostrar la mayoría de las casas, dúplex y casas adosadas. Léela antes de ofertar, ya que enumera las reparaciones requeridas.",
"Hennepin County taxes": "Impuestos del condado de Hennepin",
"In Hennepin County, buyers pay a 0.24% mortgage registry tax on the loan and sellers pay a 0.34% deed tax on the price, each including the county's 0.01% add-on.":
  "En el condado de Hennepin, los compradores pagan un impuesto de registro hipotecario de 0.24% del préstamo y los vendedores un impuesto sobre escrituras de 0.34% del precio, cada uno con el recargo de 0.01% del condado.",
"St. Paul requires a Truth in Sale of Housing report within three days of a home being listed, and Maplewood requires one before showings. Read it before you make an offer.":
  "St. Paul exige un informe Truth in Sale of Housing dentro de los tres días posteriores a poner una casa en venta, y Maplewood lo exige antes de mostrarla. Léelo antes de hacer una oferta.",
"Many St. Paul homes are a century old. A renovation loan can finance the home and the updates together, so you're not paying for repairs out of pocket.":
  "Muchas casas de St. Paul tienen un siglo de antigüedad. Un préstamo para renovación puede financiar la casa y las mejoras juntas, para que no pagues las reparaciones de tu bolsillo.",
"Ramsey County taxes": "Impuestos del condado de Ramsey",
"In Ramsey County, buyers pay a 0.24% mortgage registry tax on the loan and sellers pay a 0.34% deed tax on the price, each including the county's 0.01% add-on.":
  "En el condado de Ramsey, los compradores pagan un impuesto de registro hipotecario de 0.24% del préstamo y los vendedores un impuesto sobre escrituras de 0.34% del precio, cada uno con el recargo de 0.01% del condado.",
"Lake homes": "Casas junto al lago",
"Homes on Prior Lake and other lakes can need a flood zone check and sometimes jumbo financing. Send us the listing early so we can plan for both.":
  "Las casas en Prior Lake y otros lagos pueden necesitar una revisión de zona inundable y a veces financiamiento jumbo. Envíanos el anuncio pronto para planear ambas cosas.",
"Homes in the northern part of the county, like parts of Ham Lake and East Bethel, may have a well or septic system that needs extra inspections.":
  "Las casas en el norte del condado, como en partes de Ham Lake y East Bethel, pueden tener pozo o fosa séptica que requieren inspecciones adicionales.",
"Conveyance fee": "Tarifa de transferencia",
"When a home sells in Ohio, the seller pays a conveyance fee: $1 per $1,000 of the price to the state, plus up to $3 per $1,000 more set by the county.":
  "Cuando se vende una casa en Ohio, el vendedor paga una tarifa de transferencia: $1 por cada $1,000 del precio al estado, más hasta $3 por cada $1,000 que fija el condado.",
"Taxes paid in arrears": "Impuestos pagados con atraso",
"Ohio property taxes are paid a year behind. At closing the seller usually credits you for the taxes they owe, and you pay that bill when it comes due.":
  "En Ohio, los impuestos sobre la propiedad se pagan con un año de atraso. En el cierre, el vendedor normalmente te acredita los impuestos que debe, y tú pagas esa factura cuando vence.",
"OHFA's Your Choice! program offers 2.5% or 5% of the price toward your down payment and closing costs, forgiven after seven years.":
  "El programa Your Choice! de OHFA ofrece 2.5% o 5% del precio para tu pago inicial y costos de cierre, perdonado después de siete años.",
"Many homes in the Mahoning Valley were built decades ago. Get a thorough inspection, and ask about a renovation loan if the home needs work.":
  "Muchas casas del valle de Mahoning se construyeron hace décadas. Haz una inspección completa y pregunta por un préstamo para renovación si la casa necesita trabajo.",
"Many Ohio neighborhoods have older homes. Get a thorough inspection, and ask about a renovation loan if the home needs work.":
  "Muchos vecindarios de Ohio tienen casas antiguas. Haz una inspección completa y pregunta por un préstamo para renovación si la casa necesita trabajo.",
# FAQs
"Who pays the deed tax in Minnesota?": "¿Quién paga el impuesto sobre escrituras en Minnesota?",
"The seller pays the state deed tax of 0.33% of the sale price. The buyer pays the mortgage registry tax of 0.23% of the loan amount. In Hennepin and Ramsey counties, each tax is 0.01% higher.":
  "El vendedor paga el impuesto estatal sobre escrituras de 0.33% del precio de venta. El comprador paga el impuesto de registro hipotecario de 0.23% del monto del préstamo. En los condados de Hennepin y Ramsey, cada impuesto es 0.01% más alto.",
"Is there down payment assistance in Minnesota?": "¿Hay ayuda para el pago inicial en Minnesota?",
"Yes. Minnesota Housing's Start Up program helps first-time buyers and can be paired with a Deferred Payment Loan of up to $14,000 (up to $18,000 for some buyers) or a Monthly Payment Loan of up to $14,000. Income and purchase price limits apply, and some cities and counties have their own programs too.":
  "Sí. El programa Start Up de Minnesota Housing ayuda a compradores primerizos y se puede combinar con un préstamo de pago diferido de hasta $14,000 (hasta $18,000 para algunos compradores) o un préstamo de pago mensual de hasta $14,000. Aplican límites de ingresos y de precio de compra, y algunas ciudades y condados tienen sus propios programas.",
"Do you lend across the Twin Cities?": "¿Prestan en todas las Ciudades Gemelas?",
"Yes. We have local guides for": "Sí. Tenemos guías locales para",
", and we lend across Minnesota.": ", y prestamos en todo Minnesota.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At the median of about $354,000, 3.5% down is about $12,390.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA. Con la mediana de unos $354,000, un 3.5% de pago inicial son unos $12,390.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At the median of about $302,000, 3.5% down is about $10,570.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA. Con la mediana de unos $302,000, un 3.5% de pago inicial son unos $10,570.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At the median of about $380,000, 3.5% down is about $13,300.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA. Con la mediana de unos $380,000, un 3.5% de pago inicial son unos $13,300.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At the median of about $379,000, 3.5% down is about $13,265.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA. Con la mediana de unos $379,000, un 3.5% de pago inicial son unos $13,265.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan. At Lakeville's median of about $491,000, 5% down is about $24,550.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA. Con la mediana de Lakeville de unos $491,000, un 5% de pago inicial son unos $24,550.",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on an FHA loan, and 0% on a VA loan or a USDA loan in eligible areas. At the metro median of about $178,000, 3.5% down is about $6,230.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con un préstamo FHA y 0% con un préstamo VA o un préstamo USDA en zonas elegibles. Con la mediana metropolitana de unos $178,000, un 3.5% de pago inicial son unos $6,230.",
"What is a Truth in Sale of Housing report in Minneapolis?": "¿Qué es un informe Truth in Sale of Housing en Minneapolis?",
"Minneapolis requires sellers of most houses, duplexes and townhomes to get a Truth in Sale of Housing (TISH) evaluation before the home can be shown. It describes the home's condition and lists required repairs, so read it before you make an offer.":
  "Minneapolis exige que los vendedores de la mayoría de las casas, dúplex y casas adosadas obtengan una evaluación Truth in Sale of Housing (TISH) antes de mostrar la casa. Describe el estado de la casa y enumera las reparaciones requeridas, así que léela antes de hacer una oferta.",
"Can I buy a condo in Minneapolis with a low down payment?": "¿Puedo comprar un condominio en Minneapolis con un pago inicial bajo?",
"Often, yes, if the building meets Fannie Mae, Freddie Mac or FHA rules. For condos that don't, we offer": "A menudo, sí, si el edificio cumple las reglas de Fannie Mae, Freddie Mac o FHA. Para los condominios que no las cumplen, ofrecemos",
", which usually need a larger down payment.": ", que normalmente requieren un pago inicial mayor.",
"Do I need a Truth in Sale of Housing report to buy in St. Paul?": "¿Necesito un informe Truth in Sale of Housing para comprar en St. Paul?",
"The seller does. St. Paul requires a Truth in Sale of Housing report within three days of listing a house, duplex, condo or townhome, and it must be available to buyers. Read it before you make an offer.":
  "Lo necesita el vendedor. St. Paul exige un informe Truth in Sale of Housing dentro de los tres días posteriores a poner en venta una casa, dúplex, condominio o casa adosada, y debe estar disponible para los compradores. Léelo antes de hacer una oferta.",
"Can I buy an older St. Paul home that needs work?": "¿Puedo comprar una casa antigua en St. Paul que necesita trabajo?",
"renovation loan": "préstamo para renovación",
"lets you finance the purchase and the repairs or upgrades in one loan, based on the home's value after the work is done.": "te permite financiar la compra y las reparaciones o mejoras en un solo préstamo, según el valor de la casa una vez terminado el trabajo.",
"lets you finance the purchase and the repairs in one loan, based on the home's value after the work is done.": "te permite financiar la compra y las reparaciones en un solo préstamo, según el valor de la casa una vez terminado el trabajo.",
"Should I use the builder's lender in Lakeville?": "¿Debo usar el prestamista del constructor en Lakeville?",
"Should I use the builder's lender in Shakopee?": "¿Debo usar el prestamista del constructor en Shakopee?",
"Not automatically. Builder incentives can be worth it, but they sometimes come with a higher rate or fees. Get a quote from us too, and we'll compare both offers before you decide.":
  "No necesariamente. Los incentivos del constructor pueden valer la pena, pero a veces vienen con una tasa o cargos más altos. Pídenos también una cotización y compararemos ambas ofertas antes de que decidas.",
"What is the 2027 conforming loan limit in Dakota County?": "¿Cuál es el límite de préstamo conforme 2027 en el condado de Dakota?",
"$855,400 for a one-unit home. Loans above that are jumbo loans.": "$855,400 para una vivienda de una unidad. Los préstamos por encima de ese monto son préstamos jumbo.",
"Do you lend in Eagan, Burnsville and Apple Valley?": "¿Prestan en Eagan, Burnsville y Apple Valley?",
"Yes. We lend across Dakota County, including Lakeville, Eagan, Burnsville, Apple Valley, Rosemount, Farmington, Inver Grove Heights and Hastings.":
  "Sí. Prestamos en todo el condado de Dakota, incluidos Lakeville, Eagan, Burnsville, Apple Valley, Rosemount, Farmington, Inver Grove Heights y Hastings.",
"Are there USDA loans in Scott County?": "¿Hay préstamos USDA en el condado de Scott?",
"Yes, in eligible rural areas outside the larger cities. USDA loans need 0% down, but the home must be in an eligible area and your household income must be under the program's limit.":
  "Sí, en zonas rurales elegibles fuera de las ciudades más grandes. Los préstamos USDA requieren 0% de pago inicial, pero la casa debe estar en una zona elegible y los ingresos de tu hogar deben estar por debajo del límite del programa.",
"Are there USDA loans in Anoka County?": "¿Hay préstamos USDA en el condado de Anoka?",
"Yes, in eligible rural areas. USDA loans need 0% down, but the home must be in an eligible area and your household income must be under the program's limit.":
  "Sí, en zonas rurales elegibles. Los préstamos USDA requieren 0% de pago inicial, pero la casa debe estar en una zona elegible y los ingresos de tu hogar deben estar por debajo del límite del programa.",
"Do you lend in Coon Rapids, Andover and Ramsey?": "¿Prestan en Coon Rapids, Andover y Ramsey?",
"Yes. We lend across Anoka County, including Blaine, Coon Rapids, Andover, Ramsey, Anoka, Ham Lake, Lino Lakes and Fridley.":
  "Sí. Prestamos en todo el condado de Anoka, incluidos Blaine, Coon Rapids, Andover, Ramsey, Anoka, Ham Lake, Lino Lakes y Fridley.",
"Is there down payment assistance in Ohio?": "¿Hay ayuda para el pago inicial en Ohio?",
"Yes. The Ohio Housing Finance Agency's Your Choice! program gives 2.5% or 5% of the purchase price toward the down payment and closing costs, forgiven after seven years. Grants for Grads adds a discounted rate for recent college graduates, and Ohio Heroes does the same for teachers, nurses, first responders and veterans. Income and price limits apply.":
  "Sí. El programa Your Choice! de la Agencia de Financiamiento de Vivienda de Ohio da 2.5% o 5% del precio de compra para el pago inicial y los costos de cierre, perdonado después de siete años. Grants for Grads agrega una tasa con descuento para recién graduados universitarios, y Ohio Heroes hace lo mismo para maestros, enfermeros, socorristas y veteranos. Aplican límites de ingresos y de precio.",
"Who pays the conveyance fee in Ohio?": "¿Quién paga la tarifa de transferencia en Ohio?",
"The seller. Ohio charges $1 per $1,000 of the sale price statewide, and counties can add up to $3 per $1,000 more. Buyers pay their own loan and title costs.":
  "El vendedor. Ohio cobra $1 por cada $1,000 del precio de venta en todo el estado, y los condados pueden sumar hasta $3 por cada $1,000. Los compradores pagan sus propios costos de préstamo y de título.",
"Are Ohio property taxes paid in arrears?": "¿Los impuestos sobre la propiedad en Ohio se pagan con atraso?",
"Yes. Ohio property taxes are paid a year behind, in two installments. At closing the seller usually credits you for the taxes owed for their time in the home, and you pay that bill when it comes due.":
  "Sí. En Ohio, los impuestos sobre la propiedad se pagan con un año de atraso, en dos cuotas. En el cierre, el vendedor normalmente te acredita los impuestos correspondientes al tiempo que vivió en la casa, y tú pagas esa factura cuando vence.",
"Do you lend in Youngstown and the Mahoning Valley?": "¿Prestan en Youngstown y el valle de Mahoning?",
"Yes. See our guide to": "Sí. Consulta nuestra guía de",
"Youngstown and Mahoning County home loans": "préstamos hipotecarios en Youngstown y el condado de Mahoning",
". We lend across Ohio.": ". Prestamos en todo Ohio.",
"Can I buy a Youngstown home that needs work?": "¿Puedo comprar una casa en Youngstown que necesita trabajo?",
"Can I finance a rental in Youngstown?": "¿Puedo financiar un alquiler en Youngstown?",
"Can I finance a rental in Ohio without tax returns?": "¿Puedo financiar un alquiler en Ohio sin declaraciones de impuestos?",
"qualifies you on the property's rent instead of your income, and works for single-family and 2–4 unit rentals.": "te permite calificar con la renta de la propiedad en lugar de tus ingresos, y funciona para alquileres unifamiliares y de 2 a 4 unidades.",
"Can I use Minnesota Housing down payment help with a bank statement loan?": "¿Puedo usar la ayuda para el pago inicial de Minnesota Housing con un préstamo con estados de cuenta?",
"Usually not. Minnesota Housing's Start Up and Step Up programs pair with conventional and government loans that use standard income documents. If your tax returns show enough income, they may fit; if not, a bank statement loan with a larger down payment is the usual path. We'll compare both.":
  "Normalmente no. Los programas Start Up y Step Up de Minnesota Housing se combinan con préstamos convencionales y del gobierno que usan documentos de ingresos estándar. Si tus declaraciones de impuestos muestran ingresos suficientes, pueden funcionar; si no, lo habitual es un préstamo con estados de cuenta y un pago inicial mayor. Comparamos ambas opciones.",
"Does being self-employed change Minnesota's mortgage registry tax?": "¿Trabajar por tu cuenta cambia el impuesto de registro hipotecario de Minnesota?",
"No. Buyers pay the 0.23% mortgage registry tax on the loan amount (0.24% in Hennepin and Ramsey counties) no matter how they qualify.":
  "No. Los compradores pagan el impuesto de registro hipotecario de 0.23% del monto del préstamo (0.24% en los condados de Hennepin y Ramsey) sin importar cómo califiquen.",
"Can I use OHFA down payment help with a bank statement loan?": "¿Puedo usar la ayuda de OHFA para el pago inicial con un préstamo con estados de cuenta?",
"Usually not. OHFA's programs pair with conventional, FHA, VA and USDA loans that use standard income documents. If your tax returns show enough income, they may fit; if not, a bank statement loan with a larger down payment is the usual path.":
  "Normalmente no. Los programas de OHFA se combinan con préstamos convencionales, FHA, VA y USDA que usan documentos de ingresos estándar. Si tus declaraciones de impuestos muestran ingresos suficientes, pueden funcionar; si no, lo habitual es un préstamo con estados de cuenta y un pago inicial mayor.",
"Own a business, work 1099 or consult? Qualify in Minneapolis, St. Paul and across the Twin Cities with bank statements, 1099s, a P&L or your assets instead of tax returns.":
  "¿Tienes un negocio, trabajas con 1099 o eres consultor? Califica en Minneapolis, St. Paul y en todas las Ciudades Gemelas con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Own a business, work 1099 or run a trade? Qualify in Youngstown and across Ohio with bank statements, 1099s, a P&L or your assets instead of tax returns.":
  "¿Tienes un negocio, trabajas con 1099 o ejerces un oficio? Califica en Youngstown y en todo Ohio con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Call 480.660.2518": "Llama al 480.660.2518",
"$178K": "$178K", "$302K": "$302K", "$354K": "$354K", "$379K": "$379K", "$380K": "$380K", "$491K": "$491K",
})
_places = {
 "We help buyers in Minneapolis, St. Paul, Bloomington, Lakeville, Eagan, Shakopee, Blaine, Coon Rapids, Plymouth, Maple Grove, Rochester and Duluth.": None,
 "We help buyers in Minneapolis, Bloomington, Edina, Plymouth, Maple Grove, Brooklyn Park, Eden Prairie, Minnetonka, Richfield and St. Louis Park.": None,
 "We help buyers in St. Paul, Roseville, Maplewood, Shoreview, White Bear Lake, New Brighton, Arden Hills, Little Canada and Falcon Heights.": None,
 "We help buyers in Lakeville, Eagan, Burnsville, Apple Valley, Rosemount, Farmington, Inver Grove Heights, Hastings and West St. Paul.": None,
 "We help buyers in Shakopee, Savage, Prior Lake, Jordan, Belle Plaine, Elko New Market and New Prague.": None,
 "We help buyers in Blaine, Coon Rapids, Andover, Ramsey, Anoka, Ham Lake, Lino Lakes, Fridley, Columbia Heights and East Bethel.": None,
 "We help buyers in Youngstown, Boardman, Columbus, Cleveland, Cincinnati, Akron, Dayton, Toledo, Canton and Warren.": None,
 "We help buyers in Youngstown, Boardman, Austintown, Canfield, Poland, Struthers, Campbell, Sebring and Lowellville.": None,
}
for k in _places:
    body = k[len("We help buyers in "):-1]
    a, b = body.rsplit(" and ", 1)
    _t[k] = f"Ayudamos a compradores en {a} y {b}."
T.update(_t)
