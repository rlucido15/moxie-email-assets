# Spanish for the Silicon Valley local pages, the tech pay page and the California self-employed page.
# exec'd after es/_local.py (and es/_se.py for the self-employed and tech pages).
_SEE_ALL = ("Sí. Los compradores independientes en {c} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, "
            "un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. La mayoría de los "
            "programas piden dos años con el negocio, y algunos aceptan uno. Consulta todas las")
_IN = " En lugar de declaraciones de impuestos, puedes calificar con depósitos bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos."
_EN_TAIL = " Programs, limits and requirements can change. This is not a commitment to lend; all loans are subject to credit approval."
_EN_LIM = " 2027 conforming loan limits from the FHFA."
_EN_CA = " Transfer tax rates from the cities of San Jose and Mountain View and county recorders; RSU rules from the Fannie Mae and Freddie Mac guides."
_FP_TAIL = " Los programas, límites y requisitos pueden cambiar. Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito."
_LIM = " Límites de préstamo conforme de 2027 según la FHFA."
_CA_NOTE = " Tasas del impuesto de transferencia según las ciudades de San José y Mountain View y los registros de los condados; reglas de RSU según las guías de Fannie Mae y Freddie Mac."

_CITY = {"Silicon Valley": "Silicon Valley", "San Jose": "San José", "Palo Alto and Menlo Park": "Palo Alto y Menlo Park",
         "Mountain View and Sunnyvale": "Mountain View y Sunnyvale", "Cupertino and Santa Clara": "Cupertino y Santa Clara"}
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
for st, es in (("California", "California"),):
    _t.update({
     f"Full guide: self-employed loans in {st} →": f"Guía completa: préstamos para independientes en {es}\u00a0→",
     f"Self-employed and ready to buy in {st}?": f"¿Trabajas por tu cuenta y estás listo para comprar en {es}?",
     f"Self-employed home loans · {st}": f"Préstamos para independientes · {es}",
     f"Buying somewhere specific in {st}?": f"¿Vas a comprar en una zona específica de {es}?",
     f"Can you get a mortgage in {st} if you're self-employed?": f"¿Puedes obtener una hipoteca en {es} si trabajas por tu cuenta?",
     f"Can I get a mortgage in {st} if I'm self-employed?": f"¿Puedo obtener una hipoteca en {es} si trabajo por mi cuenta?",
     f"Yes. In {st}, self-employed borrowers can qualify for a mortgage without tax returns by using 12 or 24 months of bank statements, 1099 forms, a CPA-prepared profit and loss statement or their assets. Moxie is a wholesale lender, so we compare these programs across many lenders for you.":
       f"Sí. En {es}, los prestatarios independientes pueden calificar para una hipoteca sin declaraciones de impuestos usando 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos. Moxie es un prestamista al por mayor, así que comparamos estos programas con muchos prestamistas por ti.",
     f"Yes. Self-employed buyers in {st} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Traditional loans work too if your tax returns show enough income.":
       f"Sí. Los compradores independientes en {es} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. Los préstamos tradicionales también funcionan si tus declaraciones muestran suficientes ingresos.",
     st: es,
    })

_SE = {
 "Silicon Valley is full of founders, consultants and contractors whose tax returns show far less than they really earn.":
   "Silicon Valley está lleno de fundadores, consultores y contratistas cuyas declaraciones de impuestos muestran mucho menos de lo que realmente ganan.",
 "San Jose has thousands of small business owners, contractors and consultants whose write-offs shrink their taxable income.":
   "San José tiene miles de dueños de pequeños negocios, contratistas y consultores cuyas deducciones reducen su ingreso gravable.",
 "Founders, investors and consultants here often have income that's real but irregular, or mostly in assets.":
   "Aquí, fundadores, inversionistas y consultores suelen tener ingresos reales pero irregulares, o concentrados en sus activos.",
 "Contractors and consultants who work for the big tech campuses are often paid on 1099s, and their tax returns rarely show what they earn.":
   "Los contratistas y consultores que trabajan para los grandes campus tecnológicos a menudo cobran con formularios 1099, y sus declaraciones de impuestos rara vez muestran lo que ganan.",
 "Independent engineers, consultants and small business owners here often earn more than their tax returns show.":
   "Aquí, ingenieros independientes, consultores y dueños de pequeños negocios a menudo ganan más de lo que muestran sus declaraciones de impuestos.",
}
for k, v in _SE.items():
    _t[k] = v; _t[k + " Instead of tax returns, you can qualify on bank deposits, 1099s, a profit and loss statement or your assets."] = v + _IN

_FP = {
 "Median prices: Zillow median sale prices, all home types, mid-2026 (Santa Clara County, Sunnyvale, Mountain View and Cupertino as of June 2026).":
   "Precios medianos: precios medianos de venta de Zillow, todo tipo de viviendas, mediados de 2026 (condado de Santa Clara, Sunnyvale, Mountain View y Cupertino a junio de 2026).",
 "Median price: Zillow, median sale price in San Jose, all home types, mid-2026.":
   "Precio mediano: Zillow, precio mediano de venta en San José, todo tipo de viviendas, mediados de 2026.",
 "Median prices: MLSListings single-family data for January through August 2026, as reported by Palo Alto Online.":
   "Precios medianos: datos de viviendas unifamiliares de MLSListings de enero a agosto de 2026, según Palo Alto Online.",
 "Median prices: Zillow, median sale prices in Mountain View and Sunnyvale, all home types, June 2026.":
   "Precios medianos: Zillow, precios medianos de venta en Mountain View y Sunnyvale, todo tipo de viviendas, junio de 2026.",
 "Median prices: Zillow, median sale prices in Cupertino (June 2026) and Santa Clara (mid-2026), all home types.":
   "Precios medianos: Zillow, precios medianos de venta en Cupertino (junio de 2026) y Santa Clara (mediados de 2026), todo tipo de viviendas.",
}
for k, v in _FP.items(): _t[k + _EN_LIM + _EN_CA + _EN_TAIL] = v + _LIM + _CA_NOTE + _FP_TAIL

_places = {
 "We help buyers in San Jose, Santa Clara, Sunnyvale, Mountain View, Cupertino, Palo Alto, Menlo Park, Los Altos, Los Gatos, Saratoga, Campbell, Milpitas and Redwood City.": 0,
 "We help buyers in San Jose, Willow Glen, Almaden Valley, Evergreen, Berryessa, Campbell, Milpitas, Los Gatos and Santa Clara.": 0,
 "We help buyers in Palo Alto, Menlo Park, Atherton, Los Altos, Los Altos Hills, Portola Valley, Woodside, Redwood City and Stanford.": 0,
 "We help buyers in Mountain View, Sunnyvale, Los Altos, Cupertino, Santa Clara and Palo Alto.": 0,
 "We help buyers in Cupertino, Santa Clara, Sunnyvale, Saratoga, West San Jose, Los Altos and Campbell.": 0,
}
for k in _places:
    body = k[len("We help buyers in "):-1].replace("San Jose", "San José")
    a, b = body.rsplit(" and ", 1)
    _t[k] = f"Ayudamos a compradores en {a} y {b}."

_t.update({
# ---- labels, chips, cards
"Call 480.660.2518": "Llama al 480.660.2518",
"San Jose, CA": "San José, CA", "Santa Clara County": "Condado de Santa Clara", "Santa Clara": "Santa Clara", "Sunnyvale": "Sunnyvale",
"Mountain View": "Mountain View", "Cupertino": "Cupertino", "Palo Alto": "Palo Alto",
"Palo Alto & Menlo Park": "Palo Alto y Menlo Park", "Mountain View & Sunnyvale": "Mountain View y Sunnyvale", "Cupertino & Santa Clara": "Cupertino y Santa Clara",
"Silicon Valley · Santa Clara and San Mateo counties": "Silicon Valley · Condados de Santa Clara y San Mateo",
"San Jose · Santa Clara County": "San José · Condado de Santa Clara",
"Palo Alto · Menlo Park · Midpeninsula": "Palo Alto · Menlo Park · Midpeninsula",
"Mountain View · Sunnyvale · Santa Clara County": "Mountain View · Sunnyvale · Condado de Santa Clara",
"Cupertino · Santa Clara · Santa Clara County": "Cupertino · Santa Clara · Condado de Santa Clara",
"RSU and bonus income": "Ingresos por RSU y bonos", "RSU and asset income": "Ingresos por RSU y activos", "High-balance loans": "Préstamos de alto saldo",
"Townhomes and condos": "Casas adosadas y condominios",
"2027 high-balance limit": "Límite de alto saldo 2027", "Santa Clara County median": "Mediana del condado de Santa Clara",
"Base property tax": "Impuesto predial base", "1% plus local": "1% más locales",
"San Jose median sale price": "Precio mediano de venta en San José", "20% down at the median": "20% de pago inicial a la mediana",
"Palo Alto single-family median": "Mediana unifamiliar en Palo Alto", "Menlo Park single-family median": "Mediana unifamiliar en Menlo Park",
"Mountain View median": "Mediana en Mountain View", "Sunnyvale median": "Mediana en Sunnyvale",
"Cupertino median": "Mediana en Cupertino", "Santa Clara median": "Mediana en Santa Clara",
"$1.28M": "$1.28 M", "$1.35M": "$1.35 M", "$1.63M": "$1.63 M", "$1.69M": "$1.69 M", "$1.79M": "$1.79 M", "$1.89M": "$1.89 M",
"$2.3M": "$2.3 M", "$3.18M": "$3.18 M", "$3.58M": "$3.58 M", "$4.1M": "$4.1 M",
"12 months": "12 meses", "24 months": "24 meses", "3+ years": "3+ años",
"2027 conforming high-balance limit in Santa Clara and San Mateo counties": "Límite conforme de alto saldo de 2027 en los condados de Santa Clara y San Mateo",
"2027 conforming high-balance limit in Santa Clara County": "Límite conforme de alto saldo de 2027 en el condado de Santa Clara",
"median sale price in Santa Clara County, June 2026": "precio mediano de venta en el condado de Santa Clara, junio de 2026",
"of history can be enough to count time-based RSUs as income": "de historial pueden bastar para contar como ingreso las RSU por tiempo",
"median sale price in San Jose, mid-2026": "precio mediano de venta en San José, mediados de 2026",
"San Jose's Measure E transfer tax applies above this price": "el impuesto de transferencia Measure E de San José aplica por encima de este precio",
"median single-family price in Palo Alto, January to August 2026": "precio mediano unifamiliar en Palo Alto, de enero a agosto de 2026",
"median single-family price in Menlo Park, January to August 2026": "precio mediano unifamiliar en Menlo Park, de enero a agosto de 2026",
"per $1,000: Menlo Park's only transfer tax, the county rate": "por cada $1,000: el único impuesto de transferencia en Menlo Park, la tasa del condado",
"median sale price in Mountain View, June 2026": "precio mediano de venta en Mountain View, junio de 2026",
"median sale price in Sunnyvale, June 2026": "precio mediano de venta en Sunnyvale, junio de 2026",
"median sale price in Cupertino, June 2026": "precio mediano de venta en Cupertino, junio de 2026",
"median sale price in Santa Clara, mid-2026": "precio mediano de venta en Santa Clara, mediados de 2026",
"per $1,000: the only transfer tax in either city, the county rate": "por cada $1,000: el único impuesto de transferencia en ambas ciudades, la tasa del condado",
"median sale price": "precio mediano de venta",
"By city": "Por ciudad", "Home prices across Silicon Valley": "Precios de vivienda en Silicon Valley",
"Recent median sale prices, all home types. Choose a city for local loan options.": "Precios medianos de venta recientes, todo tipo de viviendas. Elige una ciudad para ver opciones de préstamo locales.",
"Startup founders": "Fundadores de startups", "1099 tech workers": "Trabajadores tecnológicos 1099", "1099 tech contractors": "Contratistas tecnológicos 1099",
"Consultants and contractors": "Consultores y contratistas", "Physicians in private practice": "Médicos con consulta privada",
"Self-employed in California": "Independientes en California", "Self-employed loans in California": "Préstamos para independientes en California",
"No tax returns →": "Sin declaraciones de impuestos →",
"Tech pay home loans": "Préstamos para sueldos tecnológicos", "Tech pay loan guide": "Guía de préstamos para sueldos tecnológicos",
"RSU and tech pay loans": "Préstamos con RSU y sueldo tecnológico",
"Qualify with vested RSUs, bonuses and stock, the way tech compensation really works.": "Califica con RSU adquiridas, bonos y acciones, como realmente funciona la compensación tecnológica.",
# ---- hero ledes
"Buy in San Jose, Palo Alto, Mountain View, Sunnyvale, Cupertino or Santa Clara with a wholesale lender that knows how to count RSUs, bonuses and stock, and shops jumbo lenders for you.":
  "Compra en San José, Palo Alto, Mountain View, Sunnyvale, Cupertino o Santa Clara con un prestamista al por mayor que sabe cómo contar las RSU, los bonos y las acciones, y que compara prestamistas jumbo por ti.",
"From a condo near downtown to a house in Willow Glen, Almaden or Evergreen, we shop wholesale lenders to finance your San Jose home, and we know how to count your RSUs and bonus.":
  "Desde un condominio cerca del centro hasta una casa en Willow Glen, Almaden o Evergreen, comparamos prestamistas al por mayor para financiar tu casa en San José, y sabemos cómo contar tus RSU y tu bono.",
"With median single-family prices near $4 million, most buyers here need a jumbo loan. We shop jumbo lenders that count RSUs, bonuses and investment accounts the way your pay actually works.":
  "Con precios medianos unifamiliares cerca de $4 millones, la mayoría de los compradores aquí necesita un préstamo jumbo. Comparamos prestamistas jumbo que cuentan las RSU, los bonos y las cuentas de inversión según cómo realmente te pagan.",
"From townhomes near Castro Street to single-family homes in Cherry Chase or Ortega Park, we shop wholesale lenders and count your RSUs and bonus the way lenders allow.":
  "Desde casas adosadas cerca de Castro Street hasta casas unifamiliares en Cherry Chase u Ortega Park, comparamos prestamistas al por mayor y contamos tus RSU y tu bono como lo permiten los prestamistas.",
"From Cupertino's sought-after school neighborhoods to Santa Clara homes near Levi's Stadium and the chip campuses, we shop wholesale lenders and count your RSUs and bonus.":
  "Desde los codiciados vecindarios escolares de Cupertino hasta las casas de Santa Clara cerca del Levi's Stadium y los campus de chips, comparamos prestamistas al por mayor y contamos tus RSU y tu bono.",
# ---- tech section
"Tech compensation": "Compensación tecnológica",
"Paid in RSUs? Here's how lenders count it": "¿Te pagan con RSU? Así las cuentan los\u00a0prestamistas",
"Paid in RSUs? See how they count ↓": "¿Te pagan con RSU? Mira cómo\u00a0cuentan ↓",
"Most Silicon Valley buyers earn a big share of their pay in RSUs and bonuses. Here's how lenders count it.":
  "La mayoría de los compradores en Silicon Valley recibe una buena parte de su pago en RSU y bonos. Así lo cuentan los prestamistas.",
"Whether you're at a chipmaker in North San Jose or a startup downtown, RSUs and bonuses can count toward your income.":
  "Ya sea que trabajes en un fabricante de chips en el norte de San José o en una startup del centro, las RSU y los bonos pueden contar como ingreso.",
"Executives, founders and early employees often hold more in stock than they earn in salary. Here's how lenders count it.":
  "Ejecutivos, fundadores y primeros empleados suelen tener más en acciones de lo que ganan de salario. Así lo cuentan los prestamistas.",
"If you work at one of the big campuses along Highway 101, much of your pay likely comes as RSUs. Here's how lenders count it.":
  "Si trabajas en uno de los grandes campus a lo largo de la Highway 101, es probable que gran parte de tu pago llegue en RSU. Así lo cuentan los prestamistas.",
"From Apple Park to the chip and cloud campuses in Santa Clara, equity is a big part of pay here. Here's how lenders count it.":
  "Desde Apple Park hasta los campus de chips y de la nube en Santa Clara, las acciones son una gran parte del pago aquí. Así lo cuentan los prestamistas.",
"RSUs": "RSU",
"Vested RSUs in a publicly traded company can count as income, usually after 12 months of history at your current employer and with at least three more years on your vesting schedule.":
  "Las RSU adquiridas de una empresa que cotiza en bolsa pueden contar como ingreso, normalmente con 12 meses de historial con tu empleador actual y al menos tres años más en tu calendario de adquisición.",
"Bonuses": "Bonos",
"Annual bonuses usually count once you have a two-year history with them. With a strong file, a shorter history can work.":
  "Los bonos anuales suelen contar cuando tienes dos años de historial con ellos. Con un expediente sólido, un historial más corto puede funcionar.",
"ESPP and vested stock": "ESPP y acciones adquiridas",
"Shares you already own can fund your down payment or count as reserves. If you sell, we'll document the sale and the deposit.":
  "Las acciones que ya tienes pueden pagar tu pago inicial o contar como reservas. Si vendes, documentamos la venta y el depósito.",
"Starting a new job": "Empezar un nuevo empleo",
"Relocating for a new role? Many programs let you close on a signed offer letter before your first paycheck.":
  "¿Te mudas por un nuevo puesto? Muchos programas te permiten cerrar con una carta de oferta firmada antes de tu primer cheque.",
"H-1B and other visas": "H-1B y otras visas",
"If you have a valid work visa and a Social Security number, you can get a conventional loan on the same terms as a U.S. citizen.":
  "Si tienes una visa de trabajo válida y un número de Seguro Social, puedes obtener un préstamo convencional en las mismas condiciones que un ciudadano estadounidense.",
"Stock-rich, salary-light": "Mucho en acciones, poco salario",
"Founders and early employees can qualify on investment balances with an asset-based loan, instead of salary.":
  "Fundadores y primeros empleados pueden calificar con sus saldos de inversión mediante un préstamo basado en activos, en lugar del salario.",
# ---- local know-how
"High-balance limit": "Límite de alto saldo",
"In Santa Clara and San Mateo counties, the 2027 conforming limit is $1,283,100, so a bigger down payment can keep you out of jumbo territory.":
  "En los condados de Santa Clara y San Mateo, el límite conforme de 2027 es $1,283,100, así que un pago inicial mayor puede evitar que necesites un préstamo jumbo.",
"Transfer taxes": "Impuestos de transferencia",
"Santa Clara County charges $1.10 per $1,000 of the price, usually paid by the seller. San Jose, Palo Alto and Mountain View add $3.30 per $1,000, often split between buyer and seller.":
  "El condado de Santa Clara cobra $1.10 por cada $1,000 del precio, que normalmente paga el vendedor. San José, Palo Alto y Mountain View agregan $3.30 por cada $1,000, que a menudo se divide entre comprador y vendedor.",
"Property taxes": "Impuestos prediales",
"California's base property tax is 1% of your purchase price plus local bonds and fees, and your assessed value can rise at most 2% a year. Expect a supplemental tax bill a few months after closing.":
  "El impuesto predial base de California es el 1% de tu precio de compra más bonos y cargos locales, y tu valor tasado puede subir como máximo 2% al año. Espera una factura de impuesto suplementario unos meses después del cierre.",
"Competitive offers": "Ofertas competitivas",
"Most homes here sell at or over asking. A fully underwritten pre-approval and a plan for the appraisal gap make your offer stronger.":
  "La mayoría de las casas aquí se venden al precio pedido o más. Una preaprobación con suscripción completa y un plan para la diferencia de tasación fortalecen tu oferta.",
"Measure E": "Measure E",
"San Jose adds a transfer tax on sales over $2.3 million: 0.75% up to $5 million, 1% up to $10 million and 1.5% above that, on top of the regular city and county taxes.":
  "San José agrega un impuesto de transferencia en ventas de más de $2.3 millones: 0.75% hasta $5 millones, 1% hasta $10 millones y 1.5% por encima, además de los impuestos regulares de la ciudad y el condado.",
"Jumbo is the norm": "Lo normal es jumbo",
"At these prices most loans are jumbo. Lenders look closely at reserves, so plan to show several months of payments in savings or investment accounts after closing.":
  "A estos precios, la mayoría de los préstamos son jumbo. Los prestamistas revisan con cuidado las reservas, así que planea mostrar varios meses de pagos en ahorros o cuentas de inversión después del cierre.",
"Two counties, two tax rules": "Dos condados, dos reglas de impuestos",
"Palo Alto is in Santa Clara County and adds a $3.30 per $1,000 city transfer tax. Menlo Park is in San Mateo County and charges only the $1.10 per $1,000 county rate.":
  "Palo Alto está en el condado de Santa Clara y agrega un impuesto municipal de transferencia de $3.30 por cada $1,000. Menlo Park está en el condado de San Mateo y cobra solo la tasa del condado de $1.10 por cada $1,000.",
"Asset-based options": "Opciones basadas en activos",
"If your wealth is mostly in stock or investment accounts, an asset-based loan can qualify you on those balances instead of your paycheck.":
  "Si tu patrimonio está sobre todo en acciones o cuentas de inversión, un préstamo basado en activos puede calificarte con esos saldos en lugar de tu cheque de pago.",
"City transfer taxes": "Impuestos municipales de transferencia",
"Mountain View adds $3.30 per $1,000 on top of the county's $1.10, rising to $15 per $1,000 on sales over $6 million. Sunnyvale charges only the county rate.":
  "Mountain View agrega $3.30 por cada $1,000 además de los $1.10 del condado, y sube a $15 por cada $1,000 en ventas de más de $6 millones. Sunnyvale cobra solo la tasa del condado.",
"Many homes here are in HOAs. We'll check the HOA budget and insurance early, since they can affect which loans fit.":
  "Muchas casas aquí están en asociaciones de propietarios (HOA). Revisamos pronto el presupuesto y el seguro de la HOA, porque pueden afectar qué préstamos funcionan.",
"No city transfer tax": "Sin impuesto municipal de transferencia",
"Neither Cupertino nor Santa Clara adds a city transfer tax. You'll see only Santa Clara County's $1.10 per $1,000, usually paid by the seller.":
  "Ni Cupertino ni Santa Clara agregan un impuesto municipal de transferencia. Solo verás los $1.10 por cada $1,000 del condado de Santa Clara, que normalmente paga el vendedor.",
"Jumbo in Cupertino": "Jumbo en Cupertino",
"At a median above $3 million, most Cupertino loans are jumbo. Lenders look closely at reserves, so plan to keep savings after closing.":
  "Con una mediana de más de $3 millones, la mayoría de los préstamos en Cupertino son jumbo. Los prestamistas revisan con cuidado las reservas, así que planea conservar ahorros después del cierre.",
# ---- FAQs
"What is the 2027 conforming loan limit in Santa Clara County?": "¿Cuál es el límite de préstamo conforme de 2027 en el condado de Santa Clara?",
"$1,283,100 for a one-unit home. Loans up to that amount can be conforming high-balance loans; above it, you'll need a jumbo loan.":
  "$1,283,100 para una vivienda de una unidad. Los préstamos hasta ese monto pueden ser préstamos conformes de alto saldo; por encima, necesitarás un préstamo jumbo.",
"Can I use RSU income to qualify for a mortgage?": "¿Puedo usar ingresos por RSU para calificar para una hipoteca?",
"Often, yes. Vested RSUs in a publicly traded company can count as income once you have about 12 months of history at your current employer (24 months for performance-based awards) and your vesting schedule shows they'll continue for at least three more years. Lenders average the value using a longer-term stock price, not today's price. See our":
  "A menudo, sí. Las RSU adquiridas de una empresa que cotiza en bolsa pueden contar como ingreso cuando tienes unos 12 meses de historial con tu empleador actual (24 meses para las otorgadas por desempeño) y tu calendario de adquisición muestra que continuarán al menos tres años más. Los prestamistas promedian el valor con un precio de la acción a más largo plazo, no el de hoy. Consulta nuestra",
"tech pay home loan guide": "guía de préstamos para sueldos tecnológicos",
"Who pays transfer tax in Santa Clara County?": "¿Quién paga el impuesto de transferencia en el condado de Santa Clara?",
"The county tax of $1.10 per $1,000 is usually paid by the seller. San Jose, Palo Alto and Mountain View add a city tax of $3.30 per $1,000 that buyers and sellers often split, and San Jose adds its Measure E tax on sales over $2.3 million. Who pays what is negotiable in your contract.":
  "El impuesto del condado de $1.10 por cada $1,000 normalmente lo paga el vendedor. San José, Palo Alto y Mountain View agregan un impuesto municipal de $3.30 por cada $1,000 que compradores y vendedores a menudo dividen, y San José agrega su impuesto Measure E en ventas de más de $2.3 millones. Quién paga qué se negocia en tu contrato.",
"How much do I need to put down on a jumbo loan?": "¿Cuánto necesito de pago inicial para un préstamo jumbo?",
"Many jumbo lenders start at 10% to 20% down, depending on the loan size, your credit and your reserves. Keeping your loan at or under $1,283,100 lets you use a conforming high-balance loan instead, which can need less down.":
  "Muchos prestamistas jumbo empiezan con un pago inicial de 10% a 20%, según el monto del préstamo, tu crédito y tus reservas. Mantener tu préstamo en $1,283,100 o menos te permite usar un préstamo conforme de alto saldo, que puede requerir menos pago inicial.",
"Which Silicon Valley cities do you lend in?": "¿En qué ciudades de Silicon Valley prestan?",
"All of them. We have local guides for": "En todas. Tenemos guías locales para",
", and we lend across Santa Clara and San Mateo counties and the rest of California.": ", y prestamos en todos los condados de Santa Clara y San Mateo y en el resto de California.",
"How much do I need to put down on a house in San Jose?": "¿Cuánto necesito de pago inicial para una casa en San José?",
"As little as 3% to 5% on a conventional loan, 3.5% on FHA and 0% on VA, within loan limits. At San Jose's median of about $1,346,000, 20% down is about $269,200, which keeps the loan under the $1,283,100 high-balance limit.":
  "Desde 3% a 5% con un préstamo convencional, 3.5% con FHA y 0% con VA, dentro de los límites de préstamo. A la mediana de San José de unos $1,346,000, un 20% de pago inicial son unos $269,200, lo que mantiene el préstamo por debajo del límite de alto saldo de $1,283,100.",
"What is San Jose's Measure E transfer tax?": "¿Qué es el impuesto de transferencia Measure E de San José?",
"A city transfer tax on sales over $2.3 million: 0.75% of the price up to $5 million, 1% from $5 million to $10 million, and 1.5% above $10 million. It's on top of San Jose's regular $3.30 per $1,000 city tax and the county's $1.10 per $1,000.":
  "Un impuesto municipal de transferencia en ventas de más de $2.3 millones: 0.75% del precio hasta $5 millones, 1% de $5 a $10 millones y 1.5% por encima de $10 millones. Se suma al impuesto municipal regular de San José de $3.30 por cada $1,000 y a los $1.10 por cada $1,000 del condado.",
"How much do I need to put down on a jumbo loan in Palo Alto?": "¿Cuánto necesito de pago inicial para un préstamo jumbo en Palo Alto?",
"Many jumbo lenders start at 10% to 20% down. At Palo Alto's single-family median of about $4.1 million, 20% down is about $820,000. Your credit, reserves and loan size set the exact requirement.":
  "Muchos prestamistas jumbo empiezan con un pago inicial de 10% a 20%. A la mediana unifamiliar de Palo Alto de unos $4.1 millones, un 20% de pago inicial son unos $820,000. Tu crédito, tus reservas y el monto del préstamo determinan el requisito exacto.",
"Can I qualify on my stock portfolio instead of my salary?": "¿Puedo calificar con mi cartera de acciones en lugar de mi salario?",
"Yes. An asset-based loan can qualify you on your investment and retirement balances, and vested RSUs can count as income. Many buyers combine salary, RSUs and assets to qualify for the loan they want.":
  "Sí. Un préstamo basado en activos puede calificarte con tus saldos de inversión y de jubilación, y las RSU adquiridas pueden contar como ingreso. Muchos compradores combinan salario, RSU y activos para calificar para el préstamo que quieren.",
"Is there a city transfer tax in Menlo Park?": "¿Hay un impuesto municipal de transferencia en Menlo Park?",
"No. Menlo Park charges only San Mateo County's $1.10 per $1,000. Palo Alto adds a city tax of $3.30 per $1,000, which buyers and sellers often split.":
  "No. Menlo Park cobra solo los $1.10 por cada $1,000 del condado de San Mateo. Palo Alto agrega un impuesto municipal de $3.30 por cada $1,000, que compradores y vendedores a menudo dividen.",
"What is a supplemental property tax bill?": "¿Qué es una factura de impuesto predial suplementario?",
"When you buy a home in California, the county reassesses it at your purchase price. A few months after closing you'll get a supplemental bill for the difference between the old and new assessed value for the rest of the tax year. It usually isn't paid through your escrow account, so plan for it.":
  "Cuando compras una casa en California, el condado la vuelve a tasar a tu precio de compra. Unos meses después del cierre recibirás una factura suplementaria por la diferencia entre el valor tasado anterior y el nuevo durante el resto del año fiscal. Normalmente no se paga con tu cuenta de depósito en garantía (escrow), así que tenlo en cuenta.",
"How much do I need to put down in Mountain View or Sunnyvale?": "¿Cuánto necesito de pago inicial en Mountain View o Sunnyvale?",
"As little as 3% to 5% on a conventional loan within loan limits, but most homes here need a high-balance or jumbo loan. At Sunnyvale's median of about $1,788,000, a $1,283,100 high-balance loan needs about $505,000 down; a jumbo loan can need less, depending on the lender.":
  "Desde 3% a 5% con un préstamo convencional dentro de los límites, pero la mayoría de las casas aquí necesita un préstamo de alto saldo o jumbo. A la mediana de Sunnyvale de unos $1,788,000, un préstamo de alto saldo de $1,283,100 necesita unos $505,000 de pago inicial; un préstamo jumbo puede necesitar menos, según el prestamista.",
"Is there a city transfer tax in Sunnyvale?": "¿Hay un impuesto municipal de transferencia en Sunnyvale?",
"No. Sunnyvale charges only Santa Clara County's $1.10 per $1,000. Mountain View adds $3.30 per $1,000, and $15 per $1,000 on sales over $6 million.":
  "No. Sunnyvale cobra solo los $1.10 por cada $1,000 del condado de Santa Clara. Mountain View agrega $3.30 por cada $1,000, y $15 por cada $1,000 en ventas de más de $6 millones.",
"Can I buy a townhome or condo with a low down payment?": "¿Puedo comprar una casa adosada o un condominio con un pago inicial bajo?",
"Often, yes, if the HOA meets Fannie Mae or Freddie Mac rules. For condos that don't, we offer": "A menudo, sí, si la HOA cumple las reglas de Fannie Mae o Freddie Mac. Para los condominios que no las cumplen, ofrecemos",
", which usually need a larger down payment.": ", que normalmente requieren un pago inicial mayor.",
"How much do I need to put down in Cupertino?": "¿Cuánto necesito de pago inicial en Cupertino?",
"Many jumbo lenders start at 10% to 20% down. At Cupertino's median of about $3,175,000, 20% down is about $635,000. In Santa Clara, where the median is about $1,692,000, a high-balance loan of $1,283,100 needs about $409,000 down.":
  "Muchos prestamistas jumbo empiezan con un pago inicial de 10% a 20%. A la mediana de Cupertino de unos $3,175,000, un 20% de pago inicial son unos $635,000. En Santa Clara, donde la mediana es de unos $1,692,000, un préstamo de alto saldo de $1,283,100 necesita unos $409,000 de pago inicial.",
"Is there a city transfer tax in Cupertino or Santa Clara?": "¿Hay un impuesto municipal de transferencia en Cupertino o Santa Clara?",
"No. Both cities charge only Santa Clara County's $1.10 per $1,000, which the seller usually pays.":
  "No. Ambas ciudades cobran solo los $1.10 por cada $1,000 del condado de Santa Clara, que normalmente paga el vendedor.",
# ---- self-employed California
"Founder, consultant or 1099 contractor? Qualify in Silicon Valley and across California with bank statements, 1099s, a P&L or your assets instead of tax returns.":
  "¿Fundador, consultor o contratista 1099? Califica en Silicon Valley y en todo California con estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Can I get a jumbo-size loan without tax returns in California?": "¿Puedo obtener un préstamo de monto jumbo sin declaraciones de impuestos en California?",
"Often, yes. Many bank statement and asset-based programs lend well above the $1,283,100 high-balance limit that applies in Santa Clara and San Mateo counties. Larger loans usually need a bigger down payment and more reserves.":
  "A menudo, sí. Muchos programas con estados de cuenta bancarios y basados en activos prestan muy por encima del límite de alto saldo de $1,283,100 que aplica en los condados de Santa Clara y San Mateo. Los préstamos más grandes normalmente requieren un pago inicial mayor y más reservas.",
"I'm a founder paid mostly in equity. Can I qualify?": "Soy fundador y me pagan sobre todo con acciones. ¿Puedo calificar?",
"Possibly. If your company is private, its stock usually can't count as income. An asset-based loan can qualify you on your savings and investment accounts instead, and a bank statement loan can work if you take regular draws from your business.":
  "Posiblemente. Si tu empresa es privada, sus acciones normalmente no cuentan como ingreso. Un préstamo basado en activos puede calificarte con tus ahorros y cuentas de inversión, y un préstamo con estados de cuenta bancarios puede funcionar si retiras fondos con regularidad de tu negocio.",
# ---- tech page
"Home loans for tech employees": "Préstamos hipotecarios para empleados de tecnología",
"Home loans that count your": "Préstamos hipotecarios que cuentan tus",
"Your base salary is only part of your pay. We work with lenders that count vested RSUs, bonuses and stock, and we shop jumbo and non-QM lenders when a standard loan doesn't fit.":
  "Tu salario base es solo una parte de tu pago. Trabajamos con prestamistas que cuentan las RSU adquiridas, los bonos y las acciones, y comparamos prestamistas jumbo y no QM cuando un préstamo estándar no encaja.",
"RSUs and bonuses": "RSU y bonos", "H-1B buyers welcome": "Bienvenidos compradores con H-1B",
"RSU rules at a glance": "Reglas de RSU de un vistazo", "51 states and territories": "51 estados y territorios",
"Time-based RSU history": "Historial de RSU por tiempo", "Performance-based history": "Historial por desempeño", "Vesting left": "Adquisición restante",
"Can you use RSUs to qualify for a mortgage?": "¿Puedes usar RSU para calificar para una hipoteca?",
"Yes. Vested RSUs in a publicly traded company can count as income once you have about 12 months of history at your current employer and at least three more years of vesting. Moxie is a wholesale lender, so we compare how conventional, jumbo and non-QM lenders count your pay.":
  "Sí. Las RSU adquiridas de una empresa que cotiza en bolsa pueden contar como ingreso cuando tienes unos 12 meses de historial con tu empleador actual y al menos tres años más de adquisición. Moxie es un prestamista al por mayor, así que comparamos cómo cuentan tu pago los prestamistas convencionales, jumbo y no QM.",
"How lenders count tech pay": "Cómo cuentan los prestamistas el sueldo tecnológico",
"Each part of your compensation has its own rules. We'll look at all of it and build the strongest case for the loan you want.":
  "Cada parte de tu compensación tiene sus propias reglas. Revisamos todo y armamos el caso más sólido para el préstamo que quieres.",
"The math": "Los números", "How RSU income is calculated": "Cómo se calcula el ingreso por RSU",
"Requirement": "Requisito", "Time-based RSUs": "RSU por tiempo", "Performance-based RSUs": "RSU por desempeño",
"History at your current employer": "Historial con tu empleador actual", "24 months, or 12 with a strong file": "24 meses, o 12 con un expediente sólido",
"Vesting left on your schedule": "Adquisición restante en tu calendario", "At least 3 years": "Al menos 3 años",
"Company stock": "Acciones de la empresa", "Publicly traded": "Cotizan en bolsa",
"Price used": "Precio que se usa", "An average price, not today's": "Un precio promedio, no el de hoy",
"Example": "Ejemplo",
"Say 800 shares vested and were paid to you over the last 24 months, and the stock's average price is $150. That's":
  "Supón que se adquirieron y te entregaron 800 acciones en los últimos 24 meses, y que el precio promedio de la acción es $150. Eso es",
"over 24 months, or": "en 24 meses, o", "$5,000 a month": "$5,000 al mes",
"of qualifying income on top of your salary.": "de ingreso para calificar además de tu salario.",
"What doesn't count": "Lo que no cuenta", "Equity lenders won't count as income": "Acciones que los prestamistas no cuentan como\u00a0ingreso",
"Unvested shares": "Acciones no adquiridas", "RSUs that haven't vested yet, no matter how close the date.": "RSU que aún no se han adquirido, por cerca que esté la fecha.",
"Sign-on RSUs": "RSU de contratación", "Stock granted as a one-time signing bonus, even if it vests over time.": "Acciones otorgadas como bono único de contratación, aunque se adquieran con el tiempo.",
"Stock options": "Opciones sobre acciones", "Unexercised options, including ISOs and NSOs.": "Opciones no ejercidas, incluidas las ISO y NSO.",
"Private-company stock": "Acciones de empresas privadas", "Pre-IPO equity, since there's no public price to average.": "Acciones previas a la salida a bolsa, porque no hay un precio público que promediar.",
"Stock you can't count as income may still help. Once you sell it, the money can go toward your down payment and reserves, or qualify you through an":
  "Las acciones que no cuentan como ingreso aún pueden ayudar. Cuando las vendes, el dinero puede ir a tu pago inicial y reservas, o calificarte mediante un",
"asset-based loan": "préstamo basado en activos",
"From offer letter to keys": "De la carta de oferta a las llaves",
"Send your pay details": "Envía los detalles de tu pago",
"Pay stubs, W-2s, your vesting schedule and RSU statements. Call us at 480.660.2518 or apply online.":
  "Talones de pago, formularios W-2, tu calendario de adquisición y estados de RSU. Llámanos al 480.660.2518 o solicita en línea.",
"We count every dollar we can": "Contamos cada dólar que podemos",
"We calculate your salary, bonus and RSU income and show you which loan gives you the most buying power.":
  "Calculamos tu ingreso por salario, bono y RSU y te mostramos qué préstamo te da más poder de compra.",
"Tech pay mortgage questions": "Preguntas sobre hipotecas con sueldo tecnológico",
"Can I use RSUs to qualify for a mortgage?": "¿Puedo usar RSU para calificar para una hipoteca?",
"Yes, in many cases. Vested RSUs in a publicly traded company can count as income when you have about 12 months of history at your current employer (24 months for performance-based awards) and your vesting schedule shows they'll continue for at least three more years.":
  "Sí, en muchos casos. Las RSU adquiridas de una empresa que cotiza en bolsa pueden contar como ingreso cuando tienes unos 12 meses de historial con tu empleador actual (24 meses para las otorgadas por desempeño) y tu calendario de adquisición muestra que continuarán al menos tres años más.",
"How do lenders calculate RSU income?": "¿Cómo calculan los prestamistas el ingreso por RSU?",
"They add up the shares that vested and were paid to you over the past 12 or 24 months, multiply by an average stock price (Freddie Mac uses the 200-day average), and divide by the number of months. A stock that's falling can lower the amount they'll use.":
  "Suman las acciones que se adquirieron y te entregaron en los últimos 12 o 24 meses, las multiplican por un precio promedio de la acción (Freddie Mac usa el promedio de 200 días) y dividen entre el número de meses. Si la acción va a la baja, el monto que usan puede ser menor.",
"Do unvested RSUs or stock options count?": "¿Cuentan las RSU no adquiridas o las opciones sobre acciones?",
"No. Only shares that have vested and been paid to you count. Unvested RSUs, unexercised stock options and RSUs granted as a sign-on bonus aren't counted as income.":
  "No. Solo cuentan las acciones que se adquirieron y te entregaron. Las RSU no adquiridas, las opciones no ejercidas y las RSU otorgadas como bono de contratación no cuentan como ingreso.",
"Does stock in a private company count?": "¿Cuentan las acciones de una empresa privada?",
"Usually not as income, because there's no public price to average. Once shares are sold or the company goes public, the money can help with your down payment, reserves or an asset-based loan.":
  "Normalmente no como ingreso, porque no hay un precio público que promediar. Cuando vendes las acciones o la empresa sale a bolsa, el dinero puede ayudar con tu pago inicial, tus reservas o un préstamo basado en activos.",
"Can I get a mortgage on an H-1B visa?": "¿Puedo obtener una hipoteca con una visa H-1B?",
"Yes. Fannie Mae and Freddie Mac lend to non-permanent residents who are legally in the U.S. on the same terms as citizens. You'll need a Social Security number and proof of your current status, such as your visa or employment authorization. Jumbo and non-QM lenders set their own rules.":
  "Sí. Fannie Mae y Freddie Mac prestan a residentes no permanentes que están legalmente en EE. UU. en las mismas condiciones que a los ciudadanos. Necesitarás un número de Seguro Social y prueba de tu estatus actual, como tu visa o tu autorización de empleo. Los prestamistas jumbo y no QM fijan sus propias reglas.",
"Can I buy a home before I start a new tech job?": "¿Puedo comprar una casa antes de empezar un nuevo empleo en tecnología?",
"Often, yes. Many programs let you close on a signed offer letter if you start soon after closing, usually with some savings set aside. RSUs from the new job won't count until you have a history with them.":
  "A menudo, sí. Muchos programas te permiten cerrar con una carta de oferta firmada si empiezas poco después del cierre, normalmente con algunos ahorros reservados. Las RSU del nuevo empleo no contarán hasta que tengas historial con ellas.",
"Should I sell stock for my down payment?": "¿Debo vender acciones para mi pago inicial?",
"That's a tax and investment decision, so talk with your tax advisor. For the loan, sold shares just need a paper trail from your brokerage to your bank. Some buyers keep their stock and use it as reserves instead.":
  "Es una decisión fiscal y de inversión, así que consúltala con tu asesor de impuestos. Para el préstamo, las acciones vendidas solo necesitan un rastro documentado de tu casa de bolsa a tu banco. Algunos compradores conservan sus acciones y las usan como reservas.",
"Can a bonus count as income?": "¿Puede un bono contar como ingreso?",
"Usually, once you've received it for about two years. Lenders average it, and look at whether it's stable or growing. A shorter history can work with a strong file.":
  "Normalmente sí, cuando lo has recibido durante unos dos años. Los prestamistas lo promedian y revisan si es estable o va en aumento. Un historial más corto puede funcionar con un expediente sólido.",
"Buying in Silicon Valley?": "¿Vas a comprar en Silicon Valley?",
"See what your full pay can buy": "Mira lo que puede comprar tu pago\u00a0completo",
"Get pre-approved with your salary, bonus and RSUs counted.": "Obtén tu preaprobación con tu salario, bono y RSU incluidos.",
"RSU, bonus and visa rules summarized from the Fannie Mae Selling Guide and Freddie Mac Seller/Servicer Guide; jumbo and non-QM lenders set their own rules. Program availability, down payment, credit and reserve requirements vary by lender and can change. This is not tax advice or a commitment to lend; all loans are subject to credit approval.":
  "Reglas de RSU, bonos y visas resumidas de la Selling Guide de Fannie Mae y la Seller/Servicer Guide de Freddie Mac; los prestamistas jumbo y no QM fijan sus propias reglas. La disponibilidad de programas y los requisitos de pago inicial, crédito y reservas varían según el prestamista y pueden cambiar. Esto no es asesoría fiscal ni un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito.",
})
T.update(_t)
