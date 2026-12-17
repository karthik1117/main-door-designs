"""Builds the phone-first Main Door Design Book at the repo root (index.html + data.js + picks.js + img/ + th/).
Layout follows the owner's pooja-room design book. Images are only resized copies (JPG) for fast phone loading;
the original PNGs in outputs/ are untouched. Template: tools/book_template.html."""
import os, re, json, html, datetime, collections
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

K = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = f"{K}/outputs"

def jpg(rel):  # rel is relative to outputs/
    return re.sub(r"\.(png|jpe?g|webp)$", ".jpg", rel, flags=re.I)

def conv(rel):
    src = f"{OUT}/{rel}"; f = f"{K}/img/{jpg(rel)}"; t = f"{K}/th/{jpg(rel)}"
    if os.path.exists(f) and os.path.exists(t) and os.path.getmtime(f) >= os.path.getmtime(src):
        im = Image.open(t); return rel, im.size
    os.makedirs(os.path.dirname(f), exist_ok=True); os.makedirs(os.path.dirname(t), exist_ok=True)
    im = Image.open(src).convert("RGB")
    a = im.copy(); a.thumbnail((1400, 1400)); a.save(f, quality=80, optimize=True, progressive=True)
    b = im.copy(); b.thumbnail((520, 700)); b.save(t, quality=74, optimize=True)
    return rel, b.size

def L(rel):
    return {"f": "img/" + jpg(rel), "t": "th/" + jpg(rel)}

# ---------- every image, by round ----------
s = open(f"{OUT}/all-images-data.js").read(); ITEMS = json.loads(s[s.index("=") + 1:].strip().rstrip(";"))["items"]
g = open(f"{OUT}/gallery-data.js").read(); GAL = json.loads(g[g.index("=") + 1:].strip().rstrip(";"))
BYFILE = {d["file"]: d for d in GAL["designs"]}
SC = {}
for line in open(f"{K}/research/round4/scores.tsv"):
    p = line.rstrip("\n").split("\t")
    if len(p) >= 5: SC[p[0]] = p

def base(rel):
    n = rel.split("/")[-1]
    n = re.sub(r"\.(png|jpe?g|webp)$", "", n, flags=re.I)
    n = re.sub(r"(_prior_to_confidence|_confidence\d*|_v\d+)$", "", n)
    return n

def lookup(rel):
    if rel in BYFILE: return BYFILE[rel]
    b = base(rel)
    for cand in (f"approved/{b}.png", f"not_passed/{b}.png", f"R4/{b}_v1.png", f"R3/{b}_v1.png"):
        if cand in BYFILE: return BYFILE[cand]
    return None

ROUNDS = [("r4", "Round 4", "Dec 2026", "53 designs: Lakshmi-led, other gods, no god, simple, mixed and glass studies. Every one keeps your real entrance photo."),
          ("r3", "Round 3", "Dec 2026", "Chettinad PLUS and Murugan PLUS refined, simple doors, close-ups of crowns, jambs, pulls and brass sheets."),
          ("r2", "Round 2 (10 Dec)", "10 Dec 2026", "First designs on the 10 Dec as-built photo: Chettinad, Murugan and others, with close-ups and evening views."),
          ("fin", "Final round (Dec)", "Dec 2026", "Final-round concepts C01 to C12 with close-ups and evening views."),
          ("r1", "Round 1 (Nov)", "Nov 2026", "The first twelve door systems (MD-01 to MD-12), lights, granite, side-light and lock studies."),
          ("pub", "Published picks (all rounds)", "", "The pictures that were published as passed or not passed in the earlier galleries.")]
ALLFILES = [i["file"] for i in ITEMS]

def build_rounds(sizes):
    out = []
    for key, title, date, note in ROUNDS:
        its = [i for i in ITEMS if i["round"] == title]
        groups = collections.OrderedDict()
        for i in its:
            b = base(i["file"]); groups.setdefault(b, []).append(i)
        kept_sec, other_sec = [], []
        for b, lst in groups.items():
            lst.sort(key=lambda i: (i["group"] not in ("Kept", "Passed"), i["file"]))
            first = lst[0]; d = lookup(first["file"])
            name = d["name"] if d else b.replace("_", " ")
            name = re.sub(r"^[A-Za-z0-9-]+ · ", "", name) if d and d.get("theme") == "R4" else name
            imgs = []
            for j, i in enumerate(lst):
                w, h = sizes[i["file"]]
                ok = None; desc = ""
                bn = i["file"].split("/")[-1].rsplit(".", 1)[0]
                if key == "r4" and bn in SC:
                    ok = SC[bn][4] == "PASS"; desc = f"Astra blind score: looks {SC[bn][1]}, realism {SC[bn][2]}, build {SC[bn][3]}. {SC[bn][5] if len(SC[bn]) > 5 else ''}"
                elif i["group"] == "Passed": ok = True
                elif i["group"] == "Not passed": ok = False
                elif d and i["group"] == "Kept" and key != "r4": ok = d.get("passed")
                lab = "Main picture" if j == 0 and i["group"] in ("Kept", "Passed", "Not passed") else ("Other try" if "rejected" in i["file"] else bn)
                imgs.append({**L(i["file"]), "w": w, "h": h, "l": lab, "d": desc, "ok": ok})
            grp = {"id": b if key in ("r4",) else "", "name": name, "rec": b == "L10_v2" or b == "L10", "chips": [], "desc": (d or {}).get("spec", {}).get("description", ""), "images": imgs}
            if b == "L10": grp["chips"] = ["Recommended"]
            (kept_sec if first["group"] in ("Kept", "Passed") else other_sec).append(grp)
        secs = []
        if kept_sec: secs.append({"title": "Designs" if key != "pub" else "Passed", "groups": kept_sec})
        if other_sec: secs.append({"title": "Other attempts (not chosen)" if key != "pub" else "Not passed", "groups": other_sec})
        out.append({"key": key, "title": title.replace(" (all rounds)", ""), "date": date, "note": note, "count": len(its), "sections": secs})
    return out

# ---------- critique ----------
M = {r["no"]: r for r in json.load(open(f"{K}/research/critique/scores_merged.json"))}
LENSES = [["looks", "Looks"], ["Summer", "Summer heat"], ["Moisture", "Monsoon and mop"], ["Dust", "Dust"], ["Upkeep", "Upkeep"],
          ["Tradition", "Tradition"], ["Security/use", "Daily use"], ["Build/cost", "Cost to build"], ["Facade/15 yrs", "Good in 15 years"], ["Regret", "No regrets"]]
def rel_of(n): return M[n]["file"].replace("outputs/", "")
def scores(n):
    r = M[n]; o = {"looks": {"v": r["looks"], "n": 0}}
    for k, _ in LENSES[1:]: o[k] = {"v": r["lens"].get(k, [None])[0], "n": 0}
    return o
def clean(n):
    t = M[n]["lens"].get("Dust", ["", ""])[1]; m = re.search(r"~?(\d+)\s*min", t)
    return f"{m.group(1)} minutes a week" if m else "not estimated"
def entry(n, name, **kw):
    r = M[n]; return {"code": r["id"], "name": name, "overall": round(r["overall"], 2), "scores": scores(n),
                      "imgs": [{"l": "Whole entrance", **L(rel_of(n))}], "img": {"l": "Whole entrance", **L(rel_of(n))}, **kw}

SHORT = [
 (7, "Lakshmi crown, calm door", "Best for you", "Gaja Lakshmi stays grand and high in the crown, and everything below is calm and easy to live with. The best practical score of any design with a god.",
  ["Gaja Lakshmi with peacocks sits high in the crown, away from rain and the mop.", "Smooth jambs and leaf wipe clean in about 10 minutes a week.", "Looks 9.2 and tradition 8: it still reads as a devotional Tirupati home."],
  ["The flush leaf with brass strips can move or open gaps in 45 °C dry wind (summer score 4).", "The long pull on the right gets hot in the afternoon sun.", "The brass lotus on the leaf is small."],
  "Use a framed raised-panel leaf instead of a flush slab, a mortise lever with a short pull, and a 250 to 300 mm brass kalasha or lotus. Frosted lotus glass (G1)."),
 (9, "Tirumala Shankha-Namam-Chakra", "Most devotional", "Tradition 10 of 10: the Tirumala symbols in the correct order over a stable framed leaf.",
  ["The symbols are in the correct order (discus, namam, conch), high up, and match your Tirupati faith.", "The framed three-panel leaf is stable in heat.", "Good on summer (8) and regret (8)."],
  ["Carved lotus jambs run down to the mopped floor.", "The symbols are small from the steps.", "About 16 minutes a week of dusting."],
  "Make the symbols about 1.5 times bigger in brass. Stop the jamb carving 450 mm above the floor and use plain plinth blocks below."),
 (13, "Dasavatara band", "Most balanced", "No critic scored it below 7 on any practical question.",
  ["Calm leaf, compact lever, about 11 minutes a week of cleaning.", "Fluted jambs give depth without dust traps.", "Good in 15 years: 10 of 10."],
  ["The ten avatar niches are small and hard to read from the steps.", "Can feel plain next to the Lakshmi designs."],
  "Use five larger niches, or move the avatars to the top rail of the leaf at eye height and above."),
 (12, "Venugopala and cows", "Best looks", "Looks 9.4, the highest of every design. One big carved peacock feather on the leaf is the focal point.",
  ["The best-looking door of all rounds.", "Krishna with cows is warm and auspicious.", "One bold feather is easy to wipe around."],
  ["The carved crown and jambs collect dust (practical 6.5).", "The feather etched in the side glass disappears behind the bars."],
  "Plain jamb feet, lacquered brass, and plain frosted glass instead of etched."),
 (16, "Lotus throughout", "Best with no god", "Looks 9.2, calm and elegant, with a big brass lotus.",
  ["No god, so no rules about height or respect.", "Timeless and calm.", "Good on summer heat (8)."],
  ["Lotus jambs to the floor collect dust and mop splash.", "Practical 6.4."],
  "Keep the lotus carving in the crown and the upper jambs only."),
 (23, "Two-panel door with brass kalasha", "Lowest upkeep", "First on the regret test. Framed panels handle heat best and cleaning takes about 7 minutes a week.",
  ["Framed panels: the most stable leaf in summer.", "Cheap to build and to re-polish.", "No regrets: 9.5 of 10."],
  ["Understated for a main entrance.", "Two tall panels side by side can read as a pair of doors."],
  "Use three stacked panels instead of two side by side, a larger kalasha, and add the L10 Lakshmi crown if you want a god."),
 (22, "Teak with a small brass Om", "Simplest", "Looks 9.2, wipes clean in about 5 minutes a week, and the Om can be taken off.",
  ["Dust 9 and monsoon 9: the easiest to keep.", "Looks premium and quiet."],
  ["Can feel stark, more like a pooja-room door.", "A flush slab moves in summer (summer 5)."],
  "Use a framed leaf and a shorter pull."),
]
ALSO = [(6, "Lakshmi and swans", "Graceful, looks 9.1. Thin crown and pieced-looking etched glass; use frosted lotus glass."),
        (2, "Lakshmi and Kamadhenu", "Cows and lamps with a brass sun-lotus. The bell-tip pull crowds the keyhole; the stacked jamb pots collect grit."),
        (8, "Lakshmi, cows and tulasi", "A warm cow-and-calf on the leaf; summer 8. The carving collects dust (dust 3)."),
        (1, "Gaja Lakshmi grand procession", "The richest Lakshmi crown, with a brass kalasha. Parrot jambs reach the splash zone and it takes about 24 minutes a week to dust."),
        (33, "Annam Deepam (final round)", "Swans and a lamp high on a calm leaf, pull on the shaded side. Flat frame with no crown."),
        (24, "Single lotus medallion", "A tasteful carved lotus with a smooth lower leaf. The crown is modest; add the L10 crown."),
        (25, "Plain framed slab, slim brass pull", "The most practical of all (8.2) but tradition 1. A good base if you add one crown."),
        (17, "Calm fan crown, plain leaf", "Clean and modern-traditional; tradition 4.")]
AVOID = [(26, "Chettinad PLUS", "Beautiful, but practical 3.2: brass panels and deep carving to the floor mean 30 to 40 minutes a week of dusting, heat on brass, and rain at the right jamb."),
         (27, "Murugan PLUS", "Loved for looks (9.0) but practical 3.8 and regret 1.5. Take only its parts: the peacock crown, the vel and the lotus-bud pull."),
         (3, "Lakshmi garden with green glass", "Green glass flattens the carving, and parrots and peacocks everywhere collect dust (practical 3.6)."),
         (10, "Murugan with stained glass", "Stained glass gets hot, fails at the monsoon seals and cannot be matched locally."),
         (32, "Black and brass", "Black paint and brass in 45 °C sun: summer 2."),
         (36, "Chettinad mansion (round 1)", "Heavy pillars, brass caps in the sun, dust 2."),
         (34, "Gaja Lakshmi classic (round 1)", "Arched top, which you ruled out; deep carving to the floor (monsoon 2).")]

# ---------- parts library (title, file under outputs/, why, con, words for the prompt) ----------
LIB = [
("door", "Top 10 whole doors", "If you build one design as it is. Order: my judgment, weighing looks, the nine practical questions and tradition.", [
 ("D1", "Lakshmi crown, calm door (L10)", "R4/L10_v2.png", "Recommended. Gaja Lakshmi high and grand, everything else calm.", "Make the leaf a framed panel leaf.", None),
 ("D2", "Tirumala Shankha-Namam-Chakra (D01)", "R4/D01_v1.png", "Tradition 10/10 for a Tirupati home.", "Symbols small; jamb carving to the floor.", None),
 ("D3", "Venugopala and cows (D04)", "R4/D04_v1.png", "Best looks of all (9.4).", "Dusty crown and jambs.", None),
 ("D4", "Gaja Lakshmi grand procession (L01)", "R4/L01_v1.png", "The richest Lakshmi crown.", "About 24 minutes a week to dust.", None),
 ("D5", "Lakshmi and Kamadhenu (L02)", "R4/L02_v2.png", "Cows, lamps and a sun-lotus.", "Pull crowds the keyhole.", None),
 ("D6", "Lakshmi, cows and tulasi (L11)", "R4/L11_v1.png", "Warm cow and calf on the leaf.", "Carving collects dust.", None),
 ("D7", "Lotus throughout (N08)", "R4/N08_v1.png", "Best with no god.", "Lotus jambs run to the floor.", None),
 ("D8", "Dasavatara band (D06)", "R4/D06_v1.png", "Most balanced: nothing below 7.", "Avatars too small to read.", None),
 ("D9", "Annam Deepam (final round)", "approved/F_V1_C08.png", "Swans and lamp high on a calm leaf.", "No crown.", None),
 ("D10", "Kalasha and mango-leaf thoranam (N06)", "R4/N06_v1.png", "Festive and auspicious.", "Hanging bells collect dust.", None)]),
("crown", "Top 10 crowns (head panel)", "The crown is high and sheltered: the best place for rich carving. A monthly brush is enough.", [
 ("C1", "Gaja Lakshmi, cows and peacocks (Chettinad frieze close-up)", "R3/Z_CH_frieze_v1.png", "The frieze you loved: Lakshmi, elephants pouring water, cows and peacocks.", "Very deep relief and brass studs add dusting and cost.", "a deep-carved Gaja Lakshmi frieze: Lakshmi seated on a lotus at the centre, an elephant on each side pouring water from a pot, then a cow with calf and a peacock at each end"),
 ("C2", "Gaja Lakshmi procession (L01)", "R4/L01_v1.png", "A full square panel with a clear centre.", "Figures small; carve them deeper and fewer.", "a Gaja Lakshmi procession: Lakshmi on a lotus at the centre, elephants pouring water, cows with calves and peacocks at the ends"),
 ("C3", "Gaja Lakshmi with peacocks (L10)", "R4/L10_v2.png", "Calm, high and readable; pairs with any leaf.", "A little thin; make it 10 to 15% taller.", "a calm Gaja Lakshmi panel: Lakshmi on a lotus with two elephants and a peacock at each end, on a smooth teak ground"),
 ("C4", "Gaja Lakshmi and elephants (round 1 detail)", "approved/V5_MD-01.png", "Crisp carving with lotus scrolls.", "The original top was arched; ask for it square.", "Gaja Lakshmi with two elephants among lotus scrolls"),
 ("C5", "Venugopala and cows (D04)", "R4/D04_v1.png", "Krishna with cows: warm and devotional.", "Enlarge the centre figure.", "Venugopala (Krishna playing the flute) at the centre with cows on both sides"),
 ("C6", "Shankha-Namam-Chakra with elephants (D01)", "R4/D01_v1.png", "Faith-specific and in the correct order.", "Make the symbols 1.5 times bigger.", "the Tirumala emblem in brass: from left to right the discus, the namam and the conch, with an elephant on each side"),
 ("C7", "Murugan peacock fan and rooster niches (zoom)", "R3/Z_MU_frieze_v1.png", "Dramatic dancing peacocks.", "The feather grooves are the dustiest part.", "dancing peacocks with spread tails around a central brass vel, with rooster niches at the ends"),
 ("C8", "Lakshmi, Kamadhenu and lamps (L02)", "R4/L02_v2.png", "Cows and deepams: very auspicious.", "The lamps are tiny.", "Lakshmi seated at the centre, a Kamadhenu cow with suckling calf on each side and carved oil lamps at the ends"),
 ("C9", "Lakshmi with swans on a lotus pond (L07)", "R4/L07_v1.png", "Graceful and calm.", "Thin; needs more depth.", "Lakshmi on a lotus with a pair of swans on a lotus pond"),
 ("C10", "Lotus pond (N08)", "R4/N08_v1.png", "No god, timeless.", "Less grand than the Lakshmi crowns.", "a carved lotus pond with open lotuses and buds")]),
("jamb", "Top 10 frames (side posts)", "The side posts reach the mopped floor and the right side gets rain. Rule: no deep carving in the bottom 450 mm.", [
 ("J1", "Smooth jambs with a fine brass line (L10)", "R4/L10_v2.png", "The easiest to keep clean; suits any crown.", "The brass line must sit flush.", "smooth teak with one thin flush brass line"),
 ("J2", "Straight-fluted jambs (D06)", "R4/D06_v1.png", "Depth without fuss.", "Seal the flutes at the foot.", "straight vertical flutes"),
 ("J3", "Peacock-feather vine jambs (Murugan zoom)", "R3/Z_MU_jamb_v1.png", "Rich and continuous with the crown.", "Dust; stop the vine 450 mm above the floor.", "a carved peacock-feather vine that stops 450 mm above the floor"),
 ("J4", "Parrot creeper with kalasha bases (L01)", "R4/L01_v1.png", "Very traditional rhythm.", "Raise the kalasha bases onto plinths.", "a parrot-and-creeper vine rising from carved kalasha pots set on plain plinth blocks"),
 ("J5", "Plain jambs with carved kalasha bases (M04)", "R4/M04_v1.png", "Simple, with one ornament low down.", "The base is where the mop hits.", "plain teak with a carved kalasha near the base"),
 ("J6", "Lathe-turned half pillars (N07, frame only)", "R4/N07_v1.png", "Hoysala feel; easy on a lathe.", "Ignore this design's two-column leaf.", "lathe-turned half pillars"),
 ("J7", "Chettinad pillar with brass caps (round 1)", "approved/V5_MD-05.png", "Mansion look.", "Heavy; brass heats in sun.", "Chettinad-style pillars with brass caps at the head and foot"),
 ("J8", "Yali bracket at the crown corner (zoom)", "R3/Z_CH_bracket_v1.png", "A guardian accent high and dry.", "Keep it inside the casing width.", "plain posts with a carved yali bracket where each post meets the crown"),
 ("J9", "Flat square casing (S99d)", "R4/S99d_v1.png", "The cheapest and fastest to clean.", "Needs a rich crown above.", "flat square teak casing"),
 ("J10", "Stacked lotus-rosette jambs (L12)", "R4/L12_v1.png", "A jewel-like rhythm.", "Many dust ledges; use above 450 mm only.", "a column of carved lotus rosettes above a plain 450 mm base")]),
("leaf", "Top 10 door leaves (the shutter)", "Pick a framed panel leaf, not a wide flush slab. Keep gods above 1.4 m and the lock rail plain.", [
 ("L1", "Kalasha over a lotus medallion, two lower panels (round 1)", "approved/V4_MD-01.png", "Classic framed leaf with two auspicious motifs.", "Make the arched top panel square.", "a framed teak leaf: a large upper panel with a carved kalasha above a lotus medallion, two plain raised panels below"),
 ("L2", "Square panel for a brass Lakshmi plaque (L05)", "R4/L05_v2.png", "Lakshmi on the door itself.", "Mount the pull lower.", "a framed teak leaf with one square upper panel for the centrepiece and plain raised panels below"),
 ("L3", "One big carved peacock feather (D04)", "R4/D04_v1.png", "A single bold focal point.", "Needs a skilled carver.", "a framed teak leaf with one large diagonal carved peacock feather across the upper panel"),
 ("L4", "Kamadhenu roundel (round 1)", "approved/V4_MD-08.png", "Cow and calf in a roundel, calm below.", "Roundel needs brushing.", "a framed teak leaf with a carved Kamadhenu cow-and-calf roundel in the upper panel and plain panels below"),
 ("L5", "Cow and calf under a tree (L11)", "R4/L11_v1.png", "A warm story panel.", "Calf blends into the trunk.", "a framed teak leaf with a carved cow and calf under a tree in the upper panel"),
 ("L6", "Annapakshi swan panel (round 1)", "approved/V4_MD-11.png", "Elegant, one carved panel.", "Make the top square.", "a framed teak leaf with an Annapakshi swan on a lotus pond carved in the upper panel"),
 ("L7", "Kalasha and lotus relief (round 1)", "approved/V4_MD-07.png", "Very ornate upper half.", "Make the jali solid relief.", "a framed teak leaf with a solid carved kalasha-and-lotus relief in the upper half"),
 ("L8", "Single broad field (D06)", "R4/D06_v1.png", "Takes any centrepiece; easiest to clean.", "Plain on its own.", "a framed teak leaf with one broad raised field"),
 ("L9", "Flush brass kolam inlay (round 3)", "R3/S_S5_v2.png", "Intricate but flat.", "Brass and teak move differently.", "a framed teak leaf with a flush brass kolam inlay in the upper panel"),
 ("L10", "Two raised lotus medallions (round 1)", "approved/V4_MD-09.png", "Balanced and timeless.", "Make sure it reads as one leaf.", "a framed teak leaf with two carved lotus medallions stacked one above the other")]),
("piece", "Top 10 brass centrepieces", "One hero brass piece at eye level or above. Lacquered brass keeps its colour without weekly polishing.", [
 ("P1", "Purna kalasha with mango leaves and coconut (L01)", "R4/L01_v1.png", "The most auspicious and universal.", "Leaves need brushing.", "a 300 mm cast brass purna kalasha with mango leaves and coconut"),
 ("P2", "Brass Lakshmi plaque (L05)", "R4/L05_v2.png", "Lakshmi welcomes every guest.", "Keep it above 1.4 m.", "a cast brass plaque of Lakshmi seated on a lotus, above 1.4 m"),
 ("P3", "Brass vel between peacocks (Murugan zoom)", "R3/Z_MU_vel_v3.png", "One clear Murugan emblem.", "The tip can snag a cloth.", "a brass vel between two small carved peacocks"),
 ("P4", "Sun-lotus medallion (L02)", "R4/L02_v2.png", "A bold round form.", "Large casting.", "a round 350 mm brass sun-lotus medallion"),
 ("P5", "Big cast brass lotus (N08)", "R4/N08_v1.png", "Works with or without a god.", "Dust in the petals.", "a large cast brass open lotus"),
 ("P6", "Hamsa swan pair (L07)", "R4/L07_v1.png", "Graceful and unusual.", "Make it about 300 mm.", "a pair of brass hamsa swans facing each other, about 300 mm"),
 ("P7", "Lion-face ring knocker (zoom)", "R3/Z_CH_knocker_v3.png", "Heritage drama.", "Heavy and noisy.", "a brass lion-face ring knocker"),
 ("P8", "Brass pieces sheet (quote the number)", "R3/SH_brass_v1.png", "Ten foundry-ready pieces.", "Avoid the bells (2).", "the brass piece the owner names from the brass sheet"),
 ("P9", "Flush brass kolam (round 3)", "R3/S_S5_v2.png", "Detail with nothing sticking out.", "Precise routing.", "a flush brass kolam inlay"),
 ("P10", "Small brass Om (S03)", "R4/S03_v1.png", "Simple and devotional.", "More pooja-room than main door.", "a small brass Om")]),
("handle", "Top 10 handles and locks", "Use a mortise lock with a deadbolt, or a digital lock rated for thick doors. Put the pull where it stays in shade.", [
 ("H1", "Lotus-bud brass pull (Murugan zoom)", "R3/Z_MU_pull_v1.png", "Best-looking pull with a good grip.", "Engraving holds grime.", "a long brass pull with lotus-bud ends and a brass mortise lock"),
 ("H2", "Handles sheet: 1 lotus bar, 6 vel, 9 rope twist", "R3/SH_handles_v1.png", "Ten cast options (quote the number).", "Avoid 2 and 7.", "a cast brass lotus bar pull with a mortise lock"),
 ("H3", "Brass mortise lever (LK-1)", "approved/LK_1.png", "One-handed and secure.", "Backplate edge holds grime.", "a brushed brass mortise lever on a long backplate with a key cylinder"),
 ("H4", "Long brass pull with mortise (LK-2)", "approved/LK_2.png", "Grand and easy to grip.", "Needs a separate latch.", "a long brass pull with a separate mortise lock"),
 ("H5", "Brass digital keypad (LK-3)", "approved/LK_3.png", "No keys.", "Batteries; choose a thick-door model.", "a brass-finish digital keypad lock"),
 ("H6", "Matte black digital lock (LK-4)", "approved/LK_4.png", "Stays cooler in sun.", "Black clashes with carving.", "a matte black digital lock"),
 ("H7", "Slim long bar pull (L10)", "R4/L10_v2.png", "Clean; suits any crown.", "Hot on the sunny side.", "a slim long brass bar pull"),
 ("H8", "Engraved lotus D-pull (L05)", "R4/L05_v2.png", "Comfortable grip.", "Mount it away from the plaque.", "an engraved brass lotus D-pull"),
 ("H9", "Chettinad lock plate (zoom)", "R3/Z_CH_lock_v3.png", "Heritage lock plate.", "More to clean.", "an ornate Chettinad brass lock plate with keyhole"),
 ("H10", "Tower bolt, ring and lock (round 1 Kerala)", "approved/V5_MD-06.png", "Traditional Kerala hardware.", "Pair it with a modern lock.", "a brass ring handle, tower bolt and mortise lock")]),
("glass", "Top 8 glass behind the bars", "Laminated toughened glass, sealed with neutral silicone. Put any motif between the bars, not behind them.", [
 ("G1", "Frosted with an etched lotus creeper (G02)", "R4/G02_v1.png", "Gemini's first choice: privacy, cuts glare, about 3 minutes a week.", "The bars hide part of the vine.", "acid-frosted white glass with a clear-etched lotus creeper placed between the bars"),
 ("G2", "Clear fluted (reeded) (G01)", "R4/G01_v1.png", "Bright and cheap to replace.", "Glare and dust in the flutes.", "clear vertically fluted glass"),
 ("G3", "Bronze tint (G04)", "R4/G04_v1.png", "Easiest to wipe; blocks UV.", "Shows silhouettes at night.", "bronze-tinted glass"),
 ("G4", "Frosted kolam (G06)", "R4/G06_v1.png", "Traditional geometry.", "Busy with the bars.", "frosted glass with a clear kolam pattern"),
 ("G5", "Graduated frosted dots (G99e)", "R4/G99e_v1.png", "Privacy at eye height.", "Modern look.", "glass with graduated frosted dots, densest at eye height"),
 ("G6", "Glass sample board (G07)", "R4/G07_v1.png", "Show this to the glass shop.", "Samples are squatter than real panes.", "plain acid-frosted glass"),
 ("G7", "Rods with etched frost (round 1)", "approved/SL_5.png", "Plain and dependable.", "Plain.", "plain etched frosted glass"),
 ("G8", "Side-lights sheet (screen ideas)", "R3/SH_sidelights_v2.png", "Ideas if you ever add a screen.", "Screens add dust.", "plain frosted glass")]),
]
EXTRAS = [("plinth", "J9", "R4/S99d_v1.png", "Plain teak plinth blocks at the foot", "The biggest regret risk was carving that the mop and rain reach. A plain block on the granite fixes it.", "Each side post stands on a plain teak plinth block about 450 mm tall."),
          ("yali", "C1", "R3/Z_CH_bracket_v1.png", "Yali brackets at the top corners", "A guardian accent high and dry, from the Chettinad close-up.", "Small carved yali brackets where the side posts meet the crown."),
          ("studs", "M04", "R4/M04_v1.png", "A few brass studs on the leaf frame", "A Chettinad touch without a full studded door. Keep to the frame rails.", "A few small brass studs on the leaf's frame rails."),
          ("thoranam", "N06", "R4/N06_v1.png", "Carved mango-leaf thoranam under the crown", "Festive and auspicious; carve it, no hanging bells.", "A carved mango-leaf thoranam band just under the crown, with no hanging bells."),
          ("number", "P8", "R3/SH_brass_v1.png", "Brass house-number plate (brass sheet piece 10)", "Small and practical.", "A small brass house-number plate on the left side post at eye height.")]
TEMPLATE = ("Photorealistic straight-on photo of the main entrance of a South Indian home in Tirupati, in soft daylight. ONE single-leaf teak main door in the middle "
            "(never a pair of doors), set in a carved teak frame, with a narrow side-light on each side made of round horizontal bars with glass behind them. "
            "Deep walnut-brown satin teak, aged satin lacquered brass, grey granite wall with black granite bands, two black granite steps.\n"
            "CROWN (square head panel above the door, never arched): {crown}.\nSIDE POSTS: {jamb}.\nDOOR LEAF: {leaf}.\nBRASS CENTREPIECE on the leaf: {piece}.\n"
            "HANDLE AND LOCK: {handle}, near the right edge of the door.\nSIDE-LIGHT GLASS behind the bars: {glass}.\n{extras}"
            "Rich carving only in the crown; keep the bottom 450 mm of the side posts plain. Every carving and brass piece real and buildable by a local carver. No people, no text.")

HYB = [("Lakshmi practical", "My suggestion to try first", ["C3", "J1", "L2", "P1", "H3", "G1"],
        "The recommended L10 door, fixed: Gaja Lakshmi crown, calm brass-lined posts, a framed leaf with one brass kalasha, a mortise lever and frosted lotus glass."),
       ("Lakshmi grand", "More drama, more dusting", ["C1", "J1", "L1", "P1", "H1", "G1"],
        "The Chettinad Gaja Lakshmi frieze you loved, on calm posts and a classic kalasha leaf. About 20 minutes a week of dusting."),
       ("Tirumala", "Most devotional", ["C6", "J2", "L8", "P5", "H3", "G1"],
        "The Shankha-Namam-Chakra crown, enlarged, with fluted posts and a single field holding a brass lotus."),
       ("Murugan, made practical", "Keeps what you liked in Murugan PLUS", ["C7", "J2", "L8", "P3", "H1", "G2"],
        "The peacock crown, the vel and the lotus-bud pull, on calm fluted posts and a plain field."),
       ("Calm premium", "Lowest upkeep with one god", ["C3", "J9", "L9", "P10", "H7", "G1"],
        "Flat casing and a flush brass kolam leaf under a small Gaja Lakshmi crown. About 7 minutes a week.")]

def words_of(code):
    for key, *_ , items in LIB:
        for it in items:
            if it[0] == code: return key, it
    raise KeyError(code)

def make_prompt(codes, extras=()):
    w = {}
    for c in codes:
        key, it = words_of(c); w[key] = it[5]
    ex = "".join(x[5] + " " for x in EXTRAS if x[0] in extras)
    return TEMPLATE.replace("{extras}", ex + ("\n" if ex else "")).format(**w)

def main():
    rels = sorted(set(ALLFILES) | {it[2] for _, _, _, items in LIB for it in items} | {x[2] for x in EXTRAS} | {rel_of(n) for n in M})
    with ProcessPoolExecutor() as ex:
        sizes = dict(ex.map(conv, rels, chunksize=8))
    now = datetime.datetime.now().strftime("%d %b %Y, %H:%M IST")
    site = {"generated": now, "rounds": build_rounds(sizes), "total": len(ALLFILES)}
    open(f"{K}/data.js", "w").write("window.SITE = " + json.dumps(site, ensure_ascii=False) + ";\n")
    lib = {"intro": "The best parts from every round, ranked, so you can design the final door on your phone. Tap a picture to see it large. "
                    "Tap 'Use in my design' on one item in each list; the prompt at the bottom updates. Rule: rich carving in the crown, calm side posts near the floor, "
                    "a framed leaf with one brass piece, frosted glass.",
           "template": TEMPLATE,
           "groups": [{"key": k, "title": t, "note": n, "items": [{"code": c, "title": ti, "why": wy, "con": cn, "im": L(f), "zoom": None,
                                                                      **({"words": wd} if wd else {}), **({"overall": round(M[[x for x in M if M[x]["file"].endswith(f)][0]]["overall"], 2)} if k == "door" and [x for x in M if M[x]["file"].endswith(f)] else {})}
                                                                     for c, ti, f, wy, cn, wd in items]} for k, t, n, items in LIB],
           "extras": [{"key": k, "code": c, "title": t, "why": wy, "words": wd, "im": L(f)} for k, c, f, t, wy, wd in EXTRAS]}
    def part(code, label):
        key, it = words_of(code); return {"part": label, "code": code, "name": it[1], "why": it[3] + " " + it[4], "img": {"l": it[1], **L(it[2])}}
    picks = {
        "status": "Complete: 10 of 10 critics. Five Gemini critics (summer, monsoon, dust, upkeep, tradition) and five Codex critics (daily use, cost, 15-year look, mix ideas, regret). Each question was answered by one critic.",
        "intro": "Ten critics scored 37 of the best doors from every round and 8 glass options, each from one angle. 'Looks' is the earlier blind Astra score. Scores are out of 10; higher is better.",
        "headline": "Judged on summer heat, monsoon, dust, upkeep and daily use, the calm designs win and the richly carved ones lose marks. The Lakshmi crown with a calm door (L10) is the best design with a god: keep Gaja Lakshmi grand and high, and keep everything near the floor plain.",
        "rulings": ["The plain framed slab (S99d) has the highest practical score, but tradition 1. I list it as a base to add a crown to, not as the winner.",
                    "L10 scored 4 for summer only because of its flush leaf with brass strips. That is fixable (use a framed leaf), so I rank it first.",
                    "Murugan PLUS and Chettinad PLUS were your favourites for looks, but they score lowest for living with (3.8 and 3.2). Their best parts are in Top 10s and parts.",
                    "Round 1 designs had no blind looks score, so their average uses the practical questions only."],
        "limits": ["The pictures are computer drawings. They cannot show how real teak moves; ask the carpenter how each panel is allowed to swell and shrink.",
                   "Climate assumed: Tirupati, very hot dry summers (45 °C), a humid monsoon, the right side open to rain.",
                   "Sizes come from the drawings and the site measurements, never from a picture.",
                   "Brass and glass prices change; get two quotes."],
        "lenses": LENSES, "updated": now,
        "shortlist": [entry(n, nm, role=ro, verdict=v, pros=p, cons=c, change=ch, clean=clean(n), desc=M[n]["name"]) for n, nm, ro, v, p, c, ch in SHORT],
        "also": [entry(n, nm, why=w) for n, nm, w in ALSO],
        "avoid": [entry(n, nm, why=w) for n, nm, w in AVOID],
        "parts": [part("C1", "Crown, rich"), part("C3", "Crown, calm"), part("J1", "Side posts"), part("L1", "Door leaf"), part("P1", "Brass centrepiece"), part("H1", "Pull"), part("H3", "Lock"), part("G1", "Glass")],
        "hybrids": [{"name": nm, "tag": tg, "from": cs, "what": wh, "prompt": make_prompt(cs, ("plinth",))} for nm, tg, cs, wh in HYB],
        "table": [entry(n, M[n]["name"]) for n in sorted(M, key=lambda n: -M[n]["overall"])],
        "library": lib}
    open(f"{K}/picks.js", "w").write("window.PICKS = " + json.dumps(picks, ensure_ascii=False) + ";\n")
    print("images", len(rels), "rounds", [(r["key"], r["count"]) for r in site["rounds"]])

if __name__ == "__main__":
    main()
