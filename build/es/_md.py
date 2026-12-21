# Spanish for the Maryland hub and higher-income Maryland area pages. exec'd after es/_local.py (and es/_se.py, es/_loc_hub.py).
_SEE_ALL = ("Sí. Los compradores independientes en {c} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, "
            "un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. La mayoría de los "
            "programas piden dos años con el negocio, y algunos aceptan uno. Consulta todas las")
_IN = " En lugar de declaraciones de impuestos, puedes calificar con depósitos bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos."
_EN_TAIL = " 2027 conforming loan limits from the FHFA. Maryland transfer tax rules from the Annotated Code of Maryland. Programs, limits and requirements can change. This is not a commitment to lend; all loans are subject to credit approval."
_ES_TAIL = (" Límites de préstamo conforme de 2027 según la FHFA. Reglas del impuesto de transferencia de Maryland según el Código Anotado de Maryland."
            " Los programas, límites y requisitos pueden cambiar. Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito.")
_CITY = {"Maryland": "Maryland", "Bethesda and Chevy Chase": "Bethesda y Chevy Chase", "Potomac and Rockville": "Potomac y Rockville",
         "Annapolis and Severna Park": "Annapolis y Severna Park", "Columbia and Clarksville": "Columbia y Clarksville",
         "Towson and Lutherville": "Towson y Lutherville", "Frederick": "Frederick"}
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
     c: es,
    })
for k, v in {"Bethesda & Chevy Chase": "Bethesda y Chevy Chase", "Potomac & Rockville": "Potomac y Rockville", "Annapolis & Severna Park": "Annapolis y Severna Park",
             "Columbia & Clarksville": "Columbia y Clarksville", "Towson & Lutherville": "Towson y Lutherville"}.items():
    _t[k] = v

_SE = {
 "Maryland is full of consultants, federal contractors, medical practices and small business owners whose tax returns don't show what they really earn.":
   "Maryland está lleno de consultores, contratistas federales, consultorios médicos y dueños de pequeños negocios cuyas declaraciones de impuestos no muestran lo que realmente ganan.",
 "Physicians in private practice, consultants and business owners here often earn more than their tax returns show.":
   "Aquí, médicos con consulta privada, consultores y dueños de negocios a menudo ganan más de lo que muestran sus declaraciones de impuestos.",
 "Business owners, federal contractors and biotech consultants along I-270 often have strong income that their tax returns understate.":
   "Dueños de negocios, contratistas federales y consultores de biotecnología a lo largo de la I-270 a menudo tienen ingresos sólidos que sus declaraciones de impuestos subestiman.",
 "Marine trades, contractors and small business owners around the Bay often write off much of what they earn.":
   "Los oficios marítimos, contratistas y dueños de pequeños negocios alrededor de la Bahía a menudo deducen gran parte de lo que ganan.",
 "Howard County has thousands of independent consultants, IT contractors and small business owners whose write-offs shrink their taxable income.":
   "El condado de Howard tiene miles de consultores independientes, contratistas de informática y dueños de pequeños negocios cuyas deducciones reducen su ingreso gravable.",
 "Small business owners, contractors and 1099 healthcare workers in Baltimore County often earn more than their tax returns show.":
   "Los dueños de pequeños negocios, contratistas y trabajadores de salud 1099 del condado de Baltimore a menudo ganan más de lo que muestran sus declaraciones de impuestos.",
 "Frederick County has builders, contractors and small business owners whose tax returns rarely show what they really earn.":
   "El condado de Frederick tiene constructores, contratistas y dueños de pequeños negocios cuyas declaraciones de impuestos rara vez muestran lo que realmente ganan.",
}
for k, v in _SE.items():
    _t[k] = v; _t[k + " Instead of tax returns, you can qualify on bank deposits, 1099s, a profit and loss statement or your assets."] = v + _IN

_FP = {
 "Median prices: Maryland SDAT (statewide, April to June 2026); Zillow (Bethesda, Annapolis, Columbia, Towson and Frederick, June to September 2026); Bright MLS 12-month median (Potomac, August 2026); Howard County and Baltimore City figures from local MLS reports, fall 2026.":
   "Precios medianos: SDAT de Maryland (estatal, de abril a junio de 2026); Zillow (Bethesda, Annapolis, Columbia, Towson y Frederick, de junio a septiembre de 2026); mediana de 12 meses de Bright MLS (Potomac, agosto de 2026); cifras del condado de Howard y de la ciudad de Baltimore de informes locales del MLS, otoño de 2026.",
 "Median prices: Zillow, median sale prices in Bethesda (August 2026) and Chevy Chase (June 2026), all home types.":
   "Precios medianos: Zillow, precios medianos de venta en Bethesda (agosto de 2026) y Chevy Chase (junio de 2026), todo tipo de viviendas.",
 "Median prices: Bright MLS 12-month median for Potomac via Fox Homes (August 2026); Zillow median sale price for Rockville (August 2026).":
   "Precios medianos: mediana de 12 meses de Bright MLS para Potomac según Fox Homes (agosto de 2026); precio mediano de venta de Zillow para Rockville (agosto de 2026).",
 "Median prices: Zillow, median sale price in Annapolis (September 2026); Bright MLS, median sale price in Severna Park (first quarter of 2026).":
   "Precios medianos: Zillow, precio mediano de venta en Annapolis (septiembre de 2026); Bright MLS, precio mediano de venta en Severna Park (primer trimestre de 2026).",
 "Median prices: Zillow, median sale price in Columbia (June 2026) and typical home value in Clarksville (August 2026).":
   "Precios medianos: Zillow, precio mediano de venta en Columbia (junio de 2026) y valor típico de vivienda en Clarksville (agosto de 2026).",
 "Median prices: Zillow, median sale prices in Towson (August 2026) and Lutherville-Timonium (September 2026), all home types.":
   "Precios medianos: Zillow, precios medianos de venta en Towson (agosto de 2026) y Lutherville-Timonium (septiembre de 2026), todo tipo de viviendas.",
 "Median price: Zillow, median sale price in Frederick, all home types, June 2026.":
   "Precio mediano: Zillow, precio mediano de venta en Frederick, todo tipo de viviendas, junio de 2026.",
}
for k, v in _FP.items(): _t[k + _EN_TAIL] = v + _ES_TAIL

for k in ["We help buyers in Bethesda, Chevy Chase, Potomac, Rockville, Annapolis, Severna Park, Columbia, Ellicott City, Towson, Frederick, Baltimore and Eldersburg.",
          "We help buyers in Bethesda, Chevy Chase, Kensington, Garrett Park, North Bethesda, Somerset, Friendship Heights and Silver Spring.",
          "We help buyers in Potomac, Rockville, North Potomac, Gaithersburg, Darnestown, Travilah, King Farm, Twinbrook and North Bethesda.",
          "We help buyers in Annapolis, Severna Park, Arnold, Crofton, Davidsonville, Edgewater, Pasadena, Gambrills and Millersville.",
          "We help buyers in Columbia, Clarksville, River Hill, Fulton, Maple Lawn, Highland, Elkridge, Laurel and Glenelg.",
          "We help buyers in Towson, Lutherville, Timonium, Ruxton, Riderwood, Cockeysville, Hunt Valley, Rodgers Forge and Parkville.",
          "We help buyers in Frederick, Urbana, Ballenger Creek, Walkersville, Middletown, Brunswick, Thurmont, New Market and Mount Airy."]:
    a, b = k[len("We help buyers in "):-1].rsplit(" and ", 1)
    _t[k] = f"Ayudamos a compradores en {a} y {b}."

_t.update({
"Call 480.660.2518": "Llama al 480.660.2518",
"All of Maryland": "Todo Maryland", "Statewide": "Estatal", "By city": "Por zona",
"Montgomery County": "Condado de Montgomery", "Anne Arundel County": "Condado de Anne Arundel", "Howard County": "Condado de Howard",
"Baltimore County": "Condado de Baltimore", "Baltimore City": "Ciudad de Baltimore", "Frederick County": "Condado de Frederick",
"Baltimore, MD": "Baltimore, MD", "Eldersburg, MD": "Eldersburg, MD", "Ellicott City, MD": "Ellicott City, MD", "Frederick, MD": "Frederick, MD",
"Bethesda": "Bethesda", "Potomac": "Potomac", "Annapolis": "Annapolis", "Columbia": "Columbia", "Towson": "Towson",
"From Bethesda and Potomac to Annapolis and Baltimore.": "Desde Bethesda y Potomac hasta Annapolis y Baltimore.",
"Maryland home loans · From Bethesda to the Bay": "Préstamos hipotecarios en Maryland · Desde Bethesda hasta la Bahía",
"Bethesda · Chevy Chase · Montgomery County": "Bethesda · Chevy Chase · Condado de Montgomery",
"Potomac · Rockville · Montgomery County": "Potomac · Rockville · Condado de Montgomery",
"Annapolis · Severna Park · Anne Arundel County": "Annapolis · Severna Park · Condado de Anne Arundel",
"Columbia · Clarksville · Howard County": "Columbia · Clarksville · Condado de Howard",
"Towson · Lutherville-Timonium · Baltimore County": "Towson · Lutherville-Timonium · Condado de Baltimore",
"Frederick · Urbana · Frederick County": "Frederick · Urbana · Condado de Frederick",
# glance + stats
"Maryland median (Q2 2026)": "Mediana en Maryland (2.º trim. 2026)", "2027 limit, most counties": "Límite 2027, mayoría de condados",
"Montgomery and Frederick": "Montgomery y Frederick", "2027 high-balance limit": "Límite de alto saldo 2027",
"Bethesda median sale price": "Precio mediano de venta en Bethesda", "Chevy Chase median": "Mediana en Chevy Chase",
"Potomac median (12 mo.)": "Mediana en Potomac (12 meses)", "Rockville median": "Mediana en Rockville",
"Annapolis median sale price": "Precio mediano de venta en Annapolis", "Severna Park median (Q1 2026)": "Mediana en Severna Park (1.er trim. 2026)",
"Columbia median sale price": "Precio mediano de venta en Columbia", "Clarksville typical value": "Valor típico en Clarksville",
"Towson median sale price": "Precio mediano de venta en Towson", "Lutherville-Timonium median": "Mediana en Lutherville-Timonium",
"Frederick median sale price": "Precio mediano de venta en Frederick",
"$1.05M": "$1.05 M", "$1.21M": "$1.21 M", "$1.24M": "$1.24 M",
"statewide median sale price, April to June 2026": "precio mediano de venta estatal, de abril a junio de 2026",
"2027 high-balance limit in Montgomery, Frederick and other DC-area counties": "Límite de alto saldo de 2027 en Montgomery, Frederick y otros condados del área de DC",
"median sale price in Bethesda, August 2026": "precio mediano de venta en Bethesda, agosto de 2026",
"2027 conforming high-balance limit in Montgomery County": "Límite conforme de alto saldo de 2027 en el condado de Montgomery",
"2027 conforming high-balance limit in Frederick County": "Límite conforme de alto saldo de 2027 en el condado de Frederick",
"per $500: Montgomery's top recordation tax rate, on the part of a price over $1 million": "por cada $500: la tasa más alta del impuesto de registro de Montgomery, sobre la parte del precio que supera $1 millón",
"12-month median sale price in Potomac, August 2026": "precio mediano de venta de 12 meses en Potomac, agosto de 2026",
"median sale price in Rockville, August 2026": "precio mediano de venta en Rockville, agosto de 2026",
"median sale price in Annapolis, September 2026": "precio mediano de venta en Annapolis, septiembre de 2026",
"median sale price in Severna Park, first quarter of 2026": "precio mediano de venta en Severna Park, primer trimestre de 2026",
"Anne Arundel's county transfer tax on sales of $1 million or more": "impuesto de transferencia del condado de Anne Arundel en ventas de $1 millón o más",
"median sale price in Columbia, June 2026": "precio mediano de venta en Columbia, junio de 2026",
"typical home value in Clarksville, August 2026": "valor típico de vivienda en Clarksville, agosto de 2026",
"Howard County's transfer tax, plus $2.50 per $500 in recordation tax": "impuesto de transferencia del condado de Howard, más $2.50 por cada $500 de impuesto de registro",
"median sale price in Towson, August 2026": "precio mediano de venta en Towson, agosto de 2026",
"median sale price in Lutherville-Timonium, September 2026": "precio mediano de venta en Lutherville-Timonium, septiembre de 2026",
"Baltimore County's transfer tax, plus $2.50 per $500 in recordation tax": "impuesto de transferencia del condado de Baltimore, más $2.50 por cada $500 de impuesto de registro",
"median sale price in Frederick, June 2026": "precio mediano de venta en Frederick, junio de 2026",
"county transfer tax: Frederick County doesn't charge one": "de impuesto de transferencia del condado: Frederick no lo cobra",
"median sale price": "precio mediano de venta",
"Home prices across Maryland": "Precios de vivienda en Maryland",
"Recent median sale prices. Choose an area for local loan options.": "Precios medianos de venta recientes. Elige una zona para ver opciones de préstamo locales.",
# who we help
"Physicians in private practice": "Médicos con consulta privada", "Attorneys and partners": "Abogados y socios", "Federal contractors": "Contratistas federales",
"Biotech consultants": "Consultores de biotecnología", "Marine and boating trades": "Oficios marítimos y náuticos", "IT and defense contractors": "Contratistas de informática y defensa",
# ledes
"Buy or refinance anywhere in Maryland with a wholesale lender that shops many lenders for you and knows each county's transfer and recordation taxes.":
  "Compra o refinancia en cualquier parte de Maryland con un prestamista al por mayor que compara muchos prestamistas por ti y conoce los impuestos de transferencia y de registro de cada condado.",
"From condos near Bethesda Row to single-family homes in Edgemoor and Kenwood, we shop jumbo and high-balance lenders to finance your home in Montgomery County's close-in suburbs.":
  "Desde condominios cerca de Bethesda Row hasta casas unifamiliares en Edgemoor y Kenwood, comparamos prestamistas jumbo y de alto saldo para financiar tu casa en los suburbios cercanos del condado de Montgomery.",
"From estates in Potomac to townhomes in King Farm and Twinbrook, we shop wholesale lenders for buyers along the I-270 corridor, from executives to biotech and federal employees.":
  "Desde fincas en Potomac hasta casas adosadas en King Farm y Twinbrook, comparamos prestamistas al por mayor para compradores a lo largo del corredor de la I-270, desde ejecutivos hasta empleados de biotecnología y del gobierno federal.",
"From historic downtown Annapolis to waterfront homes on the Severn and Magothy, we shop wholesale lenders for Anne Arundel County buyers, including Naval Academy and Fort Meade families.":
  "Desde el centro histórico de Annapolis hasta casas frente al agua en los ríos Severn y Magothy, comparamos prestamistas al por mayor para compradores del condado de Anne Arundel, incluidas familias de la Academia Naval y de Fort Meade.",
"From townhomes in Columbia's villages to new construction in River Hill and Clarksville, we shop wholesale lenders to finance your home anywhere in Howard County.":
  "Desde casas adosadas en los vecindarios de Columbia hasta construcción nueva en River Hill y Clarksville, comparamos prestamistas al por mayor para financiar tu casa en cualquier parte del condado de Howard.",
"From Rodgers Forge rowhomes to classic homes in Ruxton and Lutherville, we shop wholesale lenders to finance your home in Baltimore County's north suburbs.":
  "Desde casas en hilera en Rodgers Forge hasta casas clásicas en Ruxton y Lutherville, comparamos prestamistas al por mayor para financiar tu casa en los suburbios del norte del condado de Baltimore.",
"From downtown Frederick to new construction in Urbana and Ballenger Creek, we shop wholesale lenders for buyers relocating from DC and families near Fort Detrick.":
  "Desde el centro de Frederick hasta construcción nueva en Urbana y Ballenger Creek, comparamos prestamistas al por mayor para compradores que se mudan desde DC y familias cerca de Fort Detrick.",
"Own a business, work 1099 or consult? Qualify in Bethesda, Annapolis, Howard County, Baltimore and across Maryland with bank statements, 1099s, a P&L or your assets instead of tax returns.":
  "¿Tienes un negocio, trabajas con formularios 1099 o eres consultor? Califica en Bethesda, Annapolis, el condado de Howard, Baltimore y en todo Maryland con estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
# know-how
"Closing taxes add up": "Los impuestos de cierre suman",
"Maryland charges a state transfer tax, a county transfer tax in most counties and a recordation tax. Together they can run 1.5% to 3% of the price, so we put them in your cash-to-close estimate from day one.":
  "Maryland cobra un impuesto estatal de transferencia, un impuesto de transferencia del condado en la mayoría de los condados y un impuesto de registro. En conjunto pueden sumar del 1.5% al 3% del precio, así que los incluimos en tu estimado de efectivo para el cierre desde el primer día.",
"The Maryland Mortgage Program's 1st Time Advantage loans come with $6,000, or 3% to 5% of the loan, as a 0% deferred second loan you repay when you sell or refinance. Income and price limits apply.":
  "Los préstamos 1st Time Advantage del Maryland Mortgage Program incluyen $6,000, o del 3% al 5% del préstamo, como un segundo préstamo diferido al 0% que pagas cuando vendes o refinancias. Aplican límites de ingresos y de precio.",
"Two loan limits": "Dos límites de préstamo",
"In Montgomery, Frederick, Prince George's and Charles counties, the 2027 conforming limit is $1,283,100. In most of the rest of Maryland it's $855,400.":
  "En los condados de Montgomery, Frederick, Prince George's y Charles, el límite conforme de 2027 es $1,283,100. En la mayor parte del resto de Maryland es $855,400.",
"Tiered recordation tax": "Impuesto de registro por niveles",
"Montgomery County's recordation tax rises in tiers: $4.45 per $500 on the first $500,000, climbing to $11.35 per $500 on the part of the price over $1 million. State and county transfer taxes come on top.":
  "El impuesto de registro del condado de Montgomery sube por niveles: $4.45 por cada $500 sobre los primeros $500,000, hasta $11.35 por cada $500 sobre la parte del precio que supera $1 millón. Los impuestos de transferencia estatal y del condado se suman.",
"High-balance or jumbo": "Alto saldo o jumbo",
"With a $1,283,100 limit in Montgomery County, a bigger down payment can keep many Bethesda homes in conforming territory. Above it, we compare jumbo lenders.":
  "Con un límite de $1,283,100 en el condado de Montgomery, un pago inicial mayor puede mantener muchas casas de Bethesda dentro del préstamo conforme. Por encima, comparamos prestamistas jumbo.",
"Condos and co-ops": "Condominios y cooperativas",
"Downtown Bethesda and Chevy Chase have many condo buildings. We review the HOA early, and offer non-warrantable condo loans for buildings that don't meet Fannie Mae's rules.":
  "El centro de Bethesda y Chevy Chase tienen muchos edificios de condominios. Revisamos pronto la asociación (HOA) y ofrecemos préstamos para condominios no garantizables para edificios que no cumplen las reglas de Fannie Mae.",
"Doctors and researchers": "Médicos e investigadores",
"With NIH, Walter Reed and Suburban Hospital nearby, many buyers are physicians. Our doctor loans offer as little as 0% down and no PMI.":
  "Con NIH, Walter Reed y Suburban Hospital cerca, muchos compradores son médicos. Nuestros préstamos para médicos ofrecen desde 0% de pago inicial y sin PMI.",
"Jumbo is common": "Lo jumbo es común",
"Many detached homes here sell above the conforming limit. We compare jumbo lenders side by side, and many start at 10% to 20% down with several months of reserves.":
  "Muchas casas independientes aquí se venden por encima del límite conforme. Comparamos prestamistas jumbo lado a lado, y muchos empiezan con un pago inicial de 10% a 20% y varios meses de reservas.",
"Buying before you sell": "Comprar antes de vender",
"Moving up? Depending on your income and equity, you may carry both payments, use a bridge loan or tap a HELOC on your current home for the down payment.":
  "¿Buscas una casa más grande? Según tus ingresos y tu plusvalía, podrías sostener ambos pagos, usar un préstamo puente o usar una HELOC sobre tu casa actual para el pago inicial.",
"Large lots and estates": "Terrenos grandes y fincas",
"Some Potomac homes sit on acreage or have well and septic. We check that the property type, acreage and appraisal fit your loan before you're under contract.":
  "Algunas casas en Potomac están en terrenos amplios o tienen pozo y fosa séptica. Verificamos que el tipo de propiedad, el terreno y la tasación encajen con tu préstamo antes de firmar el contrato.",
"County taxes": "Impuestos del condado",
"Anne Arundel charges a recordation tax of $7 per $1,000 of the price, plus a county transfer tax of 1%, or 1.5% on sales of $1 million or more. The state's 0.5% transfer tax comes on top.":
  "Anne Arundel cobra un impuesto de registro de $7 por cada $1,000 del precio, más un impuesto de transferencia del condado del 1%, o 1.5% en ventas de $1 millón o más. El impuesto estatal de transferencia del 0.5% se suma.",
"Waterfront homes": "Casas frente al agua",
"Homes on the water often need flood insurance, and piers, bulkheads and Critical Area rules can affect the appraisal. Send us the listing early so we can plan for all of it.":
  "Las casas frente al agua a menudo necesitan seguro contra inundaciones, y los muelles, los muros de contención y las reglas del Área Crítica pueden afectar la tasación. Envíanos el anuncio pronto para planificarlo todo.",
"Military buyers": "Compradores militares",
"With the Naval Academy and Fort Meade close by, VA loans are common here. They allow 0% down with no monthly mortgage insurance, and we compare VA lenders for you.":
  "Con la Academia Naval y Fort Meade cerca, los préstamos VA son comunes aquí. Permiten 0% de pago inicial sin seguro hipotecario mensual, y comparamos prestamistas VA por ti.",
"Howard County taxes": "Impuestos del condado de Howard",
"Howard County charges a 1.25% county transfer tax and a recordation tax of $2.50 per $500 of the price. The state's 0.5% transfer tax comes on top.":
  "El condado de Howard cobra un impuesto de transferencia del 1.25% y un impuesto de registro de $2.50 por cada $500 del precio. El impuesto estatal de transferencia del 0.5% se suma.",
"Columbia Association charge": "Cargo de la Columbia Association",
"Most Columbia homes pay an annual Columbia Association charge on top of property taxes. We include it in your payment estimate so there are no surprises.":
  "La mayoría de las casas de Columbia pagan un cargo anual de la Columbia Association además de los impuestos prediales. Lo incluimos en tu estimado de pago para que no haya sorpresas.",
"Clarksville and River Hill": "Clarksville y River Hill",
"Many detached homes here sell above the $855,400 conforming limit. We compare jumbo lenders for you, and offer longer rate locks for new construction.":
  "Muchas casas independientes aquí se venden por encima del límite conforme de $855,400. Comparamos prestamistas jumbo por ti y ofrecemos bloqueos de tasa más largos para construcción nueva.",
"Baltimore County taxes": "Impuestos del condado de Baltimore",
"Baltimore County charges a 1.5% county transfer tax and a recordation tax of $2.50 per $500 of the price. The state's 0.5% transfer tax comes on top.":
  "El condado de Baltimore cobra un impuesto de transferencia del 1.5% y un impuesto de registro de $2.50 por cada $500 del precio. El impuesto estatal de transferencia del 0.5% se suma.",
"Older homes": "Casas antiguas",
"Many homes in Towson and Ruxton were built decades ago. A renovation loan can finance the home and the updates together.":
  "Muchas casas en Towson y Ruxton se construyeron hace décadas. Un préstamo de renovación puede financiar la casa y las mejoras juntas.",
"Ruxton and Riderwood": "Ruxton y Riderwood",
"Larger homes in Ruxton and Riderwood often sell above the $855,400 conforming limit. We compare jumbo lenders side by side.":
  "Las casas más grandes en Ruxton y Riderwood a menudo se venden por encima del límite conforme de $855,400. Comparamos prestamistas jumbo lado a lado.",
"No county transfer tax": "Sin impuesto de transferencia del condado",
"Frederick County doesn't charge a county transfer tax. You'll see the state's 0.5% transfer tax and a county recordation tax of $7 per $500 of the price.":
  "El condado de Frederick no cobra impuesto de transferencia del condado. Verás el impuesto estatal de transferencia del 0.5% y un impuesto de registro del condado de $7 por cada $500 del precio.",
"Building in Urbana or another new community? We can offer longer rate locks and compare builder incentives against our quote.":
  "¿Vas a construir en Urbana u otra comunidad nueva? Podemos ofrecer bloqueos de tasa más largos y comparar los incentivos del constructor con nuestra cotización.",
"A DC-area loan limit": "Un límite de préstamo del área de DC",
"Frederick County shares the Washington area's $1,283,100 high-balance limit, so larger homes can often stay conforming instead of jumbo.":
  "El condado de Frederick comparte el límite de alto saldo de $1,283,100 del área de Washington, así que las casas más grandes a menudo pueden seguir siendo conformes en lugar de jumbo.",
# FAQs
"What is the conforming loan limit in Maryland for 2027?": "¿Cuál es el límite de préstamo conforme en Maryland para 2027?",
"$855,400 for a one-unit home in most counties. In Montgomery, Frederick, Prince George's and Charles counties it's $1,283,100, and in Calvert County it's $1,209,750. Above those amounts, you'll need a jumbo loan.":
  "$855,400 para una vivienda de una unidad en la mayoría de los condados. En los condados de Montgomery, Frederick, Prince George's y Charles es $1,283,100, y en el condado de Calvert es $1,209,750. Por encima de esos montos, necesitarás un préstamo jumbo.",
"Do first-time buyers in Maryland pay transfer tax?": "¿Los compradores primerizos en Maryland pagan impuesto de transferencia?",
"First-time Maryland buyers who'll live in the home get a reduced state transfer tax of 0.25%, and the seller pays it. County transfer and recordation taxes still apply unless your county offers its own exemption.":
  "Los compradores primerizos en Maryland que vivirán en la casa obtienen un impuesto estatal de transferencia reducido del 0.25%, y lo paga el vendedor. Los impuestos de transferencia del condado y de registro siguen aplicando, salvo que tu condado ofrezca su propia exención.",
"Is there down payment assistance in Maryland?": "¿Hay ayuda para el pago inicial en Maryland?",
"Yes. The Maryland Mortgage Program's 1st Time Advantage loans pair a 30-year fixed mortgage with $6,000, or 3%, 4% or 5% of the loan, as a 0% deferred second loan. Some counties, including Montgomery, add their own programs. Income and price limits apply.":
  "Sí. Los préstamos 1st Time Advantage del Maryland Mortgage Program combinan una hipoteca fija a 30 años con $6,000, o 3%, 4% o 5% del préstamo, como un segundo préstamo diferido al 0%. Algunos condados, como Montgomery, agregan sus propios programas. Aplican límites de ingresos y de precio.",
"How much are closing taxes in Maryland?": "¿Cuánto son los impuestos de cierre en Maryland?",
"It depends on the county. You'll see a 0.5% state transfer tax, a county transfer tax in most counties (1.25% in Howard, 1.5% in Baltimore County, none in Frederick) and a recordation tax that ranges from $2.50 to $7 per $500 of the price, with tiered rates in Montgomery County. Buyers and sellers often split them, but it's negotiable.":
  "Depende del condado. Verás un impuesto estatal de transferencia del 0.5%, un impuesto de transferencia del condado en la mayoría de los condados (1.25% en Howard, 1.5% en el condado de Baltimore, ninguno en Frederick) y un impuesto de registro que va de $2.50 a $7 por cada $500 del precio, con tasas por niveles en el condado de Montgomery. Compradores y vendedores a menudo los dividen, pero es negociable.",
"Which Maryland areas do you lend in?": "¿En qué zonas de Maryland prestan?",
"All of them. We have local guides for": "En todas. Tenemos guías locales para",
", and we lend across the state.": ", y prestamos en todo el estado.",
"How much do I need to put down on a home in Bethesda?": "¿Cuánto necesito de pago inicial para una casa en Bethesda?",
"At Bethesda's median of about $1,207,000, 5% down keeps the loan under the $1,283,100 high-balance limit, so you may not need a jumbo loan. Above the limit, many jumbo lenders start at 10% to 20% down.":
  "A la mediana de Bethesda de unos $1,207,000, un 5% de pago inicial mantiene el préstamo por debajo del límite de alto saldo de $1,283,100, así que quizá no necesites un préstamo jumbo. Por encima del límite, muchos prestamistas jumbo empiezan con un pago inicial de 10% a 20%.",
"How is the recordation tax calculated in Montgomery County?": "¿Cómo se calcula el impuesto de registro en el condado de Montgomery?",
"In tiers. The first $500,000 of the price is taxed at $4.45 per $500, then $6.75 up to $600,000, $10.20 up to $750,000, $10.78 up to $1 million and $11.35 per $500 above that. State and county transfer taxes are added on top.":
  "Por niveles. Los primeros $500,000 del precio pagan $4.45 por cada $500, luego $6.75 hasta $600,000, $10.20 hasta $750,000, $10.78 hasta $1 millón y $11.35 por cada $500 por encima. Los impuestos de transferencia estatal y del condado se suman.",
"What is the 2027 conforming loan limit in Montgomery County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Montgomery?",
"What is the 2027 conforming loan limit in Frederick County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Frederick?",
"What is the 2027 conforming loan limit in Anne Arundel County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Anne Arundel?",
"What is the 2027 conforming loan limit in Baltimore County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Baltimore?",
"What is the 2027 conforming loan limit in Howard County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Howard?",
"$1,283,100 for a one-unit home. Loans up to that amount can be conforming high-balance loans; above it, you'll need a jumbo loan.":
  "$1,283,100 para una vivienda de una unidad. Los préstamos hasta ese monto pueden ser préstamos conformes de alto saldo; por encima, necesitarás un préstamo jumbo.",
"$855,400 for a one-unit home. Loans above that amount are jumbo loans.": "$855,400 para una vivienda de una unidad. Los préstamos por encima de ese monto son préstamos jumbo.",
"Do you offer doctor loans in Bethesda?": "¿Ofrecen préstamos para médicos en Bethesda?",
"offer as little as 0% down and no PMI for physicians, dentists and other medical professionals, including residents and fellows.":
  "ofrecen desde 0% de pago inicial y sin PMI para médicos, dentistas y otros profesionales de la salud, incluidos residentes y becarios.",
"How much do I need to put down on a home in Potomac?": "¿Cuánto necesito de pago inicial para una casa en Potomac?",
"At Potomac's 12-month median of about $1,237,000, 5% down keeps the loan under the $1,283,100 high-balance limit. For larger homes, many jumbo lenders start at 10% to 20% down with several months of reserves.":
  "A la mediana de 12 meses de Potomac de unos $1,237,000, un 5% de pago inicial mantiene el préstamo por debajo del límite de alto saldo de $1,283,100. Para casas más grandes, muchos prestamistas jumbo empiezan con un pago inicial de 10% a 20% y varios meses de reservas.",
"What does it take to buy in Rockville?": "¿Qué se necesita para comprar en Rockville?",
"At Rockville's median of about $616,000, a conventional loan with 3% to 5% down or an FHA loan with 3.5% down can work. First-time buyers may also qualify for Maryland Mortgage Program or Montgomery County down payment help.":
  "A la mediana de Rockville de unos $616,000, puede funcionar un préstamo convencional con 3% a 5% de pago inicial o un préstamo FHA con 3.5%. Los compradores primerizos también podrían calificar para ayuda del Maryland Mortgage Program o del condado de Montgomery.",
"Can I buy my next home before selling my current one?": "¿Puedo comprar mi próxima casa antes de vender la actual?",
"How much do I need to put down on a home in Severna Park?": "¿Cuánto necesito de pago inicial para una casa en Severna Park?",
"As little as 3% to 5% on a conventional loan or 0% on a VA loan, within the $855,400 conforming limit. At Severna Park's median of about $725,000, 5% down is about $36,250. Waterfront homes above the limit need a jumbo loan.":
  "Desde 3% a 5% con un préstamo convencional o 0% con un préstamo VA, dentro del límite conforme de $855,400. A la mediana de Severna Park de unos $725,000, un 5% de pago inicial son unos $36,250. Las casas frente al agua por encima del límite necesitan un préstamo jumbo.",
"What is the transfer tax in Anne Arundel County?": "¿Cuál es el impuesto de transferencia en el condado de Anne Arundel?",
"The county transfer tax is 1% of the price, or 1.5% on sales of $1 million or more. Add the 0.5% state transfer tax and a recordation tax of $7 per $1,000. First-time Maryland buyers get a reduced state rate, and the seller pays it.":
  "El impuesto de transferencia del condado es el 1% del precio, o 1.5% en ventas de $1 millón o más. Suma el impuesto estatal de transferencia del 0.5% y un impuesto de registro de $7 por cada $1,000. Los compradores primerizos en Maryland obtienen una tasa estatal reducida, y la paga el vendedor.",
"Do I need flood insurance in Annapolis?": "¿Necesito seguro contra inundaciones en Annapolis?",
"Only if the home is in a special flood hazard area, which includes many waterfront and low-lying properties around Annapolis. We'll check the flood map early so insurance is part of your budget.":
  "Solo si la casa está en una zona especial de riesgo de inundación, que incluye muchas propiedades frente al agua y en zonas bajas alrededor de Annapolis. Revisamos el mapa de inundaciones pronto para que el seguro sea parte de tu presupuesto.",
"Can I use a VA loan in Annapolis?": "¿Puedo usar un préstamo VA en Annapolis?",
"Yes. VA loans allow 0% down with no monthly mortgage insurance for eligible veterans and service members, including Naval Academy and Fort Meade personnel.":
  "Sí. Los préstamos VA permiten 0% de pago inicial sin seguro hipotecario mensual para veteranos y militares elegibles, incluido el personal de la Academia Naval y de Fort Meade.",
"How much do I need to put down on a home in Columbia?": "¿Cuánto necesito de pago inicial para una casa en Columbia?",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on FHA and 0% on VA. At Columbia's median of about $489,000, 3.5% down is about $17,115.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con FHA y 0% con VA. A la mediana de Columbia de unos $489,000, un 3.5% de pago inicial son unos $17,115.",
"What is the transfer tax in Howard County?": "¿Cuál es el impuesto de transferencia en el condado de Howard?",
"Howard County's transfer tax is 1.25% of the price, and the recordation tax is $2.50 per $500. Add the 0.5% state transfer tax, which drops to 0.25% and is paid by the seller for first-time Maryland buyers.":
  "El impuesto de transferencia del condado de Howard es el 1.25% del precio, y el impuesto de registro es $2.50 por cada $500. Suma el impuesto estatal de transferencia del 0.5%, que baja al 0.25% y lo paga el vendedor para compradores primerizos en Maryland.",
"Do Columbia homes have an extra annual charge?": "¿Las casas de Columbia tienen un cargo anual adicional?",
"Most do. Homes within Columbia pay an annual Columbia Association charge that funds the community's pools, paths and facilities. It's billed separately from property taxes, and we include it in your payment estimate.":
  "La mayoría sí. Las casas dentro de Columbia pagan un cargo anual de la Columbia Association que financia las piscinas, senderos e instalaciones de la comunidad. Se factura aparte de los impuestos prediales, y lo incluimos en tu estimado de pago.",
"How much do I need to put down on a home in Towson?": "¿Cuánto necesito de pago inicial para una casa en Towson?",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on FHA and 0% on VA. At Towson's median of about $502,000, 3.5% down is about $17,570.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con FHA y 0% con VA. A la mediana de Towson de unos $502,000, un 3.5% de pago inicial son unos $17,570.",
"What is the transfer tax in Baltimore County?": "¿Cuál es el impuesto de transferencia en el condado de Baltimore?",
"Baltimore County's transfer tax is 1.5% of the price, and the recordation tax is $2.50 per $500. Add the 0.5% state transfer tax, which drops to 0.25% and is paid by the seller for first-time Maryland buyers.":
  "El impuesto de transferencia del condado de Baltimore es el 1.5% del precio, y el impuesto de registro es $2.50 por cada $500. Suma el impuesto estatal de transferencia del 0.5%, que baja al 0.25% y lo paga el vendedor para compradores primerizos en Maryland.",
"Can I finance an older home that needs work?": "¿Puedo financiar una casa antigua que necesita reparaciones?",
"renovation loan": "préstamo de renovación",
"combines the purchase and the repairs in one mortgage, based on the home's value after the work is done.": "combina la compra y las reparaciones en una sola hipoteca, según el valor de la casa después de las obras.",
"How much do I need to put down on a house in Frederick?": "¿Cuánto necesito de pago inicial para una casa en Frederick?",
"As little as 3% on a conventional loan for first-time buyers, 3.5% on FHA, and 0% on VA or on USDA in eligible areas. At Frederick's median of about $433,000, 3.5% down is about $15,155.":
  "Desde 3% con un préstamo convencional para compradores primerizos, 3.5% con FHA, y 0% con VA o con USDA en zonas elegibles. A la mediana de Frederick de unos $433,000, un 3.5% de pago inicial son unos $15,155.",
"Is there a transfer tax in Frederick County?": "¿Hay impuesto de transferencia en el condado de Frederick?",
"There's no county transfer tax. You'll pay the 0.5% state transfer tax, which drops to 0.25% and is paid by the seller for first-time Maryland buyers, plus a recordation tax of $7 per $500 of the price.":
  "No hay impuesto de transferencia del condado. Pagarás el impuesto estatal de transferencia del 0.5%, que baja al 0.25% y lo paga el vendedor para compradores primerizos en Maryland, más un impuesto de registro de $7 por cada $500 del precio.",
"Can I use a USDA loan near Frederick?": "¿Puedo usar un préstamo USDA cerca de Frederick?",
"Some parts of Frederick County may qualify. USDA eligibility depends on the address and your household income, so send us the property and we'll check.":
  "Algunas partes del condado de Frederick podrían calificar. La elegibilidad USDA depende de la dirección y de los ingresos de tu hogar, así que envíanos la propiedad y lo verificamos.",
})
T.update(_t)
