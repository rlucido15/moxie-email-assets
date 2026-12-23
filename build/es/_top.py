# Spanish for the top-states build (Dec 22, 2026): local, Hawaii, Florida and doctor pages from top_data.py and SE state pages from top_se.py.
# exec'd after es/_local.py and es/_nat.py (+ es/_se.py for SE pages).
import json as _json
_A = _json.load(open('/home/claude/build/es/_top_se_auto.json', encoding='utf-8'))
_B = _json.load(open('/home/claude/build/es/_top_auto.json', encoding='utf-8'))
_t = dict(_A['t']); _t.update(_B['t'])
_meta = _B['meta']['pages']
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
    ne, ns = ' ' + p['note'].strip(), ' ' + _t[p['note'].strip()]
    _t[p['src'] + _EN_LIM + ne + _EN_TAIL] = _t[p['src']] + _LIM + ns + _FP_TAIL
for k in list(_t):
    if k.endswith(("really earn.", "earn more than their tax returns show.", "understate their income.", "shrink their taxable income.", "capture well.",
                   "than in the bank.", "hard to show on a tax return.", "than their tax returns show.")):
        _t[k + _IN_EN] = _t[k] + _IN
_STATES2 = {"New Jersey": "Nueva Jersey", "Pennsylvania": "Pensilvania", "Georgia": "Georgia", "Connecticut": "Connecticut", "Montana": "Montana"}
for st, es in _STATES2.items():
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
_t[_FPX[0] + " No doc loans are not offered in Pennsylvania." + _FPE[0]] = _FPX[1] + " Los préstamos sin documentos no se ofrecen en Pensilvania." + _FPE[1]
_t[_FPX[0] + " No doc loans in Connecticut carry extra state-specific rules." + _FPE[0]] = _FPX[1] + " Los préstamos sin documentos en Connecticut tienen reglas estatales adicionales." + _FPE[1]
_t["No income documents. Connecticut adds some state-specific rules, which we'll walk you through."] = "Sin documentos de ingresos. Connecticut agrega algunas reglas estatales, y te las explicamos."
_t.update({"Hawaii loan team": "Equipo de préstamos de Hawái", "See if you qualify": "Mira si calificas", "Doctor loan guide": "Guía de préstamos para médicos",
           "None": "Ninguno", "Kaneohe Bay": "Kaneohe Bay"})
for p in _meta:
    if p['slug'].startswith('doctor-loans-'):
        _t["in " + p['name']] = "en " + p['es']
_t.update({"Main Line": "Main Line", "The Main Line market highlights": "Datos clave del mercado del Main Line", "The Main Line mortgage questions": "Preguntas sobre hipotecas en el Main Line",
           "Call 808.818.5618": "Llama al 808.818.5618", "Tampa Bay": "Bahía de Tampa"})
T.update(_t)
