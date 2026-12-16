"""Builds parts/index.html: top-10 lists per component with a tap-to-pick recipe builder (thumbnails only, no design-image edits)."""
import os, json, html
from PIL import Image
K = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
O = f"{K}/parts"; os.makedirs(f"{O}/thumbs", exist_ok=True)
e = html.escape
S = {  # section: (emoji, title, intro, [(code, title, file, pro, con)])
"D": ("🏆", "Top 10 complete doors", "Ranked by looks plus practicality plus tradition across all 10 critics. Tap a card to pick it as a whole design.", [
 ("D1","Lakshmi crown, calm door (L10) ★ recommended","outputs/R4/L10_v2.png","Gaja Lakshmi with peacocks high in the crown, calm brass-lined leaf. Looks 9.2, best practical score of any design with a god.","Flush leaf can move in 45 °C heat; make it a framed panel leaf. The lotus is small."),
 ("D2","Tirumala Shankha-Namam-Chakra (D01)","outputs/R4/D01_v1.png","Tradition 10/10, matches the Tirupati faith, correct symbol order, framed leaf.","The symbols are small; carved jambs run to the mopped floor."),
 ("D3","Venugopala and cows (D04)","outputs/R4/D04_v1.png","Best looks of all (9.4). One big carved feather on the leaf is the focal point.","Dust in the crown and jambs; the etched feather hides behind the bars."),
 ("D4","Gaja Lakshmi grand procession (L01)","outputs/R4/L01_v1.png","The richest Lakshmi crown: elephants pouring water, cows and peacocks, with a brass kalasha.","Parrot jambs reach the splash zone; about 20 min a week of dusting."),
 ("D5","Lakshmi and Kamadhenu (L02)","outputs/R4/L02_v2.png","Lakshmi with cows and lamps, a brass sun-lotus medallion and bronze fluted glass.","The bell-tip pull crowds the keyhole; the stacked jamb pots collect grit."),
 ("D6","Lakshmi, cows and tulasi (L11)","outputs/R4/L11_v1.png","A carved cow and calf on the leaf: warm and family-feeling.","The tulasi planters in the crown are tiny; the carving collects dust."),
 ("D7","Lotus throughout (N08)","outputs/R4/N08_v1.png","Looks 9.2, no god, calm and elegant, with a big brass lotus.","Lotus jambs run to the floor."),
 ("D8","Dasavatara band (D06)","outputs/R4/D06_v1.png","The most balanced: no critic scored it under 7. Calm leaf and fluted jambs.","The avatar niches are too small to read from the steps."),
 ("D9","Annam Deepam (final round C08)","outputs/approved/F_V1_C08.png","Swans and a lamp, high on a calm leaf. The pull is on the shaded side.","The frame is flat with no crown."),
 ("D10","Kalasha and mango-leaf thoranam (N06)","outputs/R4/N06_v1.png","Festive and auspicious: a thoranam with a purna kalasha.","The hanging bells collect dust and need room to swing."),
]),
"C": ("👑", "Top 10 crowns (head panels)", "The crown is high and sheltered, so this is the BEST place to put rich carving. A monthly brush is enough.", [
 ("C1","Gaja Lakshmi with cows and peacocks (Chettinad frieze close-up)","outputs/R3/Z_CH_frieze_v1.png","The frieze you loved: Lakshmi, elephants pouring water, cows and peacocks.","The brass studs and the very deep relief add dusting and cost."),
 ("C2","Gaja Lakshmi procession (L01)","outputs/R4/L01_v1.png","A full square panel with a clear centre and good balance.","The figures are small for a 450 mm panel; carve them deeper and fewer."),
 ("C3","Gaja Lakshmi with peacocks (L10)","outputs/R4/L10_v2.png","Calm, high, readable: pairs with any leaf.","Slightly thin; can be made 10–15% taller."),
 ("C4","Gaja Lakshmi and elephants (round 1 detail)","outputs/approved/V5_MD-01.png","Crisp carving with lotus scrolls: a good carver's reference.","The original had an arched top; ask for it square."),
 ("C5","Venugopala and cows (D04)","outputs/R4/D04_v1.png","Krishna with cows: warm and devotional.","Krishna is small; enlarge the centre figure."),
 ("C6","Tirumala Shankha-Namam-Chakra with elephants (D01)","outputs/R4/D01_v1.png","Faith-specific and in the correct order.","Make the symbols 1.5 times bigger, in brass."),
 ("C7","Murugan peacock fan and rooster niches (zoom)","outputs/R3/Z_MU_frieze_v1.png","Dramatic dancing peacocks; reads as Murugan from the road.","The feather grooves are the dustiest part."),
 ("C8","Lakshmi, Kamadhenu and lamps (L02)","outputs/R4/L02_v2.png","Cows and deepams: very auspicious.","The lamps at the ends are tiny."),
 ("C9","Lakshmi with swans on a lotus pond (L07)","outputs/R4/L07_v1.png","Graceful and calm.","Thin; needs more depth."),
 ("C10","Lotus pond (N08)","outputs/R4/N08_v1.png","No god, timeless.","Less grand than the Lakshmi crowns."),
]),
"J": ("🏛️", "Top 10 frames and jambs (side posts)", "The jambs reach the mopped floor and the open right side gets rain. Rule: no deep carving in the bottom 450 mm; use a plain teak plinth block on the granite.", [
 ("J1","Smooth jambs with a fine brass line (L10)","outputs/R4/L10_v2.png","The easiest to keep clean; works under any crown.","The brass line must be fitted flush."),
 ("J2","Straight-fluted jambs (D06)","outputs/R4/D06_v1.png","Depth without fuss; classic.","Seal the flutes at the foot."),
 ("J3","Peacock-feather vine jambs (Murugan zoom)","outputs/R3/Z_MU_jamb_v1.png","Rich and continuous with the crown.","Dust; stop the vine 450 mm above the floor."),
 ("J4","Parrot creeper with kalasha bases (L01)","outputs/R4/L01_v1.png","Very traditional with a strong vertical rhythm.","The kalasha bases sit in the splash zone; raise them onto plinths."),
 ("J5","Plain jambs with carved kalasha bases (M04)","outputs/R4/M04_v1.png","Simple, with one ornament low down.","The base carving is where the mop hits; seal well."),
 ("J6","Lathe-turned half pillars (N07, frame only)","outputs/R4/N07_v1.png","Hoysala feel and easy to turn on a lathe.","Ignore this design's two-column leaf."),
 ("J7","Chettinad pillar with brass caps (round 1 detail)","outputs/approved/V5_MD-05.png","Mansion look, with brass caps at the head and foot.","Heavy; the brass heats in sun."),
 ("J8","Yali bracket at the crown corner (Chettinad zoom)","outputs/R3/Z_CH_bracket_v1.png","A guardian accent where jamb meets crown, high and dry.","It projects; keep it inside the casing width."),
 ("J9","Flat square casing (S99d)","outputs/R4/S99d_v1.png","The cheapest and fastest to clean.","Plain; needs a rich crown above it."),
 ("J10","Stacked lotus-rosette jambs (L12)","outputs/R4/L12_v1.png","A jewel-like rhythm.","Lots of dust ledges; use it only above 450 mm."),
]),
"L": ("🚪", "Top 10 door leaves (the shutter)", "Pick a FRAMED panel leaf (not a wide flush slab). Keep gods above 1.4 m and the lock rail plain.", [
 ("L1","Kalasha above a lotus medallion with two lower panels (round 1 door only)","outputs/approved/V4_MD-01.png","Classic framed leaf with two auspicious motifs, stable in heat.","The arched top panel should be made square."),
 ("L2","Brass Lakshmi plaque in a square panel (L05)","outputs/R4/L05_v2.png","Lakshmi on the door itself, in long-lasting brass.","The pull is too close to the plaque; move it lower."),
 ("L3","One big carved peacock feather (D04)","outputs/R4/D04_v1.png","A single bold focal point, easy to wipe around.","Diagonal carving needs a skilled carver."),
 ("L4","Kamadhenu round medallion (round 1 door only)","outputs/approved/V4_MD-08.png","Cow and calf in a roundel, calm below.","Medallion detail needs brushing."),
 ("L5","Carved cow and calf under a tree (L11)","outputs/R4/L11_v1.png","Warm story panel.","The calf blends into the tree trunk."),
 ("L6","Annapakshi swan on a lotus pond (round 1 door only)","outputs/approved/V4_MD-11.png","Elegant, with one panel of carving.","The arched top panel should be made square."),
 ("L7","Kalasha and lotus jali (round 1 door only)","outputs/approved/V4_MD-07.png","Very ornate upper half.","The pierced jali collects dust; make it solid relief."),
 ("L8","Single broad field (D06)","outputs/R4/D06_v1.png","Takes any centrepiece; the easiest to clean.","Plain on its own."),
 ("L9","Flush brass kolam inlay (round 3 Kolam)","outputs/R3/S_S5_v2.png","Intricate but flat, so wipes easily.","Brass and teak move differently in summer; needs precise fitting."),
 ("L10","Two raised lotus medallions (round 1 door only)","outputs/approved/V4_MD-09.png","Balanced and timeless.","Make sure it is clearly one leaf."),
]),
"P": ("✨", "Top 10 centrepieces and brass", "One hero brass piece at eye level or above. Lacquered brass keeps its colour without weekly polishing.", [
 ("P1","Purna kalasha with mango leaves and coconut (L01)","outputs/R4/L01_v1.png","The most auspicious and universal.","The leaves need brushing."),
 ("P2","Brass Lakshmi plaque (L05)","outputs/R4/L05_v2.png","Lakshmi welcomes every guest.","Keep it above 1.4 m."),
 ("P3","Brass vel between peacocks (Murugan zoom)","outputs/R3/Z_MU_vel_v3.png","One clear Murugan emblem.","The spear tip can snag a cloth."),
 ("P4","Sun-lotus medallion (L02)","outputs/R4/L02_v2.png","A bold round brass form.","Large casting; needs a good foundry."),
 ("P5","Big cast brass lotus (N08)","outputs/R4/N08_v1.png","Works with or without a god theme.","It projects; dust settles in the petals."),
 ("P6","Hamsa swan pair (L07)","outputs/R4/L07_v1.png","Graceful and unusual.","Small; make it about 300 mm."),
 ("P7","Lion-face ring knocker (Chettinad zoom)","outputs/R3/Z_CH_knocker_v3.png","Heritage drama.","Heavy and noisy; can scratch."),
 ("P8","Brass pieces sheet: 1 Lakshmi, 2 bells, 3 garland, 5 kalasha pair, 7 lotus strip, 10 number plate","outputs/R3/SH_brass_v1.png","Ten foundry-ready pieces to choose from (quote the number).","Bells (2) collect dust and rattle."),
 ("P9","Flush brass kolam (round 3 Kolam)","outputs/R3/S_S5_v2.png","Detail with nothing sticking out.","Precise routing needed."),
 ("P10","Small brass Om (S03)","outputs/R4/S03_v1.png","Simple and devotional.","More pooja-room than main door."),
]),
"H": ("🔑", "Top 10 handles and locks", "Use a mortise lock with a deadbolt (or a digital lock rated for thick doors). Put the pull on the side that stays in shade.", [
 ("H1","Lotus-bud brass pull (Murugan zoom)","outputs/R3/Z_MU_pull_v1.png","The best-looking pull, a good grip, and it matches its design exactly.","Engraving collects grime."),
 ("H2","Handles sheet: 1 lotus bar, 6 vel, 9 rope twist (best picks)","outputs/R3/SH_handles_v1.png","Ten cast options (quote the number). Avoid 2 (elephant face) and 7 (bell).","Long pulls heat in afternoon sun."),
 ("H3","Brass mortise lever (LK-1)","outputs/approved/LK_1.png","One-handed and secure with a deadbolt.","The backplate edge collects grime."),
 ("H4","Long brass pull with mortise (LK-2)","outputs/approved/LK_2.png","Grand and easy to grip.","Needs a separate latch."),
 ("H5","Brass digital keypad (LK-3)","outputs/approved/LK_3.png","No keys; codes for family.","Batteries; choose a model for 45–50 mm doors."),
 ("H6","Matte black digital lock (LK-4)","outputs/approved/LK_4.png","Modern and stays cooler than brass in sun.","Black clashes with temple carving."),
 ("H7","Slim long bar pull (L10)","outputs/R4/L10_v2.png","Clean and suits any crown.","Gets hot on the sunny right side."),
 ("H8","Engraved lotus D-pull (L05)","outputs/R4/L05_v2.png","Comfortable grip with a rich look.","Mount it away from the plaque."),
 ("H9","Chettinad lock plate close-up","outputs/R3/Z_CH_lock_v3.png","A heritage lock plate with a keyhole.","Ornate, so more to clean."),
 ("H10","Tower bolt, ring and lock (round 1 Kerala detail)","outputs/approved/V5_MD-06.png","Traditional Kerala hardware.","Old-style; use it with a modern lock."),
]),
"G": ("🪟", "Top glass behind the bars", "Laminated toughened glass, sealed with neutral silicone. Put any motif BETWEEN the bars.", [
 ("G1","Frosted with an etched lotus creeper (G02) ★","outputs/R4/G02_v1.png","Gemini's #1 glass: privacy, cuts glare, auspicious, about 3 min a week.","The bars hide part of the vine."),
 ("G2","Clear fluted (reeded) (G01)","outputs/R4/G01_v1.png","Astra's top: bright, cheap to replace, drains rain.","Glare and dust in the flutes."),
 ("G3","Bronze tint (G04)","outputs/R4/G04_v1.png","The easiest to wipe; blocks UV.","Shows silhouettes at night."),
 ("G4","Frosted kolam (G06)","outputs/R4/G06_v1.png","Traditional geometry.","Busy with the bars."),
 ("G5","Graduated frosted dots (G99e)","outputs/R4/G99e_v1.png","Privacy at eye height, light above and below.","Modern look."),
 ("G6","Ten-glass sample board: see #9 mango leaves, #8 brass mesh","outputs/R4/G07_v1.png","Show this to the glass fabricator.","Samples are squatter than real panes."),
 ("G7","Rods with etched frost (round 1 side-light)","outputs/approved/SL_5.png","Plain and dependable.","Plain."),
 ("G8","Side-lights sheet: 2 kolam, 5 brass rods, 7 tree of life","outputs/R3/SH_sidelights_v2.png","Screen ideas, if you ever add a brass screen.","Screens add dust; you chose glass behind the bars."),
]),
}
cards = {}
for sec, (_, _, _, items) in S.items():
    for code, t, f, p, c in items:
        tn = f"thumbs/{code}.jpg"
        im = Image.open(f"{K}/{f}").convert("RGB"); im.thumbnail((800, 1200)); im.save(f"{O}/{tn}", quality=80)
body = ""
for sec, (emo, title, intro, items) in S.items():
    body += f'<h2 id="{sec}">{emo} {e(title)}</h2><p class="intro">{e(intro)}</p>'
    for code, t, f, p, c in items:
        body += f'''<div class="card" data-code="{code}" data-sec="{sec}"><a href="../{f}"><img loading="lazy" src="thumbs/{code}.jpg" alt=""></a><div class="b"><h3><span class="code">{code}</span> {e(t)}</h3>
<p>👍 {e(p)}</p><p>👎 {e(c)}</p><button onclick="pick('{sec}','{code}',this)">Pick {code}</button></div></div>'''
nav = " · ".join(f'<a href="#{s}">{v[1].replace("Top 10 ","").replace("Top ","")}</a>' for s, v in S.items())
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Main door parts library</title>
<style>body{{margin:0;font:16px/1.45 system-ui,sans-serif;background:#1b1712;color:#f1e8da}}main{{max-width:760px;margin:auto;padding:12px 12px 120px}}h1{{font-size:22px}}h2{{font-size:19px;margin-top:30px;border-bottom:1px solid #5a4a36;padding-bottom:4px}}h3{{font-size:16px;margin:0 0 4px}}a{{color:#e2b35b}}
.intro{{color:#c9b597;font-size:14px}}.card{{background:#2a221a;border-radius:12px;overflow:hidden;margin:12px 0}}.card img{{width:100%;display:block;max-height:520px;object-fit:contain;background:#000}}.b{{padding:10px 12px}}.b p{{margin:6px 0;font-size:15px}}
.code{{background:#8a6a2c;color:#fff;border-radius:8px;padding:1px 7px;margin-right:4px}}button{{background:#3a2f23;color:#f1e8da;border:1px solid #8a6a2c;border-radius:8px;padding:8px 14px;font-size:15px}}button.on{{background:#8a6a2c;color:#fff}}
nav{{font-size:14px;line-height:2}}#bar{{position:fixed;left:0;right:0;bottom:0;background:#120f0b;border-top:1px solid #8a6a2c;padding:10px 12px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}}#recipe{{flex:1;font-weight:600}}.box{{background:#2a221a;border-radius:12px;padding:10px 14px}}</style></head><body><main>
<h1>Main door parts library</h1>
<p>The best crowns, jambs, door leaves, brass pieces, handles and glass from every round, chosen with the 10-critic review (Gemini and Codex) and the blind Astra scores. Tap a picture to see it full size. Tap <b>Pick</b> in each section to build your own door; your recipe appears at the bottom. Copy it and send it to me, and I'll render it on your real photo.</p>
<div class="box"><b>The rule that makes any mix work:</b> put the rich carving in the <b>crown</b> (high and dry); keep the <b>jambs</b> calm in the bottom 450 mm; use a <b>framed panel leaf</b> with ONE brass hero piece; lacquered brass; frosted glass behind the bars. <br><b>Example:</b> C1 + J1 + L1 + P1 + H1 + G1 = Gaja Lakshmi crown, calm jambs, kalasha leaf, lotus pull, frosted lotus glass.</div>
<nav>{nav} · <a href="../research/critique/index.html">10-critic verdict</a> · <a href="../index.html">home</a></nav>
{body}
</main><div id="bar"><span id="recipe">Your door: tap Pick in each section</span><button onclick="copyR()">Copy</button><button onclick="clearR()">Clear</button></div>
<script>
const R=JSON.parse(localStorage.getItem('doorRecipe')||'{{}}');const order=['D','C','J','L','P','H','G'];
function show(){{const t=order.filter(s=>R[s]).map(s=>R[s]).join(' + ');document.getElementById('recipe').textContent=t?('Your door: '+t):'Your door: tap Pick in each section';document.querySelectorAll('.card button').forEach(b=>{{const c=b.closest('.card');b.classList.toggle('on',R[c.dataset.sec]===c.dataset.code);b.textContent=(R[c.dataset.sec]===c.dataset.code?'✓ Picked ':'Pick ')+c.dataset.code}});localStorage.setItem('doorRecipe',JSON.stringify(R))}}
function pick(s,c){{R[s]=R[s]===c?undefined:c;if(!R[s])delete R[s];show()}}
function clearR(){{for(const k in R)delete R[k];show()}}
function copyR(){{const t=document.getElementById('recipe').textContent;navigator.clipboard?navigator.clipboard.writeText(t).then(()=>alert('Copied: '+t)):prompt('Copy this',t)}}
show();
</script></body></html>'''
open(f"{O}/index.html", "w").write(page)
print("ok", sum(len(v[3]) for v in S.values()), "items")
