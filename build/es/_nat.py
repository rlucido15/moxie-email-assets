# Spanish for the national expansion (Dec 21, 2026): local pages from nat_data.py and self-employed state pages from nat_se.py.
# exec'd after es/_local.py (+ es/_se.py, es/_ca.py or es/_mnoh.py when a page reuses their strings).
import json as _json
_A = _json.load(open('/home/claude/build/es/_nat_se_auto.json', encoding='utf-8'))
_B = _json.load(open('/home/claude/build/es/_nat_auto.json', encoding='utf-8'))
_t = dict(_A['t']); _t.update(_B['t'])
_meta = _B['meta']['pages'] or _A['meta']['pages']
_se_meta = _A['meta']['se']
_de = lambda s: s.replace(' de el ', ' del ')
_SEE_ALL = ("Sí. Los compradores independientes en {c} pueden calificar con 12 o 24 meses de estados de cuenta bancarios, formularios 1099, "
            "un estado de pérdidas y ganancias preparado por un contador o sus activos, en lugar de declaraciones de impuestos. La mayoría de los "
            "programas piden dos años con el negocio, y algunos aceptan uno. Consulta todas las")
_IN_EN = " Instead of tax returns, you can qualify on bank deposits, 1099s, a profit and loss statement or your assets."
_IN = " En lugar de declaraciones de impuestos, puedes calificar con depósitos bancarios, formularios 1099, un estado de pérdidas y ganancias o tus activos."
_EN_LIM, _LIM = " 2027 conforming loan limits from the FHFA.", " Límites de préstamo conforme de 2027 según la FHFA."
_EN_TAIL = " Programs, limits and requirements can change. This is not a commitment to lend; all loans are subject to credit approval."
_FP_TAIL = " Los programas, límites y requisitos pueden cambiar. Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito."
_DEF_NOTE = {'AZ': (" Arizona transfer tax: Arizona Constitution, Art. IX, Sec. 24.", " Impuesto de transferencia de Arizona: Constitución de Arizona, Art. IX, Sec. 24."),
             'MN': (" Minnesota deed and mortgage registry tax rates from the Minnesota Department of Revenue; down payment programs from Minnesota Housing.",
                    " Tasas del impuesto sobre escrituras y del impuesto de registro hipotecario de Minnesota según el Departamento de Ingresos de Minnesota; programas de pago inicial según Minnesota Housing.")}
for p in _meta:
    c, es = p['name'], p['es']
    _t.update({
     f"Home loans in {c}": f"Préstamos hipotecarios en {es}",
     f"Buying in {c}: what to know": f"Comprar en {es}: lo que debes saber",
     f"Ready to buy in {c}?": f"¿Listo para comprar en {es}?",
     f"{c} mortgage questions": f"Preguntas sobre hipotecas en {es}",
     f"{c} market highlights": _de(f"Datos clave del mercado de {es}"),
     f"Can I get a mortgage in {c} if I'm self-employed?": f"¿Puedo obtener una hipoteca en {es} si trabajo por mi cuenta?",
     f"What do self-employed buyers in {c} need to apply?": f"¿Qué necesitan los compradores independientes en {es} para solicitar?",
     f"Self-employed? Buy in {c} without tax returns": f"¿Trabajas por tu cuenta? Compra en {es} sin declaraciones de\u00a0impuestos",
     f"Yes. Self-employed buyers in {c} can qualify with 12 or 24 months of bank statements, 1099s, a CPA-prepared profit and loss statement or their assets, instead of tax returns. Most programs look for two years in business, and some accept one. See all": _SEE_ALL.format(c=es),
    })
    pl = p['places']
    _t["We help buyers in " + ', '.join(pl[:-1]) + ' and ' + pl[-1] + "."] = "Ayudamos a compradores en " + ', '.join(pl[:-1]) + ' y ' + pl[-1] + "."
    if p['note']:
        ne, ns = ' ' + p['note'].strip(), ' ' + _t[p['note'].strip()]
    else:
        ne, ns = _DEF_NOTE[p['st']]
    _t[p['src'] + _EN_LIM + ne + _EN_TAIL] = _t[p['src']] + _LIM + ns + _FP_TAIL
# self-employed ledes on local pages carry the standard closing sentence
for k in list(_t):
    if k.endswith(("really earn.", "earn more than their tax returns show.", "show less on their tax returns than they have.", "understate.", "understate their income.",
                   "more than one country.", "write off much of what they earn.", "owner-operators.", "work for themselves.", "hard to show on a tax return.",
                   "capture well.", "shrink their taxable income.", "than their tax returns show.", "than in the bank.")):
        _t[k + _IN_EN] = _t[k] + _IN
_STATES = {"Florida": "Florida", "Texas": "Texas", "Washington": "Washington", "Virginia": "Virginia", "North Carolina": "Carolina del Norte",
           "Colorado": "Colorado", "Tennessee": "Tennessee", "Utah": "Utah"}
for st, es in _STATES.items():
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
_FPX = ("Program availability, down payment, credit and reserve requirements vary by lender and can change.",
        "La disponibilidad de programas y los requisitos de pago inicial, crédito y reservas varían según el prestamista y pueden cambiar.")
_FPE = (" This is not a commitment to lend; all loans are subject to credit approval.", " Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito.")
_t[_FPX[0] + " No doc loans are not offered in Washington." + _FPE[0]] = _FPX[1] + " Los préstamos sin documentos no se ofrecen en Washington." + _FPE[1]
for st in ("Texas", "Colorado"):
    _t[_FPX[0] + f" No doc loans in {st} carry extra state-specific rules." + _FPE[0]] = _FPX[1] + f" Los préstamos sin documentos en {st} tienen reglas estatales adicionales." + _FPE[1]
    _t[f"No income documents. {st} adds some state-specific rules, which we'll walk you through."] = f"Sin documentos de ingresos. {st} agrega algunas reglas estatales, y te las explicamos."
_t.update({
 "Full guide: self-employed loans →": "Guía completa: préstamos para independientes\u00a0→",
 "Up to $35,000": "Hasta $35,000", "Up to $500,000": "Hasta $500,000",
 "$0.60 per $100": "$0.60 por cada $100", "$0.70 per $100": "$0.70 por cada $100", "$0.25 per $100": "$0.25 por cada $100", "$1.10 per $1,000": "$1.10 por cada $1,000",
 "Statewide": "Estatal", "median sale price": "precio mediano de venta",
 "Qualify with vested RSUs, bonuses and stock, the way tech compensation really works.": "Califica con RSU adquiridas, bonos y acciones, como realmente funciona la compensación tecnológica.", "By city": "Por zona", "Call 480.660.2518": "Llama al 480.660.2518",
})
T.update(_t)
