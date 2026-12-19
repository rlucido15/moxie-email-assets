# Spanish for the self-employed state pages (se_state.py). Loaded after _local.py.
for _n, _es in [("Hawaii", "Hawái"), ("Maryland", "Maryland"), ("Arizona", "Arizona")]:
    T[f"Self-employed home loans · {_n}"] = f"Préstamos para independientes · {_es}"
    T[f"Can you get a mortgage in {_n} if you're self-employed?"] = f"¿Puedes obtener una hipoteca en {_es} si trabajas por tu cuenta?"
    T[f"Can I get a mortgage in {_n} if I'm self-employed?"] = f"¿Puedo obtener una hipoteca en {_es} si trabajo por mi cuenta?"
    T[f"Buying somewhere specific in {_n}?"] = f"¿Vas a comprar en una zona específica de {_es}?"
    T[f"Self-employed and ready to buy in {_n}?"] = f"¿Trabajas por tu cuenta y estás listo para comprar en {_es}?"
    T[f"Yes. In {_n}, self-employed borrowers can qualify for a mortgage without tax returns by using 12 or 24 months of bank statements, 1099 forms, a CPA-prepared profit and loss statement or their assets. Moxie is a wholesale lender, so we compare these programs across many lenders for you."] = \
      f"Sí. En {_es}, los prestatarios independientes pueden calificar para una hipoteca sin declaraciones de impuestos usando 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos. Moxie es un prestamista al por mayor, así que comparamos estos programas entre muchos prestamistas por ti."
    T[f"Yes. Self-employed buyers in {_n} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Traditional loans work too if your tax returns show enough income."] = \
      f"Sí. Los compradores independientes en {_es} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. Los préstamos tradicionales también funcionan si tus declaraciones muestran ingresos suficientes."
for _ph in ["480.660.2518", "808.818.5618"]:
    T[f"Share 12 or 24 months of bank statements, your 1099s or a P&L. Call us at {_ph} or apply online."] = f"Comparte 12 o 24 meses de estados de cuenta bancarios, tus formularios 1099 o un estado de pérdidas y ganancias. Llámanos al {_ph} o solicita en línea."
_FP = " This is not a commitment to lend; all loans are subject to credit approval."
_FP_ES = " Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito."
T.update({
"Self-employed mortgage loans in": "Préstamos hipotecarios para independientes en",
"No tax returns needed": "Sin declaraciones de impuestos", "1099 and P&L loans": "Préstamos con 1099 y pérdidas y ganancias",
"12 or 24 months": "12 o 24 meses", "Bank statements": "Estados de cuenta", "Tax returns": "Declaraciones de impuestos",
"Not required": "No se requieren", "Time in business": "Tiempo con el negocio", "Usually 2 years": "Normalmente 2 años",
"Ways to qualify without tax returns": "Formas de calificar sin declaraciones de\u00a0impuestos",
"Pick the one that shows your income best. We'll run more than one and compare them across lenders.": "Elige la que mejor muestre tus ingresos. Calcularemos más de una y las compararemos entre prestamistas.",
"Compare": "Compara", "Traditional loan vs. bank statement loan": "Préstamo tradicional vs. préstamo con estados de cuenta",
"Feature": "Característica", "Traditional loan": "Préstamo tradicional", "Bank statement loan": "Préstamo con estados de cuenta",
"Income proof": "Prueba de ingresos", "Two years of personal and business tax returns": "Dos años de declaraciones de impuestos personales y del negocio",
"12 or 24 months of bank statements, 1099s or a P&L": "12 o 24 meses de estados de cuenta, formularios 1099 o un estado de pérdidas y ganancias",
"Income used": "Ingresos que se usan", "What's left after write-offs": "Lo que queda después de las deducciones",
"Your deposits, minus a business expense factor": "Tus depósitos, menos un factor de gastos del negocio",
"Best for": "Ideal para", "Steady income that shows on your returns": "Ingresos estables que se reflejan en tus declaraciones",
"Strong cash flow and big write-offs": "Buen flujo de efectivo y muchas deducciones",
"Down payment": "Pago inicial", "As little as 3% to 5%": "Desde 3% a 5%", "Often around 10% or more, by program": "A menudo alrededor de 10% o más, según el programa",
"From bank statements to keys": "De los estados de cuenta a las llaves",
"Send your statements": "Envía tus estados de cuenta", "We calculate your income": "Calculamos tus ingresos",
"We figure your qualifying income each way and show you which program gives you the most buying power.": "Calculamos tus ingresos de cada forma y te mostramos qué programa te da más poder de compra.",
"Compare and close": "Compara y cierra",
"We price your loan across wholesale lenders, then keep you and your agent updated through closing.": "Cotizamos tu préstamo con prestamistas al por mayor y te mantenemos informado a ti y a tu agente hasta el cierre.",
"Self-employed mortgage questions": "Preguntas sobre hipotecas para independientes",
"Local guides": "Guías locales", "Local loan guide →": "Guía local de préstamos →", "All self-employed loans": "Todos los préstamos para independientes",
"Nationwide →": "En todo el país →", "See how much you qualify for without tax returns.": "Descubre cuánto puedes obtener sin declaraciones de impuestos.",
"How do lenders calculate income on a bank statement loan?": "¿Cómo calculan los prestamistas los ingresos en un préstamo con estados de cuenta?",
"They add up your deposits over 12 or 24 months, take out transfers and one-time deposits, and apply an expense factor for business accounts. The result is your monthly income. Try our": "Suman tus depósitos de 12 o 24 meses, restan las transferencias y los depósitos únicos, y aplican un factor de gastos a las cuentas del negocio. El resultado es tu ingreso mensual. Prueba nuestra",
"self-employed calculator": "calculadora para independientes", "for an estimate.": "para obtener un estimado.",
"Can I use personal or business bank statements?": "¿Puedo usar estados de cuenta personales o del negocio?",
"Either. Personal statements usually count all regular deposits, while business statements have an expense factor applied. We'll run both to see which gives you more qualifying income.": "Cualquiera de los dos. Los estados personales suelen contar todos los depósitos regulares, mientras que a los del negocio se les aplica un factor de gastos. Calcularemos ambos para ver cuál te da más ingresos para calificar.",
"How long do I need to be self-employed?": "¿Cuánto tiempo necesito trabajar por mi cuenta?",
"Most programs look for two years in business. Some accept one year if you worked in the same line of work before.": "La mayoría de los programas piden dos años con el negocio. Algunos aceptan un año si antes trabajaste en el mismo campo.",
"Are rates higher on self-employed loans?": "¿Las tasas son más altas en los préstamos para independientes?",
"Usually somewhat higher than a conventional loan, and down payments often start around 10%, depending on the program and your credit. Many borrowers refinance into a conventional loan later, once their tax returns show their income.": "Normalmente algo más altas que en un préstamo convencional, y el pago inicial suele empezar alrededor de 10%, según el programa y tu crédito. Muchos prestatarios refinancian a un préstamo convencional más adelante, cuando sus declaraciones de impuestos reflejan sus ingresos.",
"Do bank statement loans work for Hawaii condos and leasehold homes?": "¿Los préstamos con estados de cuenta sirven para condominios y propiedades en arrendamiento (leasehold) en Hawái?",
"Often, yes. Many self-employed programs finance condos, including some": "A menudo, sí. Muchos programas para independientes financian condominios, incluidos algunos",
"non-warrantable condos": "condominios no garantizables",
", and leasehold homes when the lease runs long enough past the loan's term. Send us the listing and we'll match it to a program.": ", y propiedades en arrendamiento cuando el contrato dura lo suficiente después del plazo del préstamo. Envíanos el anuncio y te diremos qué programa encaja.",
"Can I use my vacation rental income to qualify?": "¿Puedo usar los ingresos de mi alquiler vacacional para calificar?",
"If you're buying a rental, a": "Si vas a comprar una propiedad de alquiler, un",
"qualifies you on the property's rent instead of your income. Check the county's short-term rental rules first, since they vary by island.": "te permite calificar con la renta de la propiedad en lugar de tus ingresos. Revisa primero las reglas de alquiler a corto plazo del condado, ya que cambian según la isla.",
"Are no doc loans available in Maryland?": "¿Hay préstamos sin documentos en Maryland?",
"No. No doc programs aren't offered in Maryland, but bank statement, 1099, P&L, asset-based and DSCR loans are, and they don't need tax returns either.": "No. Los programas sin documentos no se ofrecen en Maryland, pero sí los préstamos con estados de cuenta, 1099, pérdidas y ganancias, basados en activos y DSCR, que tampoco requieren declaraciones de impuestos.",
"Do first-time buyer tax breaks apply if I'm self-employed?": "¿Aplican los beneficios fiscales para compradores primerizos si trabajo por mi cuenta?",
"Yes. How you earn your income doesn't change Maryland's first-time buyer transfer tax break: if you've never owned a home in Maryland, the state transfer tax drops to 0.25% and the seller pays it.": "Sí. La forma en que ganas tus ingresos no cambia el beneficio del impuesto de transferencia para compradores primerizos en Maryland: si nunca has tenido casa en Maryland, el impuesto estatal baja a 0.25% y lo paga el vendedor.",
"Can my spouse's W-2 income help me qualify?": "¿Pueden los ingresos W-2 de mi cónyuge ayudarme a calificar?",
"On many programs, yes. A co-borrower can qualify with pay stubs and W-2s while you qualify on bank statements. Arizona is a community property state, so your spouse may need to sign some documents even if they're not on the loan.": "En muchos programas, sí. Un coprestatario puede calificar con talones de pago y W-2 mientras tú calificas con estados de cuenta. Arizona es un estado de bienes gananciales, así que tu cónyuge podría tener que firmar algunos documentos aunque no esté en el préstamo.",
"Can I use a bank statement loan for a new build in Arizona?": "¿Puedo usar un préstamo con estados de cuenta para una casa nueva en Arizona?",
"Yes, for a home that's finished at closing, including new construction from a builder. Compare the builder's incentives with our quote before you commit to their lender.": "Sí, para una casa terminada al momento del cierre, incluida la construcción nueva de un constructor. Compara los incentivos del constructor con nuestra cotización antes de comprometerte con su prestamista.",
"Own a business, work 1099 or run a vacation rental? Qualify on Oahu, Maui, Kauai or the Big Island with bank statements, 1099s, a P&L or your assets instead of tax returns.": "¿Tienes un negocio, trabajas con 1099 o administras un alquiler vacacional? Califica en Oahu, Maui, Kauai o la Isla Grande con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Own a business, work 1099 or consult? Qualify in Baltimore, Howard County, Carroll County and across Maryland with bank statements, 1099s, a P&L or your assets instead of tax returns.": "¿Tienes un negocio, trabajas con 1099 o eres consultor? Califica en Baltimore, el condado de Howard, el condado de Carroll y en todo Maryland con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Own a business, work 1099 or build homes? Qualify in Phoenix, Mesa, Tucson and across Arizona with bank statements, 1099s, a P&L or your assets instead of tax returns.": "¿Tienes un negocio, trabajas con 1099 o construyes casas? Califica en Phoenix, Mesa, Tucson y en todo Arizona con estados de cuenta, formularios 1099, un estado de pérdidas y ganancias o tus activos en lugar de declaraciones de impuestos.",
"Program availability, down payment, credit and reserve requirements vary by lender and can change." + _FP: "La disponibilidad de programas y los requisitos de pago inicial, crédito y reservas varían según el prestamista y pueden cambiar." + _FP_ES,
"Program availability, down payment, credit and reserve requirements vary by lender and can change. No doc loans are not offered in Maryland." + _FP: "La disponibilidad de programas y los requisitos de pago inicial, crédito y reservas varían según el prestamista y pueden cambiar. Los préstamos sin documentos no se ofrecen en Maryland." + _FP_ES,
})
