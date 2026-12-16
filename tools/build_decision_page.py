"""Builds research/critique/index.html (phone-friendly decision page) from merged critic scores."""
import json, html, os
K = os.path.join(os.path.dirname(__file__), "..")
M = {r["no"]: r for r in json.load(open(f"{K}/research/critique/scores_merged.json"))}
LENS = ["Summer", "Moisture", "Dust", "Upkeep", "Tradition", "Security/use", "Build/cost", "Facade/15 yrs", "Regret"]
e = html.escape
def chips(n):
    r = M[n]; L = r["lens"]
    out = "".join(f'<span class="c s{int(L[k][0])//2}">{k} {L[k][0]:g}</span>' for k in LENS if k in L)
    return f'<div class="chips"><span class="c big">Looks {r["looks"]}</span><span class="c big">Practical {r["practical"]}</span>{out}</div>'
def card(n, title, pros, cons, fix=""):
    r = M[n]
    return f'''<div class="card"><img loading="lazy" src="thumbs/{n}.jpg" alt=""><div class="b"><h3>#{n} · {e(title)}</h3><p class="id">{r["id"]} · <a href="../../{r["file"]}">full image</a></p>{chips(n)}
<p><b>👍</b> {e(pros)}</p><p><b>👎</b> {e(cons)}</p>{f'<p><b>🔧 Fix:</b> {e(fix)}</p>' if fix else ''}</div></div>'''
T1 = [card(7, "Lakshmi crown, calm door (L10) ★ RECOMMENDED", "Gaja Lakshmi with peacocks high in the crown, away from rain and mop. Smooth jambs and leaf wipe in about 10 min a week. Looks 9.2, tradition 8, and the best practical score of any design with a god.", "The flush leaf with brass strips can move or gap in 45 °C dry wind. The long pull on the right side gets hot in afternoon sun, and the brass lotus is small.", "Use a framed raised-panel leaf (as in #23) instead of a flush slab, and a mortise lever with a short pull. Make the lotus or kalasha 250–300 mm."),
      card(9, "Tirumala Shankha-Namam-Chakra (D01)", "Tradition 10 out of 10: the symbols are in the correct order, high up, and match your Tirupati faith. The framed three-panel leaf is stable.", "Carved lotus jambs run down to the mopped floor. The symbols are small, and the brass can streak green if rain reaches it. About 16 min a week of cleaning.", "Make the symbols about 1.5 times bigger. Stop the jamb carving 450 mm above the floor and use plain plinth blocks below."),
      card(13, "Dasavatara band (D06)", "The most balanced design: none of its nine lens scores is below 7. A calm leaf, a compact lever and about 11 min a week of cleaning.", "The ten small avatar niches are hard to read from the steps, so it can feel plain.", "Use fewer, larger niches (five), or move the avatars onto the leaf top rail at eye height and above.")]
T2 = [card(12, "Venugopala and cows (D04): best looks of all", "Looks 9.4, the highest of any design. One big carved feather on the leaf is the focal point. Krishna with cows is warm and auspicious.", "Practical score 6.5: the carved crown and jambs collect dust, and the feather etched in the glass vanishes behind the bars.", "Use plain jamb feet and lacquered brass, and plain frosted glass instead of etched."),
      card(16, "Lotus throughout (N08)", "Looks 9.2 and no god, so it is easy on rules. Calm and elegant.", "Lotus jambs to the floor collect dust and mop splash. Practical score 6.4.", "Keep lotus carving to the crown and the upper jamb only."),
      card(6, "Lakshmi and swans (L07)", "Looks 9.1 and graceful. A swan-pair brass centrepiece on a calm leaf.", "The crown is thin, and the etched glass looks pieced together. Practical score 6.0.", "Use G2 frosted glass with the motif between the bars.")]
T3 = [card(23, "Two-panel door with brass kalasha (S04)", "First on the Gemini panel and first on the regret test. Framed panels handle heat best, cleaning takes about 7 min a week, and re-polishing is cheap.", "Understated for a main entrance. Two tall panels can read as a pair of doors.", "Use three stacked panels instead of two side by side, and a larger kalasha."),
      card(22, "Teak with brass Om (S03)", "Looks 9.2, wipes in about 5 min a week, and the Om is removable.", "Can feel stark, more like a pooja-room door. A flush slab moves in summer.", "Use a framed leaf and a shorter pull."),
      card(24, "Single lotus medallion (S08)", "A tasteful carved lotus with a smooth lower leaf that resists splash.", "The crown is modest.", "Add the L10 crown.")]
AV = [(26, "Chettinad PLUS"), (27, "Murugan PLUS"), (3, "Tree of life with green glass (L03)"), (10, "Murugan with stained glass (D02)"), (32, "Black and brass"), (36, "Chettinad mansion (R1)"), (34, "Gaja Lakshmi classic (R1), arched top")]
avoid = "".join(f'<li>#{n} {e(t)}: practical {M[n]["practical"]} (looks {M[n]["looks"] or "–"}). Deep carving or brass to the floor means 25–40 min a week of dusting, rain and termite entry, and heat on brass.</li>' for n, t in AV)
rows = "".join(f'<tr><td>{i}</td><td>#{r["no"]}</td><td>{e(r["name"][:34])}</td><td>{r["looks"] or "–"}</td><td>{r["practical"]}</td>' + "".join(f'<td>{r["lens"].get(k, ("–",))[0]}</td>' for k in LENS) + "</tr>"
               for i, r in enumerate(sorted(M.values(), key=lambda r: -(r["overall"] or 0)), 1))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Main door: which one to choose</title>
<style>body{{margin:0;font:16px/1.45 system-ui,sans-serif;background:#1b1712;color:#f1e8da}}main{{max-width:760px;margin:auto;padding:12px}}h1{{font-size:22px}}h2{{font-size:19px;margin-top:28px;border-bottom:1px solid #5a4a36;padding-bottom:4px}}h3{{font-size:17px;margin:0 0 4px}}a{{color:#e2b35b}}
.card{{background:#2a221a;border-radius:12px;overflow:hidden;margin:12px 0}}.card img{{width:100%;display:block}}.b{{padding:10px 12px}}.id{{font-size:13px;color:#c9b597;margin:0 0 6px}}
.chips{{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0}}.c{{font-size:12px;padding:2px 6px;border-radius:10px;background:#3a2f23}}.c.big{{background:#8a6a2c;color:#fff}}.s0,.s1{{background:#6b2a22}}.s2{{background:#6b5222}}.s3,.s4,.s5{{background:#2f5a2a}}
.box{{background:#2a221a;border-radius:12px;padding:10px 14px}}table{{border-collapse:collapse;font-size:12px;display:block;overflow-x:auto}}td,th{{border:1px solid #4a3c2c;padding:3px 5px;white-space:nowrap}}li{{margin:6px 0}}</style></head><body><main>
<h1>Main door: which one to choose</h1>
<p>Ten critics (5 Gemini and 5 Codex, all at low effort) scored 37 of the best doors and 8 glass options. Each looked from one angle: summer, moisture, dust, upkeep, tradition, security, build cost, fit with the wall, and 5-year regret. "Looks" is the earlier blind Astra score. Scores are 1–10, higher is better.</p>
<div class="box"><b>Short answer.</b> Choose <b>#7, the Lakshmi crown with a calm door</b>, built with a framed-panel leaf, plain jamb feet, a mortise lever and frosted lotus glass (G2). It keeps Gaja Lakshmi grand and high, and stays easy to live with. If you want more drama, take the crown from <b>#12</b> (Venugopala) or <b>#9</b> (Tirumala) on the same calm leaf.</div>
<h2>🪷 Track 1: devotional and practical (best for you)</h2>{''.join(T1)}
<h2>✨ Track 2: showpiece (accept 20–40 min a week of dusting)</h2>{''.join(T2)}
<h2>🌿 Track 3: calm premium (lowest upkeep)</h2>{''.join(T3)}
<h2>🧩 Mix and match (build from the best parts)</h2><div class="box"><ol>
<li><b>Lakshmi practical (recommended):</b> #7 Gaja Lakshmi crown · smooth jambs on plain granite plinth blocks · framed leaf with one raised upper panel and a 300 mm cast brass kalasha (#1 / #23) · mortise lever, with the pull on the shaded side (as in #33) · G2 frosted lotus glass.</li>
<li><b>Lakshmi grand:</b> #1 Gaja Lakshmi procession crown (elephants, cows, peacocks) · #7 brass-lined casing · #1 raised-panel leaf and lotus pull · G2 glass. Grander, but about 20 min a week of dusting.</li>
<li><b>Murugan:</b> #27 peacock-and-rooster crown with the brass vel · #13 fluted casing and single-field leaf · #7 slim pull · G1 fluted glass.</li>
<li><b>Calm premium:</b> #17 fan crown · #7 casing and slim pull · #25 framed slab with a flush brass kolam (#28) · G1.</li>
<li><b>Best value:</b> #25 plain casing and slab · #23 small brass kalasha · #13 mortise lever · plain frosted glass.</li></ol></div>
<h2>🪟 Glass behind the bars</h2><div class="card"><img loading="lazy" src="thumbs/G2.jpg" alt=""><div class="b"><p><b>1. G2: frosted with an etched lotus</b> (Gemini #1; Astra pass). High privacy, cuts the afternoon glare, about 3 min a week to clean. Put the motif <i>between</i> the bars.</p>
<p><b>2. G1: clear fluted</b> (Astra's top). Cheapest to replace and drains rain well, but lets glare in and its grooves hold dust.</p><p><b>3. G3: bronze tint</b>. Easiest to wipe, but shows silhouettes at night.</p><p>❌ Avoid stained glass (G6) and green back-painted glass (G7): heat, monsoon seals, and they can't be matched locally.</p></div></div>
<h2>❌ Avoid (lovely renders, hard to live with here)</h2><div class="box"><ul>{avoid}</ul></div>
<h2>🔧 Build rules every critic agreed on</h2><div class="box"><ul>
<li><b>No deep carving in the bottom 450 mm</b>, especially on the open right jamb. Use plain teak plinth blocks on granite. This was the biggest regret risk.</li>
<li><b>Framed raised panels, not a wide flush slab or flush brass strips</b>: 45 °C dry wind makes teak move.</li>
<li><b>Lacquered brass</b>, and the pull on the shaded side. No hanging bells (dust, rattle, door swing).</li>
<li><b>Exterior UV-PU finish</b>, recoated every 2–3 years. Seal the end grain, add a drip groove under the head, and use neutral silicone on the glass.</li>
<li>Gods only <b>above about 1.4 m</b>, never on the lock rail.</li></ul></div>
<h2>📊 Full ranking (looks plus practical)</h2><table><tr><th>Rank</th><th>#</th><th>Name</th><th>Looks</th><th>Practical</th>{''.join(f"<th>{k}</th>" for k in LENS)}</tr>{rows}</table>
<p style="font-size:13px">Critic files: <a href="CANDIDATES.md">CANDIDATES.md</a> · gemini_A–F, gemini_SUMMARY, codex_E/G/H/I/J (.md) in this folder. The Antigravity orchestrator reported that it ran its Gemini workers on gemini-flash-worker-agy.</p>
</main></body></html>'''
open(f"{K}/research/critique/index.html", "w").write(page); print("ok")
