"""First/second lien section, shared by the state HELOC pages and the /heloc and /loc blocks. Source: Aven At-A-Glance v1.3, Lien Positions."""
LN_CSS = """
#lien-options .ln-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
#lien-options .ln-g.two{grid-template-columns:repeat(2,minmax(0,1fr))}
#lien-options .ln-c{border:1px solid #DCE6EB;border-radius:18px;background:#fff;padding:22px}
#lien-options .ln-v{display:flex;flex-direction:column;justify-content:flex-end;gap:6px;height:124px;margin-bottom:20px;padding:12px;border-radius:12px;background:#EAF6F8}
#lien-options .ln-b{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 14px;height:46px;border-radius:8px;background:#0E2A47;color:#fff;font-size:15px;font-weight:700;line-height:1.2}
#lien-options .ln-b.h{background:#127C8F}
#lien-options .ln-b.old{background:#fff;color:#4A5868;border:2px dashed #9DB2BF;text-decoration:line-through}
#lien-options .ln-b i{font-style:normal;font-size:13px;font-weight:800;opacity:.95;white-space:nowrap}
#lien-options .ln-k{display:block;margin:0 0 6px;font-size:14px;font-weight:700;color:#127C8F}
#lien-options h3{margin:0;font-size:21px;line-height:1.25;font-weight:800;color:#0E2A47;text-transform:none;letter-spacing:0;text-wrap:balance}
#lien-options .ln-c p{margin:8px 0 0;font-size:16px;line-height:1.5;color:#4A5868;text-wrap:pretty}
@media (max-width:860px){#lien-options .ln-g,#lien-options .ln-g.two{grid-template-columns:minmax(0,1fr)}#lien-options .ln-v{height:auto;justify-content:flex-start}}
"""
H = ("First lien or second lien: both work", "Primer o segundo gravamen: ambos funcionan")
SUB = ("Still paying a mortgage, or own your home outright? You can use your equity either way.", "¿Aún pagas una hipoteca o tu casa ya está pagada? Puedes usar su valor en ambos casos.")
K = ("Lien position", "Posición del gravamen")
M, N1, N2, HE, OLD = ("Your mortgage", "Tu hipoteca"), ("1st", "1.º"), ("2nd", "2.º"), ("Your HELOC", "Tu HELOC"), ("Old HELOC", "HELOC anterior")
CARDS3 = [([(HE, N2, 'h'), (M, N1, '')], ("Second lien", "Segundo gravamen"), ("Keep your current mortgage", "Conserva tu hipoteca actual"), ("The HELOC sits behind it, so your first mortgage and its rate stay as they are.", "El HELOC va detrás de ella, así que tu primera hipoteca y su tasa se quedan igual.")),
  ([(HE, N1, 'h')], ("First lien", "Primer gravamen"), ("Own your home outright?", "¿Tu casa ya está pagada?"), ("With no mortgage ahead of it, the HELOC becomes the only loan on your home.", "Sin una hipoteca por delante, el HELOC es el único préstamo sobre tu casa.")),
  ([(OLD, None, 'old'), (HE, None, 'h')], ("Replace a HELOC", "Reemplaza un HELOC"), ("Pay off the one you have", "Paga el que ya tienes"), ("Use the new line to pay off an existing HELOC and move that balance to a fixed rate.", "Usa la nueva línea para pagar un HELOC existente y pasar ese saldo a una tasa fija."))]
def cards(t, n=3):
    o = ''
    for bars, k, h, p in CARDS3[:n]:
        v = ''.join(f'<div class="ln-b {c}"><span>{t(*a)}</span>{f"<i>{t(*b)}</i>" if b else ""}</div>' for a, b, c in bars)
        o += f'<div class="ln-c"><div class="ln-v" aria-hidden="true">{v}</div><span class="ln-k">{t(*k)}</span><h3>{t(*h)}</h3><p>{t(*p)}</p></div>'
    return f'<div class="ln-g{" two" if n == 2 else ""}">{o}</div>'
Q1 = ("Can I get a HELOC if my home is paid off?", "¿Puedo obtener un HELOC si mi casa ya está pagada?",
  "Yes. With no mortgage on the home, your HELOC becomes the first lien, meaning the only loan secured by it. First-lien lines over $100,000 need title insurance, which our HELOC partner Aven pays for, and proof of homeowners insurance.",
  "Sí. Sin hipoteca sobre la casa, tu HELOC es el primer gravamen, es decir, el único préstamo garantizado por ella. Las líneas de primer gravamen de más de $100,000 requieren seguro de título, que paga nuestro socio de HELOC, Aven, y comprobante del seguro de la casa.")
Q2 = ("Can I replace a HELOC I already have?", "¿Puedo reemplazar un HELOC que ya tengo?",
  "Yes. The new line can pay off your existing HELOC and take its place, with a fixed rate on that balance. You'll confirm your current loans when you apply, so have a recent statement handy.",
  "Sí. La nueva línea puede pagar tu HELOC actual y tomar su lugar, con tasa fija sobre ese saldo. Confirmarás tus préstamos actuales al solicitar, así que ten a la mano un estado de cuenta reciente.")
