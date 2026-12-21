exec(open('/home/claude/build/es/_local.py', encoding='utf-8').read())
T.update({
 "From Honolulu business owners to contractors, Realtors and 1099 workers in Kapolei and West Oahu, we finance self-employed buyers across the island.":
  "Desde dueños de negocios en Honolulu hasta contratistas, agentes inmobiliarios y trabajadores 1099 en Kapolei y el oeste de Oahu, financiamos a compradores independientes en toda la isla.",
 "Do you offer self-employed loans in Kapolei and West Oahu?": "¿Ofrecen préstamos para trabajadores independientes en Kapolei y el oeste de Oahu?",
 "Yes. We finance self-employed buyers in Kapolei, Ewa Beach, Makakilo and Waipahu with bank statement, 1099, P&L and asset-based loans instead of tax returns. See":
  "Sí. Financiamos a compradores independientes en Kapolei, Ewa Beach, Makakilo y Waipahu con préstamos basados en estados de cuenta bancarios, formularios 1099, estados de pérdidas y ganancias o activos, en lugar de declaraciones de impuestos. Consulta",
 "self-employed loans in Hawaii": "préstamos para trabajadores independientes en Hawái",
 ", or call our Hawaii loan team at 808.818.5618.": ", o llama a nuestro equipo de préstamos de Hawái al 808.818.5618.",
 "We help buyers in Oahu, Honolulu, Kailua, Kapolei, Makakilo, Kaneohe, Ewa Beach, Mililani, Pearl City, Aiea, Waipahu and Hawaii Kai.":
  "Ayudamos a compradores en Oahu, Honolulu, Kailua, Kapolei, Makakilo, Kaneohe, Ewa Beach, Mililani, Pearl City, Aiea, Waipahu y Hawaii Kai.",
})
_k='From Honolulu business owners to contractors, Realtors and 1099 workers in Kapolei and West Oahu, we finance self-employed buyers across the island.'
T[_k + _SE_TAIL] = T[_k] + _SE_TAIL_ES

import html as _h, re as _re
_raw = _h.unescape(open('/home/claude/build/out/moxie-local-oahu-mortgage-embed.html', encoding='utf-8').read()); _txt = _re.sub(r'\s+', ' ', _re.sub(r'<[^>]+>', ' ', _raw)) + ' ' + _re.sub(r'\s+', ' ', _raw)
T = {k: v for k, v in T.items() if k in _txt}
