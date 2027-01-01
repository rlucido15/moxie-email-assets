"""HELOC pages by state: /maryland-heloc, /florida-heloc, /ohio-heloc, /new-jersey-heloc, /pennsylvania-heloc (Aven link)
and /hawaii-heloc (Flex HELOC through the Hawaii loan team; the online HELOC isn't offered in Hawaii yet).

Program limits: Aven HELOC At-A-Glance, effective 08/04/2026 (ineligible: NY, NV, MA, HI, MO; no high-rise condos).
Hawaii: Flex HELOC facts from the lender's public product page only. No line limit, CLTV, score, fee or timing is stated there.
When the online HELOC opens in Hawaii, give HI the same treatment as the other states.
English and Spanish are written together with tr(). usage: python3 heloc_state.py
"""
import re, json
from common import *
from phys_shared import EXTRA_CSS
from ss_style import SS_CSS, SS_JS
from local import LOC_CSS, PIN, TIP_IC, plain, tie
from se_state import SE_CSS, PERSON
import natr, lien_block as LB
from natr import tr
natr.ES.clear()

AVEN = "https://flow.avenfoundry.com?i=62253538-27c4-4af9-952d-a10eb6a3fe34"
DATE = "2027-01-01"
L = lambda en, es: tr(en, es)
QA = lambda q, qs, a, as_: (tr(q, qs), tr(f"<p>{a}</p>", f"<p>{as_}</p>"))
CITY = lambda name, es, u: (tr(name, es), u)

CONDO_FL = QA("Can I get a HELOC on a Florida condo?", "¿Puedo obtener un HELOC sobre un condominio en Florida?",
  "Yes, for most low-rise condos and townhomes. High-rise condos aren't eligible for our online HELOC, so if you own in a tower, call us and we'll compare a <a href=\"/refinance\">cash-out refinance</a>.",
  "Sí, en la mayoría de los condominios de pocos pisos y casas adosadas. Los condominios en torres altas no son elegibles para nuestro HELOC en línea; si tienes uno, llámanos y comparamos un <a href=\"/refinance\">refinanciamiento con retiro de efectivo</a>.")
TWO_FAM = lambda n, nes, ex, exs: QA(f"Can I get a HELOC on a duplex or two-family home in {n}?", f"¿Puedo obtener un HELOC sobre un dúplex o casa de dos familias en {nes}?",
  f"Yes. Homes with two to four units qualify, {ex}. If you live in one of the units, it counts as your primary home.",
  f"Sí. Las casas de dos a cuatro unidades califican, {exs}. Si vives en una de las unidades, cuenta como tu residencia principal.")
SECOND = lambda place, places: QA(f"Can I use a HELOC on {place}?", f"¿Puedo usar un HELOC sobre {places}?",
  "Yes, if you've owned it for at least 12 months and your credit score is 680 or higher. Lines on second homes and rentals go up to $250,000 with a 720+ score.",
  "Sí, si la tienes desde hace al menos 12 meses y tu puntaje de crédito es de 680 o más. Las líneas para segundas casas y alquileres llegan hasta $250,000 con un puntaje de 720+.")

T_FLOOD = (tr("Have flood insurance ready", "Ten listo el seguro contra inundación"), tr("If your home is in a flood zone, you'll need proof of flood insurance before closing. Sending it early keeps things moving.", "Si tu casa está en una zona de inundación, necesitarás comprobar tu seguro contra inundación antes del cierre. Enviarlo pronto agiliza el proceso."))
T_90 = (tr("Just bought? Give it 90 days", "¿Compraste hace poco? Espera 90 días"), tr("Homes purchased within the last 90 days aren't eligible yet. After that, you can apply.", "Las casas compradas en los últimos 90 días aún no son elegibles. Después de eso, puedes solicitar."))
T_2 = (tr("You can pay off an old HELOC", "Puedes liquidar un HELOC anterior"), tr("Already have a second mortgage? You can replace an existing HELOC with a new fixed-rate line.", "¿Ya tienes una segunda hipoteca? Puedes reemplazar un HELOC existente con una nueva línea de tasa fija."))
T_BIG = (tr("Bigger lines need more paperwork", "Las líneas más grandes piden más documentos"), tr("Lines over $400,000 need a full appraisal, a 760+ score and two years of income documents.", "Las líneas de más de $400,000 requieren un avalúo completo, un puntaje de 760+ y dos años de documentos de ingresos."))

S = [
 dict(st="MD", slug="maryland-heloc", short="md", name="Maryland", es="Maryland", guide="/maryland-mortgage",
  title="Maryland HELOC: Fixed Rate, Funds in as Few as 3 Days | Moxie",
  desc="Fixed-rate HELOC for Maryland homeowners: $5K to $1M, no appraisal up to $400K, $0 at closing. Keep your first mortgage. Check your offer online.",
  lede=L("Keep your current mortgage and put your equity to work, from a Baltimore rowhome to a colonial in Howard County. Fixed rate, funds in as few as 3 days, and $0 out of pocket at closing.",
         "Conserva tu hipoteca actual y pon a trabajar el valor de tu casa, desde una casa adosada en Baltimore hasta una colonial en el condado de Howard. Tasa fija, fondos en tan solo 3 días y $0 de tu bolsillo al cierre."),
  tips=[(tr("Rowhomes and townhomes qualify", "Las casas adosadas califican"), tr("Single-family homes, rowhomes, townhomes, most condos and two- to four-unit homes are all eligible.", "Las casas unifamiliares, adosadas, la mayoría de los condominios y las casas de dos a cuatro unidades son elegibles.")), T_BIG, T_2, T_90],
  extra=[SECOND("a second home in Ocean City or Deep Creek", "una segunda casa en Ocean City o Deep Creek"),
         TWO_FAM("Baltimore", "Baltimore", "including converted rowhomes that are legally two to four units", "incluidas las casas adosadas convertidas que legalmente tienen de dos a cuatro unidades")],
  markets=[CITY("Baltimore", "Baltimore", "/baltimore-md-mortgage"), CITY("Ellicott City", "Ellicott City", "/ellicott-city-md-mortgage"), CITY("Eldersburg", "Eldersburg", "/eldersburg-md-mortgage"),
           CITY("Bethesda &amp; Chevy Chase", "Bethesda y Chevy Chase", "/bethesda-chevy-chase-md-mortgage"), CITY("Annapolis &amp; Severna Park", "Annapolis y Severna Park", "/annapolis-severna-park-md-mortgage")]),
 dict(st="FL", slug="florida-heloc", short="fl", name="Florida", es="Florida", guide="/florida-mortgage",
  title="Florida HELOC: Fixed Rate, Funds in as Few as 3 Days | Moxie",
  desc="Fixed-rate HELOC for Florida homeowners: $5K to $1M, no appraisal up to $400K, $0 at closing. Fund a roof, pool or payoff. Check your offer online.",
  lede=L("Fund a new roof, impact windows or a pool without giving up your current mortgage. Fixed rate, funds in as few as 3 days, and $0 out of pocket at closing, from Miami to Jacksonville.",
         "Paga un techo nuevo, ventanas de impacto o una piscina sin renunciar a tu hipoteca actual. Tasa fija, fondos en tan solo 3 días y $0 de tu bolsillo al cierre, desde Miami hasta Jacksonville."),
  tips=[T_FLOOD, (tr("Condo towers work differently", "Las torres de condominios son distintas"), tr("High-rise condos aren't eligible for our online HELOC. Low-rise condos and townhomes are.", "Los condominios en torres altas no son elegibles para nuestro HELOC en línea. Los de pocos pisos y las casas adosadas sí.")), T_BIG, T_90],
  extra=[CONDO_FL, SECOND("a Florida vacation home or rental", "una casa de vacaciones o alquiler en Florida")],
  markets=[CITY("Miami", "Miami", "/miami-mortgage"), CITY("Fort Lauderdale", "Fort Lauderdale", "/fort-lauderdale-mortgage"), CITY("Boca Raton &amp; Palm Beach", "Boca Raton y Palm Beach", "/boca-raton-palm-beach-mortgage"),
           CITY("Tampa &amp; St. Petersburg", "Tampa y St. Petersburg", "/tampa-st-petersburg-mortgage"), CITY("Orlando", "Orlando", "/orlando-mortgage"), CITY("Naples", "Naples", "/naples-mortgage"), CITY("Jacksonville", "Jacksonville", "/jacksonville-mortgage")]),
 dict(st="OH", slug="ohio-heloc", short="oh", name="Ohio", es="Ohio", guide="/ohio-mortgage",
  title="Ohio HELOC: Fixed Rate, Funds in as Few as 3 Days | Moxie",
  desc="Fixed-rate HELOC for Ohio homeowners: lines from $5K, no appraisal up to $400K, $0 at closing. Update your home or pay off debt. Check your offer online.",
  lede=L("Update an older home, finish the basement or pay off high-interest cards, all without touching your current mortgage. Lines start at $5,000, with a fixed rate and funds in as few as 3 days.",
         "Moderniza una casa antigua, termina el sótano o paga tarjetas con intereses altos, todo sin tocar tu hipoteca actual. Las líneas empiezan en $5,000, con tasa fija y fondos en tan solo 3 días."),
  tips=[(tr("Smaller projects count too", "Los proyectos pequeños también cuentan"), tr("Lines start at $5,000, so you can fund a furnace or a bathroom without borrowing more than you need.", "Las líneas empiezan en $5,000, así que puedes pagar una calefacción o un baño sin pedir más de lo que necesitas.")),
        (tr("Leave $30,000 in the home", "Deja $30,000 en la casa"), tr("You'll need at least $30,000 of equity left after the new line, which matters most on lower-priced homes.", "Debe quedarte al menos $30,000 de valor en la casa después de la nueva línea, algo importante en casas de menor precio.")), T_2, T_90],
  extra=[TWO_FAM("Ohio", "Ohio", "including the doubles common in Cleveland and Columbus", "incluidos los dúplex comunes en Cleveland y Columbus"),
         QA("Can I use an Ohio HELOC to pay off credit cards?", "¿Puedo usar un HELOC en Ohio para pagar tarjetas de crédito?",
            "Yes. Credit cards, personal loans, student loans and auto loans can be paid off with the line, and paying them off can help you qualify. Keep in mind that you're moving that debt onto your home.",
            "Sí. Puedes pagar tarjetas de crédito, préstamos personales, estudiantiles y de auto con la línea, y liquidarlos puede ayudarte a calificar. Ten en cuenta que esa deuda pasa a estar garantizada por tu casa.")],
  markets=[CITY("Youngstown", "Youngstown", "/youngstown-oh-mortgage")]),
 dict(st="NJ", slug="new-jersey-heloc", short="nj", name="New Jersey", es="Nueva Jersey", guide="/new-jersey-mortgage",
  title="New Jersey HELOC: Fixed Rate, Fast Funding | Moxie",
  desc="Fixed-rate HELOC for New Jersey homeowners: $5K to $1M, no appraisal up to $400K, $0 at closing, funds in as few as 3 days. Check your offer online.",
  lede=L("New Jersey homes hold a lot of equity. Tap it for an addition, a kitchen or tuition while your current mortgage stays put, with a fixed rate and funds in as few as 3 days.",
         "Las casas de Nueva Jersey acumulan mucho valor. Úsalo para una ampliación, una cocina o la universidad mientras tu hipoteca actual se queda igual, con tasa fija y fondos en tan solo 3 días."),
  tips=[T_BIG, T_FLOOD, (tr("Two-family homes qualify", "Las casas de dos familias califican"), tr("Two- to four-unit homes are eligible, whether you live in one unit or rent them all out.", "Las casas de dos a cuatro unidades son elegibles, ya sea que vivas en una o las alquiles todas.")), T_90],
  extra=[SECOND("a Jersey Shore house", "una casa en la costa de Jersey"),
         QA("Can I get a HELOC on a Hoboken or Jersey City condo?", "¿Puedo obtener un HELOC sobre un condominio en Hoboken o Jersey City?",
            "Yes for most low-rise and brownstone condos. High-rise condos and co-ops aren't eligible for our online HELOC, so call us and we'll look at other ways to use your equity.",
            "Sí, en la mayoría de los condominios de pocos pisos y en brownstones. Los condominios en torres altas y las cooperativas no son elegibles para nuestro HELOC en línea; llámanos y vemos otras formas de usar el valor de tu casa.")],
  markets=[CITY("Bergen County", "Condado de Bergen", "/bergen-county-nj-mortgage"), CITY("Hoboken &amp; Jersey City", "Hoboken y Jersey City", "/hoboken-jersey-city-nj-mortgage"), CITY("Princeton", "Princeton", "/princeton-nj-mortgage")]),
 dict(st="PA", slug="pennsylvania-heloc", short="pa", name="Pennsylvania", es="Pensilvania", guide="/pennsylvania-mortgage",
  title="Pennsylvania HELOC: Fixed Rate, Fast Funding | Moxie",
  desc="Fixed-rate HELOC for Pennsylvania homeowners: $5K to $1M, no appraisal up to $400K, $0 at closing, funds in as few as 3 days. Check your offer online.",
  lede=L("From a Philadelphia rowhome to a Main Line colonial or a Pittsburgh brick, turn your equity into cash and keep your current mortgage. Fixed rate, funds in as few as 3 days, and $0 out of pocket at closing.",
         "Desde una casa adosada en Filadelfia hasta una colonial en el Main Line o una casa de ladrillo en Pittsburgh, convierte el valor de tu casa en efectivo y conserva tu hipoteca actual. Tasa fija, fondos en tan solo 3 días y $0 de tu bolsillo al cierre."),
  tips=[(tr("Rowhomes and twins qualify", "Las casas adosadas y gemelas califican"), tr("Rowhomes, twins, single-family homes, most condos and two- to four-unit homes are eligible.", "Las casas adosadas, gemelas y unifamiliares, la mayoría de los condominios y las casas de dos a cuatro unidades son elegibles.")),
        (tr("Log and manufactured homes don't", "Las de troncos y prefabricadas no"), tr("Log, dome and manufactured homes aren't eligible for this line. Call us about other options.", "Las casas de troncos, domo y prefabricadas no son elegibles para esta línea. Llámanos para ver otras opciones.")), T_BIG, T_90],
  extra=[SECOND("a Poconos vacation home", "una casa de vacaciones en los Poconos"),
         TWO_FAM("Pennsylvania", "Pensilvania", "including Philadelphia duplexes and triplexes", "incluidos los dúplex y tríplex de Filadelfia")],
  markets=[CITY("Philadelphia", "Filadelfia", "/philadelphia-mortgage"), CITY("The Main Line", "El Main Line", "/main-line-pa-mortgage"), CITY("Pittsburgh", "Pittsburgh", "/pittsburgh-mortgage")]),
 dict(st="HI", slug="hawaii-heloc", short="hi", name="Hawaii", es="Hawái", guide="/hawaii-mortgage",
  title="Hawaii HELOC: Tap Your Equity on Any Island | Moxie",
  desc="Hawaii HELOC for primary homes, second homes and rentals. Keep your first mortgage and qualify with bank statements if you're self-employed. 808.818.5618.",
  lede=L("Many online HELOCs skip Hawaii. Ours doesn't. Keep your first mortgage and open a line of credit on your home, second home or rental, on Oahu, Maui, Kauai or the Big Island.",
         "Muchos HELOC en línea no llegan a Hawái. El nuestro sí. Conserva tu primera hipoteca y abre una línea de crédito sobre tu casa, segunda casa o alquiler, en Oahu, Maui, Kauai o la Isla Grande."),
  tips=[(tr("Self-employed? Use your deposits", "¿Trabajas por tu cuenta? Usa tus depósitos"), tr("Qualify with bank statements, a profit and loss statement or your assets if your tax returns don't tell the whole story.", "Califica con estados de cuenta, un estado de pérdidas y ganancias o tus activos si tus declaraciones no cuentan toda la historia.")),
        (tr("Rentals and second homes count", "Los alquileres y segundas casas cuentan"), tr("The line works for primary homes, second homes and investment properties.", "La línea funciona para residencias principales, segundas casas y propiedades de inversión.")),
        (tr("Tell us about leaseholds early", "¿Es leasehold? Avísanos desde el inicio"), tr("If your home or condo is leasehold, share the lease terms up front so we can check eligibility first.", "Si tu casa o condominio es leasehold, comparte los términos del arrendamiento desde el inicio para revisar primero la elegibilidad.")),
        (tr("Compare it with a refinance", "Compáralo con un refinanciamiento"), tr("If your current rate is high, one new loan may cost less than two. We'll price both ways.", "Si tu tasa actual es alta, un solo préstamo nuevo puede costar menos que dos. Cotizamos ambas opciones."))],
  extra=[], markets=[CITY("Oahu", "Oahu", "/oahu-mortgage"), CITY("Maui", "Maui", "/maui-mortgage"), CITY("Kauai", "Kauai", "/kauai-mortgage"), CITY("Big Island", "Isla Grande", "/big-island-mortgage")]),
]

exec(open('/home/claude/build/heloc_states_data.py', encoding='utf-8').read())
BY = {m['st']: m for m in S}
# Zillow Home Value Index, November 2026 (typical home value, rounded to the nearest $100). Refresh about twice a year.
ZHVI = dict(CA=755500, WA=573500, NJ=569000, DC=557900, UT=521800, CO=518700, NH=501300, RI=500700, OR=482700, ID=468600, MT=459400, CT=441100, MD=418000, AZ=410800, VA=407000,
  ME=401600, DE=400800, AK=390200, VT=386900, FL=372000, WY=363500, MN=341400, WI=330600, TN=327000, NC=326900, GA=323800, NM=312000, SD=311900, SC=300400, IL=293200, TX=291900,
  ND=284400, PA=282900, NE=273500, MI=258100, IN=253600, KS=243200, OH=242300, AL=236700, IA=231700, KY=226900, AR=220100, OK=218000, LA=210900, MS=192500, WV=175300)
TIERS = {760: [(1e6, .8), (4e5, .85), (1e5, .89)], 740: [(4e5, .85), (1e5, .89)], 700: [(3e5, .85), (1e5, .89)], 680: [(2e5, .8), (1e5, .85)], 620: [(15e4, .75)]}
def example(st, score):  # same rules as the estimator: typical home, half paid off
    v = round(ZHVI[st], -3); o = v / 2
    best = max(min(mx, 4e5 if st in CAP else 1e6, (min(c, .8) if st == 'TX' else c) * v - o) for mx, c in TIERS[score])
    return int(min(best, v - o - 3e4, .4 * v) // 1000 * 1000)
usd = lambda x: "${:,.0f}".format(x)

LIMITS = [("760+", "$1,000,000", "80%"), ("740–759", "$400,000", "85%"), ("700–739", "$300,000", "85%"), ("680–699", "$200,000", "80%"), ("620–679", "$150,000", "75%")]

def common_faq(m):
    n, e = m['name'], m['es']; cap, tx = m['st'] in CAP, m['st'] == 'TX'
    much = QA(f"How much can I borrow with a HELOC in {n}?", f"¿Cuánto puedo pedir con un HELOC en {e}?",
        "From $5,000 to $400,000 on a primary home, depending on your credit score, your home's value and what you owe. The full $400,000 takes a 740+ score.",
        "Desde $5,000 hasta $400,000 sobre tu residencia principal, según tu puntaje de crédito, el valor de tu casa y lo que debes. Para los $400,000 completos se necesita un puntaje de 740+.") if cap else None
    fee = QA("What fees will I pay in Texas?", "¿Qué cargos pagaré en Texas?",
        "There's a 2% origination fee instead of the draw fee used in other states. Later draws have no draw fee, and there's no prepayment penalty. Your offer shows every cost before you sign.",
        "Hay un cargo de originación del 2% en lugar del cargo por disposición de otros estados. Las disposiciones posteriores no tienen cargo y no hay penalidad por pago anticipado. Tu oferta muestra cada costo antes de firmar.") if tx else None
    card = (("If your line comes with a card, purchases made with it have a variable rate based on the WSJ Prime Rate.", "Si tu línea incluye una tarjeta, las compras que hagas con ella tienen una tasa variable basada en la tasa Prime del WSJ.") if tx else
            ("Purchases made with the HELOC card have a variable rate based on the WSJ Prime Rate.", "Las compras con la tarjeta del HELOC tienen una tasa variable basada en la tasa Prime del WSJ."))
    need = QA("What do I need to apply for a HELOC?", "¿Qué necesito para solicitar un HELOC?",
        "To see your offer: your name, date of birth, address, household income and Social Security number, or just its last 4 digits to start. To finish, you'll verify your ID and income. You apply on a secure page from Aven, our HELOC partner, with Moxie's Robert Lucido listed as your loan officer.",
        "Para ver tu oferta: tu nombre, fecha de nacimiento, dirección, ingresos del hogar y número de Seguro Social, o solo los últimos 4 dígitos para empezar. Para terminar, verificas tu identidad e ingresos. Solicitas en una página segura de Aven, nuestro socio de HELOC, con Robert Lucido de Moxie como tu oficial de préstamos.")
    out = [
     much or QA(f"How much can I borrow with a HELOC in {n}?", f"¿Cuánto puedo pedir con un HELOC en {e}?",
        "From $5,000 to $1,000,000 on a primary home, depending on your credit score, your home's value and what you owe. Lines over $400,000 need a 760+ score and a full appraisal.",
        "Desde $5,000 hasta $1,000,000 sobre tu residencia principal, según tu puntaje de crédito, el valor de tu casa y lo que debes. Las líneas de más de $400,000 requieren un puntaje de 760+ y un avalúo completo."),
     QA("Will checking my HELOC offer affect my credit?", "¿Revisar mi oferta de HELOC afectará mi crédito?",
        "No. Checking your offer doesn't affect your credit score. A hard credit pull happens only when you choose to finalize.",
        "No. Revisar tu oferta no afecta tu puntaje de crédito. La consulta dura solo se hace cuando decides finalizar."),
     need,
     fee or QA("What fees will I pay?", "¿Qué cargos pagaré?",
        "There's a one-time fee on your first draw, plus recording charges. Both are added to your balance, so you pay $0 out of pocket at closing. Later draws have no draw fee, and there's no prepayment penalty.",
        "Hay un cargo único en tu primera disposición, más los cargos de registro. Ambos se agregan a tu saldo, así que pagas $0 de tu bolsillo al cierre. Las disposiciones posteriores no tienen cargo y no hay penalidad por pago anticipado."),
     QA("Is the rate fixed?", "¿La tasa es fija?",
        "Yes, except on card purchases. Your first draw, later cash draws and balance transfers each get a fixed rate, set when you take them, and you can keep drawing for 5 years as you pay the line down. " + card[0],
        "Sí, excepto en las compras con tarjeta. Tu primera disposición, las disposiciones de efectivo posteriores y las transferencias de saldo tienen tasa fija, que se define cuando las tomas, y puedes seguir disponiendo durante 5 años a medida que pagas la línea. " + card[1]),
     QA("What loan terms can I choose?", "¿Qué plazos puedo elegir?",
        "You can choose 10, 15, 20 or 30 years. The 30-year term is available on lines over $25,000. A longer term lowers the monthly payment but usually costs more interest overall.",
        "Puedes elegir 10, 15, 20 o 30 años. El plazo de 30 años está disponible en líneas de más de $25,000. Un plazo más largo baja el pago mensual, pero normalmente cuesta más intereses en total."),
     QA(*LB.Q1),
     *([] if tx else [QA(*LB.Q2)]),
     QA("Can I get a HELOC if an LLC owns my property?", "¿Puedo obtener un HELOC si mi propiedad está a nombre de una LLC?",
        "Yes, through a different HELOC. The online line on this page is for homes titled to you or your revocable family trust. We have other options for investment properties and LLC owners, and availability varies by state. Call us and we'll match you with one.",
        "Sí, con otro tipo de HELOC. La línea en línea de esta página es para casas a tu nombre o al de tu fideicomiso familiar revocable. Tenemos otras opciones para propiedades de inversión y dueños de LLC, y la disponibilidad varía según el estado. Llámanos y te ayudamos a encontrar una."),
     QA("Is a HELOC better than a cash-out refinance?", "¿Es mejor un HELOC que un refinanciamiento con retiro de efectivo?",
        "Often, if your current mortgage rate is lower than today's, because a HELOC leaves that loan alone. If your rate is higher, a <a href=\"/refinance\">cash-out refinance</a> may cost less overall. We'll compare both.",
        "A menudo sí, si la tasa de tu hipoteca actual es más baja que las de hoy, porque un HELOC no toca ese préstamo. Si tu tasa es más alta, un <a href=\"/refinance\">refinanciamiento con retiro de efectivo</a> puede costar menos en total. Comparamos ambos.")]
    return out

HI_FAQ = [
 QA("Can you get a HELOC in Hawaii?", "¿Se puede obtener un HELOC en Hawái?",
    "Yes. Several national online HELOC lenders don't lend in Hawaii, but Moxie offers a home equity line on Oahu, Maui, Kauai and the Big Island. It can sit behind your current mortgage, so you keep that loan and its rate.",
    "Sí. Varios prestamistas nacionales de HELOC en línea no prestan en Hawái, pero Moxie ofrece una línea sobre el valor de la vivienda en Oahu, Maui, Kauai y la Isla Grande. Puede ir detrás de tu hipoteca actual, así que conservas ese préstamo y su tasa."),
 QA("How does the Hawaii HELOC work?", "¿Cómo funciona el HELOC de Hawái?",
    "You choose a 20- or 30-year term. The first 5 years are the draw period, when payments are interest-only and you can draw more, sent straight to your bank account. After that, you pay principal and interest. There's no prepayment penalty.",
    "Eliges un plazo de 20 o 30 años. Los primeros 5 años son el periodo de disposición, cuando pagas solo intereses y puedes disponer de más, enviado directo a tu cuenta bancaria. Después pagas capital e intereses. No hay penalidad por pago anticipado."),
 QA("Can I qualify if I'm self-employed in Hawaii?", "¿Puedo calificar si trabajo por mi cuenta en Hawái?",
    "Yes. You can qualify with bank statements, a profit and loss statement or your assets, or with full income documents if those work better. See our <a href=\"/self-employed-loans-hawaii\">Hawaii self-employed guide</a>.",
    "Sí. Puedes calificar con estados de cuenta, un estado de pérdidas y ganancias o tus activos, o con documentos completos de ingresos si te conviene más. Consulta nuestra <a href=\"/self-employed-loans-hawaii\">guía para independientes en Hawái</a>."),
 QA("Can I get a HELOC on a Hawaii rental or second home?", "¿Puedo obtener un HELOC sobre un alquiler o segunda casa en Hawái?",
    "Yes. The line is available for primary homes, second homes and investment properties. Limits differ for each, so tell us how you use the home.",
    "Sí. La línea está disponible para residencias principales, segundas casas y propiedades de inversión. Los límites son distintos en cada caso, así que cuéntanos cómo usas la casa."),
 QA("How much can I borrow against my Hawaii home?", "¿Cuánto puedo pedir sobre mi casa en Hawái?",
    "It depends on your home's value, what you owe, your credit and how you document income. Call our Hawaii loan team at 808.818.5618 with rough numbers and we'll give you a range.",
    "Depende del valor de tu casa, lo que debes, tu crédito y cómo documentas tus ingresos. Llama a nuestro equipo de Hawái al 808.818.5618 con números aproximados y te damos un rango."),
 QA("Is a HELOC better than a cash-out refinance in Hawaii?", "¿Es mejor un HELOC que un refinanciamiento con retiro de efectivo en Hawái?",
    "Often, if your current mortgage rate is lower than today's, because a HELOC leaves that loan alone. If your rate is higher, a <a href=\"/refinance\">cash-out refinance</a> may cost less overall. We'll compare both.",
    "A menudo sí, si la tasa de tu hipoteca actual es más baja que las de hoy, porque un HELOC no toca ese préstamo. Si tu tasa es más alta, un <a href=\"/refinance\">refinanciamiento con retiro de efectivo</a> puede costar menos en total. Comparamos ambos."),
]

USES = [(tr("Home projects", "Proyectos en casa"), tr("Kitchens, roofs, additions and repairs.", "Cocinas, techos, ampliaciones y reparaciones.")),
        (tr("Pay off debt", "Pagar deudas"), tr("Replace high-interest cards and loans with one payment.", "Reemplaza tarjetas y préstamos con intereses altos por un solo pago.")),
        (tr("Big expenses", "Gastos grandes"), tr("Tuition, a major purchase or a cash cushion.", "Estudios, una compra importante o un colchón de efectivo."))]

HS_CSS = """
.mxp .hs-lead{font-size:19px;line-height:1.55;max-width:860px;color:#344455;margin-top:14px !important}
.mxp .hs-foot{font-size:14px;color:#5B7085;margin-top:14px !important}
.mxp .hs-box{margin-top:24px;border:0 !important;background:none !important;box-shadow:none !important}
.mxp .hs-box table{margin-top:0 !important}
.mxp .hs-lim td{font-weight:700;font-variant-numeric:tabular-nums}
.mxp .hs-out-none{font-size:17px !important;line-height:1.5}
"""

CALC_JS = """
(function () {
  var c = root.querySelector('#hs-calc'), $ = function (s) { return c.querySelector(s); }, used = false;
  var CAPL = 'CAPV' === 'y' ? 4e5 : 1e6, OWN = { 760: [[1e6, .8], [4e5, .85], [1e5, .89]], 740: [[4e5, .85], [1e5, .89]], 720: [[3e5, .85], [1e5, .89]], 700: [[3e5, .85], [1e5, .89]], 680: [[2e5, .8], [1e5, .85]], 620: [[15e4, .75]] };
  var RENT = { 760: [[25e4, .75]], 740: [[25e4, .75]], 720: [[25e4, .75]], 700: [[1e5, .7]], 680: [[1e5, .7]] };
  var num = function (el) { return parseInt(el.value.replace(/\\D/g, '') || '0', 10); }, fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
  function run() {
    var v = num($('#hs-v')), o = num($('#hs-o')), ow = $('[data-own="1"]'), own = !ow || ow.getAttribute('aria-pressed') === 'true', t = (own ? OWN : RENT)[$('#hs-s').value] || [], best = 0;
    t.forEach(function (r) { best = Math.max(best, Math.min(r[0], CAPL, (ST === 'TX' ? Math.min(r[1], .8) : r[1]) * v - o)); });
    best = Math.min(best, v - o - 3e4); if (o > 0) best = Math.min(best, .4 * v);
    best = Math.floor(best / 1000) * 1000; var ok = best >= 5000;
    $('.ss-q').textContent = ok ? fmt(best) : '$0'; $('#hs-ok').hidden = !ok; $('#hs-no').hidden = ok;
    $('#hs-eq').textContent = fmt(Math.max(0, v - o)); $('#hs-left').textContent = fmt(Math.max(0, v - o - (ok ? best : 0)));
  }
  function ping() { if (!used) { used = true; MX.track('heloc_estimate', { page: PAGE, state: ST }); } }
  ['#hs-v', '#hs-o'].forEach(function (s) { $(s).addEventListener('input', function () { this.value = num(this) ? fmt(num(this)) : ''; run(); ping(); }); });
  $('#hs-s').addEventListener('change', function () { run(); ping(); });
  c.querySelectorAll('.ss-tog button').forEach(function (b) { b.addEventListener('click', function () {
    c.querySelectorAll('.ss-tog button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); run(); ping(); }); });
  run();
})();
"""

# the header button and the phone sticky bar normally open the mortgage application; on these pages they open the HELOC offer
SITE_CTA = """
function heads() { document.querySelectorAll('a[href*="apply.moxiemortgage.com"]').forEach(function (a) { if (root.contains(a)) return; a.setAttribute('href', 'AVEN_URL');
  if (!a.hs) { a.hs = 1; a.addEventListener('click', function () { MX.track('heloc_apply_click', { page: PAGE, state: ST, position: 'site_header', destination: 'aven' }); }); } }); }
heads(); window.addEventListener('load', heads); document.addEventListener('mx:lang', heads); window.addEventListener('mx:lang', heads); setTimeout(heads, 1500);
""".replace('AVEN_URL', AVEN)

def build(m):
    cap, tx = m['st'] in CAP, m['st'] == 'TX'; MAXL = '$400,000' if cap else '$1,000,000'; hi = m['st'] == 'HI'; page, root, path, n, es = m['slug'], 'mx-heloc-' + m['short'], '/' + m['slug'], m['name'], m['es']
    tel, ph = (HI_TEL, HI_PHONE) if hi else (PHONE_TEL, PHONE)
    href = lambda pos: f'{APPLY}?src={page}_{pos}' if hi else AVEN
    cta = lambda pos, text, cls='mx-btn mx-btn-p': f'<a class="{cls}" data-cta="{pos}" href="{href(pos)}">{text}</a>'
    call = lambda pos, cls='mx-btn mx-btn-w', pre=True: f'<a class="{cls}" data-call="{pos}" href="tel:{tel}">{tr("Call " + ph, "Llama al " + ph) if pre else ph}</a>'
    go = tr("Start my application", "Empezar mi solicitud") if hi else tr("Check my offer", "Ver mi oferta")
    if hi:
        glance = [(tr("Islands", "Islas"), tr("Every island", "Todas las islas")), (tr("Term", "Plazo"), tr("20 or 30 years", "20 o 30 años")),
                  (tr("Draw period", "Periodo de disposición"), tr("5 years", "5 años")), (tr("Call us", "Llámanos"), f'<a data-call="card" href="tel:{tel}">{ph}</a>')]
        trust = [tr("Keep your first mortgage", "Conserva tu primera hipoteca"), tr("Bank statements OK", "Con estados de cuenta"), tr("Homes and rentals", "Casas y alquileres")]
        qh = tr("Can you get a HELOC in Hawaii?", "¿Se puede obtener un HELOC en Hawái?"); quick = HI_FAQ[0][1][3:-4]; faqs = HI_FAQ[1:]
    else:
        glance = [(tr("Line size", "Monto de la línea"), "$5K – $400K" if cap else "$5K – $1M"), (tr("Appraisal", "Avalúo"), tr("Not required", "No se requiere") if cap else tr("None to $400K", "No hasta $400K")),
                  (tr("Cash at closing", "Efectivo al cierre"), "$0"), (tr("Funds in as few as", "Fondos en tan solo"), tr("3 days", "3 días"))]
        if tx: glance[2:] = [(tr("Total borrowed", "Deuda total"), tr("Up to 80%", "Hasta 80%")), (tr("Home type", "Tipo de casa"), tr("Primary only", "Solo principal"))]
        glance.insert(1, (tr(*LB.K), tr("1st or 2nd", "1.º o 2.º")))
        trust = [tr("Fixed rate", "Tasa fija"), tr("No credit impact to check", "Revisar no afecta tu crédito"), tr("Apply online", "Solicita en línea") if tx else tr("Apply and sign online", "Solicita y firma en línea")]
        qh = tr(f"How does a HELOC work in {n}?", f"¿Cómo funciona un HELOC en {es}?")
        quick = tr(f"A HELOC lets {n} homeowners borrow against their equity without replacing their first mortgage. With Moxie, lines run from $5,000 to {MAXL} at a fixed rate, with no appraisal {'required' if cap else 'up to $400,000'} and funds in as few as 3 days after signing, once the 3-day rescission period ends.",
                   f"Un HELOC permite a los propietarios en {es} pedir prestado sobre el valor de su casa sin reemplazar su primera hipoteca. Con Moxie, las líneas van de $5,000 a {MAXL} con tasa fija, sin {'necesidad de avalúo' if cap else 'avalúo hasta $400,000'} y con fondos en tan solo 3 días después de firmar, una vez que termina el periodo de rescisión de 3 días.")
        if tx: quick = tr("A HELOC lets Texas homeowners borrow against their primary home without replacing their first mortgage. Total borrowing is capped at 80% of the home's value. Texas also requires a 12-day cooling-off period, and you close in person at a title company or attorney's office. With Moxie, lines run from $5,000 to $1,000,000 at a fixed rate.",
                   "Un HELOC permite a los propietarios en Texas pedir prestado sobre su residencia principal sin reemplazar su primera hipoteca. La deuda total tiene un tope del 80% del valor de la casa. Texas también exige un periodo de espera de 12 días, y cierras en persona en una compañía de títulos u oficina de abogado. Con Moxie, las líneas van de $5,000 a $1,000,000 con tasa fija.")
        faqs = common_faq(m)[:1] + m['extra'] + common_faq(m)[1:]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in glance)
    tips = ''.join(f'<li><span class="ss-tip-ic">{TIP_IC[i % 4]}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, (h, p) in enumerate(m['tips']))
    uses = ''.join(f'<article class="mx-card"><span class="ss-num">0{i+1}</span><h3>{h}</h3><p>{p}</p></article>' for i, (h, p) in enumerate(USES))
    guide = tr("Local loan guide →", "Guía local de préstamos →")
    mk = ''.join(f'<a href="{u}">{x}<span>{guide}</span></a>' for x, u in m['markets'])
    nbs = ''.join(f'<a href="/{BY[x]["slug"]}">{tr(BY[x]["name"] + " HELOC", "HELOC en " + BY[x]["es"])}<span>{tr("HELOC guide →", "Guía del HELOC →")}</span></a>' for x in m.get('nb', []))
    lims = ([("740+", "$400,000", "85%")] + LIMITS[2:]) if cap else [(a, b, '75%' if c == '75%' else '80%') for a, b, c in LIMITS] if tx else LIMITS
    occ = '' if tx else f'''<div class="ss-f"><span class="ss-lab">{tr("How do you use the home?", "¿Cómo usas la casa?")}</span><div class="ss-tog"><button type="button" data-own="1" aria-pressed="true">{tr("I live there", "Vivo ahí")}</button><button type="button" data-own="0" aria-pressed="false">{tr("Rental or 2nd home", "Alquiler o 2.ª casa")}</button></div></div>'''
    foot = (tr("For primary homes in Texas. Total borrowed means your current mortgage plus the new line. A new line behind your first mortgage can't exceed 40% of the home's value.", "Para residencias principales en Texas. La deuda total es tu hipoteca actual más la nueva línea. Una línea detrás de tu primera hipoteca no puede superar el 40% del valor de la casa.") if tx else
      tr("For primary homes in " + n.rstrip(".") + ". Total borrowed means your current mortgage plus the new line. Lines up to $100,000 can go higher with a 680+ score. A new line behind your first mortgage can't exceed 40% of the home's value.", "Para residencias principales en " + es.rstrip(".") + ". La deuda total es tu hipoteca actual más la nueva línea. Las líneas de hasta $100,000 pueden llegar a más con un puntaje de 680+. Una línea detrás de tu primera hipoteca no puede superar el 40% del valor de la casa."))
    if not hi:
        v = round(ZHVI[m['st']], -3); e7, e6 = example(m['st'], 740), example(m['st'], 620)
        ex_q = (f"How much HELOC could you get on a typical {n} home?", f"¿Cuánto HELOC podrías obtener sobre una casa típica en {es}?")
        ex_a = (f"The typical {n} home is worth about {usd(v)}. If you owe half of that, you could qualify for a line of up to about {usd(e7)} with a 740 credit score, or about {usd(e6)} with a 620 score, subject to income and approval.",
                f"La casa típica en {es} vale unos {usd(v)}. Si debes la mitad, podrías calificar para una línea de hasta unos {usd(e7)} con un puntaje de crédito de 740, o de unos {usd(e6)} con uno de 620, sujeto a ingresos y aprobación.")
        src = tr("Typical value: Zillow Home Value Index, November 2026.", "Valor típico: Zillow Home Value Index, noviembre de 2026.")
    calc = '' if hi else f"""
<section class="mx-sec mx-soft" aria-labelledby="hs-est">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">{tr("Equity estimator", "Calculadora de valor líquido")}</p>
    <h2 id="hs-est" class="mx-h2">{tr("How much could you borrow?", "¿Cuánto podrías pedir?")}</h2>
    <div class="ss-calc" id="hs-calc">
      <div>
        <div class="ss-f"><label for="hs-v">{tr("What's your home worth?", "¿Cuánto vale tu casa?")}</label><input id="hs-v" type="text" inputmode="numeric" value="{usd(v)}"></div>
        <div class="ss-f"><label for="hs-o">{tr("What do you owe on it?", "¿Cuánto debes de ella?")}</label><input id="hs-o" type="text" inputmode="numeric" value="{usd(v / 2)}"></div>
        {occ}
        <div class="ss-f"><label for="hs-s">{tr("Your credit score", "Tu puntaje de crédito")}</label><select id="hs-s"><option value="760">760+</option><option value="740" selected>740–759</option><option value="720">720–739</option><option value="700">700–719</option><option value="680">680–699</option><option value="620">620–679</option><option value="0">{tr("Below 620", "Menos de 620")}</option></select></div>
      </div>
      <div class="ss-out" aria-live="polite">
        <div><small>{tr("Estimated line, up to", "Línea estimada, hasta")}</small><div class="ss-q">$0</div></div>
        <div class="ss-row"><span>{tr("Your equity today", "Tu valor líquido hoy")}</span><b id="hs-eq">$0</b></div>
        <div class="ss-row"><span>{tr("Equity left after the line", "Valor restante después de la línea")}</span><b id="hs-left">$0</b></div>
        <p id="hs-ok">{tr("Estimate only, not an offer. Your line depends on credit approval, income, property value and eligibility.", "Solo es un estimado, no una oferta. Tu línea depende de la aprobación de crédito, tus ingresos, el valor y la elegibilidad de la propiedad.")}</p>
        <p id="hs-no" class="hs-out-none" hidden>{tr("These numbers may not fit this line, but there may be another way.", "Estos números quizá no encajen con esta línea, pero puede haber otra opción.")} {call('calc', 'mx-nowrap')}</p>
        {cta('calc', go)}
      </div>
    </div>
  </div>
</section>
<section class="mx-sec" aria-labelledby="hs-lim">
  <div class="mx-wrap" style="display:block">
    <p class="mx-eyebrow">{tr("Limits", "Límites")}</p>
    <h2 id="hs-lim" class="mx-h2">{tr(*ex_q)}</h2>
    <p class="se-speak hs-lead">{tr(*ex_a)}</p>
    <div class="mx-tbl-box hs-box" style="overflow-x: auto"><table class="se-cmp hs-lim"><thead><tr><th scope="col">{tr("Credit score", "Puntaje de crédito")}</th><th scope="col">{tr("Largest line", "Línea máxima")}</th><th scope="col">{tr("Total borrowed vs. value", "Deuda total vs. valor")}</th><th scope="col">{tr("Typical home, half paid off", "Casa típica, mitad pagada")}</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{tr("Up to " + c, "Hasta " + c)}</td><td class="se-us">{tr("Up to " + usd(example(m["st"], int(a[:3]))), "Hasta " + usd(example(m["st"], int(a[:3]))))}</td></tr>' for a, b, c in lims)}</tbody></table></div>
    <p class="hs-foot"><span>{foot}</span> <span>{src}</span></p>
  </div>
</section>"""
    liens = '' if hi else f"""
<section class="mx-sec" id="lien-options" aria-labelledby="hs-ln" style="padding-top:8px"><style>{LB.LN_CSS.strip()}</style>
  <div class="mx-wrap" style="display:block"><p class="mx-eyebrow">{tr(*LB.K)}</p><h2 id="hs-ln" class="mx-h2">{tr(*LB.H)}</h2><p class="hs-lead">{tr(*LB.SUB)}</p>{LB.cards(tr, 2 if tx else 3)}</div>
</section>"""
    steps = ([(tr("Tell us your goal", "Cuéntanos tu meta"), tr("Share your home's rough value, what you owe and how much you need.", "Comparte el valor aproximado de tu casa, lo que debes y cuánto necesitas.")),
              (tr("We match your income", "Evaluamos tus ingresos"), tr("Use pay stubs, bank statements, a P&amp;L or your assets, whichever fits you best.", "Usa recibos de pago, estados de cuenta, un estado de pérdidas y ganancias o tus activos, lo que mejor te funcione.")),
              (tr("Close and draw", "Cierra y dispón"), tr("An underwriter reviews your file, then you close and your funds are wired to you.", "Un evaluador revisa tu expediente, luego cierras y te transferimos los fondos."))] if hi else
             [(tr("Check your offer", "Revisa tu oferta"), tr("Enter your name, address, income and the last 4 of your Social Security number. It's a soft check, so your score isn't affected.", "Ingresa tu nombre, dirección, ingresos y los últimos 4 dígitos de tu Seguro Social. Es una consulta suave, así que tu puntaje no se afecta.")),
              (tr("Close near you", "Cierra cerca de ti"), tr("Verify your income and home online, wait out the 12-day period, then sign at a Texas title or attorney's office.", "Verifica tus ingresos y tu casa en línea, espera los 12 días y firma en una compañía de títulos u oficina de abogado en Texas.")) if tx else (tr("Sign from home", "Firma desde casa"), tr("Verify your income and home online, then sign with an online notary.", "Verifica tus ingresos y tu casa en línea, y firma con un notario en línea.")),
              (tr("Get your funds", "Recibe tus fondos"), tr("Funds are released once the 3-day rescission period ends.", "Los fondos se liberan una vez que termina el periodo de rescisión de 3 días.")) if tx else (tr("Get your funds", "Recibe tus fondos"), tr("Funds can arrive in as few as 3 days, once the 3-day rescission period ends.", "Los fondos pueden llegar en tan solo 3 días, una vez que termina el periodo de rescisión de 3 días."))])
    steps = ''.join(f'<article class="mx-card"><span class="ss-num">0{i+1}</span><h3>{h}</h3><p>{p}</p></article>' for i, (h, p) in enumerate(steps))
    fine = tr("Your home is used as collateral for this line of credit. Line limits, credit score, income and property requirements apply and can change. This is not a commitment to lend; all loans are subject to credit approval.",
              "Tu casa se usa como garantía de esta línea de crédito. Aplican límites y requisitos de crédito, ingresos y propiedad, que pueden cambiar. Esto no es un compromiso de préstamo; todos los préstamos están sujetos a aprobación de crédito.")
    lic = tr("Moxie Mortgage is a dba of NEXA Mortgage, LLC, NMLS #1660690. Equal Opportunity Lender. Serving 51 states and territories.",
             "Moxie Mortgage es un nombre comercial de NEXA Mortgage, LLC, NMLS #1660690. Prestamista con igualdad de oportunidades. Servimos en 51 estados y territorios.")
    rev = tr("Reviewed by Robert Lucido Jr., Founder, NMLS #2549484. Scotsman Guide Top Originator and 40 Under 40 Top Emerging Star. Updated January 2027.",
             "Revisado por Robert Lucido Jr., fundador, NMLS #2549484. Top Originator y 40 Under 40 Top Emerging Star de Scotsman Guide. Actualizado en enero de 2027.")
    h1 = tr(f"{n} HELOC:", f"HELOC en {es}:") + ' <span class="ss-grad">' + tr("keep your rate, use your&nbsp;equity", "conserva tu tasa, usa el valor de tu&nbsp;casa") + '</span>'
    body = f"""
<style>{EXTRA_CSS.strip()}{SS_CSS.strip()}{LOC_CSS.strip()}{SE_CSS.strip()}{HS_CSS.strip()}</style>
<section class="ss-hero" aria-labelledby="hs-h1"><span class="ss-orb a" aria-hidden="true"></span><span class="ss-orb b" aria-hidden="true"></span><span class="ss-orb c" aria-hidden="true"></span>
  <div class="mx-wrap">
    <div>
      <p class="ss-eyebrow">{tr("Home equity line of credit · " + n, "Línea de crédito sobre tu casa · " + es)}</p>
      <h1 id="hs-h1" class="ss-h1 lc-h1">{h1}</h1>
      <p class="ss-lede">{m['lede']}</p>
      <div class="mx-btns">{cta('hero', go)}{call('hero')}</div>
      <p class="ss-trust">{''.join(f'<span>{t}</span>' for t in trust)}</p>
    </div>
    <div class="ss-stage"><div class="ss-card lc-card"><small>{tr("At a glance", "En resumen")}</small><div class="lc-pin"><i>{PIN}</i><span>{tr(n, es)}</span></div><dl class="lc-dl">{dl}</dl></div></div>
  </div>
</section>
<section class="mx-sec" aria-labelledby="hs-quick" style="padding-top:48px;padding-bottom:48px">
  <div class="mx-wrap" style="display:block"><div class="se-quick"><h2 id="hs-quick" class="mx-h2">{qh}</h2><p class="se-speak">{quick}</p></div></div>
</section>{liens}{calc}
<section class="mx-sec mx-soft" aria-labelledby="hs-use">
  <div class="mx-wrap" style="display:block"><p class="mx-eyebrow">{tr("Ways to use it", "Formas de usarlo")}</p><h2 id="hs-use" class="mx-h2">{tr("Put your equity to work", "Pon a trabajar el valor de tu casa")}</h2><div class="ss-ways ss-rv">{uses}</div></div>
</section>
<section class="mx-sec" aria-labelledby="hs-know">
  <div class="mx-wrap" style="display:block"><p class="mx-eyebrow">{tr("Before you apply", "Antes de solicitar")}</p><h2 id="hs-know" class="mx-h2">{tr(f"What {n} homeowners should know", f"Lo que deben saber los propietarios en {es}")}</h2><ul class="ss-tips ss-rv">{tips}</ul></div>
</section>
<section class="mx-sec mx-soft" aria-labelledby="hs-how">
  <div class="mx-wrap" style="display:block"><p class="mx-eyebrow">{tr("How it works", "Cómo funciona")}</p><h2 id="hs-how" class="mx-h2">{tr("Three steps to your funds", "Tres pasos hacia tus fondos")}</h2><div class="ss-ways ss-rv">{steps}</div></div>
</section>
<section class="mx-sec" aria-labelledby="hs-faq">
  <div class="mx-wrap mx-two mx-two-faq">
    <div><p class="mx-eyebrow">{tr("FAQs", "Preguntas frecuentes")}</p><h2 id="hs-faq" class="mx-h2">{tr(f"{n} HELOC questions", f"Preguntas sobre el HELOC en {es}")}</h2>
      <p class="mx-muted" style="margin-top:14px !important">{tr("Don't see yours? Call", "¿No ves la tuya? Llama al")} {call('faq', 'mx-nowrap', False)}</p><p class="lc-rev">{rev}</p></div>
    {faq_details(faqs)}
  </div>
</section>
<section class="mx-sec mx-soft" aria-labelledby="hs-mk">
  <div class="mx-wrap" style="display:block"><p class="mx-eyebrow">{tr("Keep exploring", "Sigue explorando")}</p><h2 id="hs-mk" class="mx-h2">{tr(f"HELOC and home loan guides near {n}", f"Guías de HELOC y préstamos cerca de {es}")}</h2>
    <div class="se-mk">{mk}{f'<a href="{LOCG}">{tr("Where we lend", "Dónde prestamos")}<span>{tr("All locations →", "Todas las zonas →")}</span></a>' if m['guide'] == LOCG else f'<a href="{m["guide"]}">{tr("All of " + n, "Todo " + es)}<span>{guide}</span></a>'}{nbs}{'' if hi else f'<a href="/heloc">{tr("All about our HELOC", "Todo sobre nuestro HELOC")}<span>{tr("HELOC guide →", "Guía del HELOC →")}</span></a>'}</div></div>
</section>
<section class="mx-sec" aria-labelledby="hs-cta" style="padding-top:24px">
  <div class="mx-wrap" style="display:block">
    <div class="mx-cta"><div style="flex:1 1 420px"><h2 id="hs-cta" class="mx-h2" style="color:#fff">{tr("Ready to use your equity?", "¿Listo para usar el valor de tu casa?")}</h2>
      <p>{tr("Talk to our Hawaii loan team or start your application online.", "Habla con nuestro equipo de Hawái o empieza tu solicitud en línea.") if hi else tr("See your rate and line amount in minutes, with no impact to your credit.", "Ve tu tasa y el monto de tu línea en minutos, sin afectar tu crédito.")}</p></div>
      <div class="mx-btns">{cta('cta', go)}{call('cta')}</div></div>
    <div class="mx-fineprint mx-fine"><p>{fine}</p><p>{lic}</p></div>
  </div>
</section>
"""
    body = re.sub(r'<(h1|h2|h3)([^>]*)>(.*?)</\1>', tie, body, flags=re.S)
    script = f"""
root.classList.add('ss-js');
var PAGE = '{page}', ST = '{m['st']}'; window.MX_HELOC = {{ page: PAGE, state: ST }};
root.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a'); if (!a || !root.contains(a)) return;
  if (a.hasAttribute('data-cta')) MX.track('heloc_apply_click', {{ page: PAGE, state: ST, position: a.getAttribute('data-cta'), destination: '{'moxie_application' if hi else 'aven'}' }});
  else if (a.hasAttribute('data-call')) MX.track('call_click', {{ page: PAGE, position: a.getAttribute('data-call'), phone: a.getAttribute('href').replace('tel:', '') }});
}});
root.querySelectorAll('.mx-faq details').forEach(function (d) {{ d.addEventListener('toggle', function () {{ if (d.open) MX.track('faq_open', {{ page: PAGE, question: d.querySelector('h3').textContent }}); }}); }});
{'' if hi else CALC_JS.strip().replace('CAPV', 'y' if cap else 'n') + SITE_CTA.strip()}
{SS_JS.strip()}
"""
    allf = ([HI_FAQ[0]] + faqs) if hi else [ex_q[:1] + ex_a[:1]] + faqs
    graph = [ORG,
      {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": m['title'], "description": m['desc'], "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Moxie Mortgage", "publisher": {"@id": SITE + "/#org"}},
       "about": {"@id": SITE + path + "#service"}, "inLanguage": "en-US", "breadcrumb": {"@id": SITE + path + "#breadcrumb"}, "dateModified": DATE, "lastReviewed": DATE, "reviewedBy": PERSON, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".ss-h1", ".ss-lede", ".se-speak"]}},
      {"@type": "Service", "@id": SITE + path + "#service", "serviceType": "Home equity line of credit (HELOC)", "name": f"{n} HELOC", "description": m['desc'], "provider": {"@id": SITE + "/#org"}, "url": SITE + path, "telephone": "+1-" + ph.replace('.', '-'), "areaServed": {"@type": "State", "name": n}},
      {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "HELOC", "item": SITE + "/heloc"}, {"@type": "ListItem", "position": 3, "name": n, "item": SITE + path}]},
      faq_schema([(plain(q), plain(a)) for q, a in allf])]
    out = wrap(root, body, script, jsonld(graph), f'HELOC · {n.upper()} ({path})').replace(f'<div class="mxp" id="{root}">', f'<div class="mxp ss-js" id="{root}">', 1)
    assert len(m['title']) <= 62 and len(m['desc']) <= 160, (page, len(m['title']), len(m['desc']))
    assert not re.search(r'broker|averra|loan store', out, re.I)
    out = out.replace('D.C..', 'D.C.')
    open(f'/home/claude/build/out/moxie-heloc-{m["short"]}-embed.html', 'w', encoding='utf-8').write(out)
    print(f'{page:20} {len(out)//1024} KB | title {len(m["title"])} | desc {len(m["desc"])}')

if __name__ == '__main__':
    import sys
    for m in S: build(m)
    natr.dump('_heloc_state_auto')
    for m in S:
        open(f'/home/claude/build/es/mx-heloc-{m["short"]}.py', 'w').write(
"import json as _j, re as _re, html as _h\n"
f"_raw = _re.sub(r'\\s+', ' ', _h.unescape(_re.sub(r'<[^>]+>', '\\n', open('/home/claude/build/out/moxie-heloc-{m['short']}-embed.html', encoding='utf-8').read())))\n"
"T = {k: v for k, v in _j.load(open('/home/claude/build/es/_heloc_state_auto.json', encoding='utf-8'))['t'].items() if k in _raw}\n")
