"""Shortlist + numbered contact sheets for the multi-model critique (thumbnails only)."""
import json, os, csv
from PIL import Image, ImageDraw, ImageFont
K = os.path.join(os.path.dirname(__file__), "..")
sc = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(f"{K}/research/round4/scores.tsv")}
names = {}
for line in open(f"{K}/research/round4/CONCEPTS.md"):
    c = [x.strip() for x in line.split("|")]
    if len(c) > 8 and len(c[1]) == 3: names[c[1]] = (c[3], c[4], c[5], c[6], c[7])
bonus = {"L99a": "Lakshmi, elephants, kalasha", "N99c": "Calm fan-crown casing, plain leaf, reeded glass", "S99d": "Plain framed teak slab, slim brass pull", "G99e": "Graduated sandblasted dot glass"}
rows = []
def r4(i, note=""):
    f = [k for k in sc if k.startswith(i + "_")][0]; s = sc[f]
    n = names.get(i)
    desc = f"{n[0]}. Crown/casing: {n[1]}. Leaf: {n[2]}. Handle: {n[3]}. Glass: {n[4]}" if n else bonus[i]
    rows.append(dict(id=f"R4-{i}", file=f"outputs/R4/{f}.png", round="R4", name=(n[0] if n else bonus[i]), desc=desc, astra=f"{s[1]}/{s[2]}/{s[3]} {'PASS' if s[4]=='PASS' else 'NOT PASSED'}{note}"))
for i in "L01 L02 L03 L05 L06 L07 L10 L11 D01 D02 D03 D04 D06 N01 N06 N08 N99c M01 M04 M06 S01 S03 S04 S08 S99d".split(): r4(i)
G = json.loads(open(f"{K}/outputs/gallery-data.js").read().split("window.GALLERY = ",1)[1].rstrip().rstrip(";"))
byid = {d["id"]: d for d in G["designs"]}
for gid in ["R3-A", "R3-B", "R3-S5", "R3-S6", "R3-S4", "R3-S2", "R3-S8", "F3-C08-1", "MD-01", "MD-04", "MD-05", "MD-11"]:
    d = byid[gid]; s = d.get("scores") or {}
    a = "/".join(str(v) for v in s.values()) if s else "passed (round 1 system)"
    rows.append(dict(id=gid, file="outputs/" + d["file"], round=d["theme"], name=d["name"], desc=(d.get("spec") or {}).get("description", "")[:300], astra=a + (" PASS" if d.get("passed") else "")))
glass = []
for i in "G01 G02 G04 G06 G99e G03 G05".split():
    f = [k for k in sc if k.startswith(i + "_")][0]; s = sc[f]
    glass.append(dict(id=f"R4-{i}", file=f"outputs/R4/{f}.png", round="R4", name=(names[i][0] if i in names else bonus[i]), desc=(names[i][4] if i in names else bonus[i]), astra=f"{s[1]}/{s[2]}/{s[3]} {'PASS' if s[4]=='PASS' else 'NOT PASSED'}; {s[5]}"))
glass.append(dict(id="R4-G07", file="outputs/R4/G07_v1.png", round="R4", name="Ten-glass sample board", desc="1 clear reeded, 2 frosted+etched lotus, 3 stained lotus in brass came, 4 bronze tint, 5 green back-painted gold feather, 6 frosted kolam, 7 amber cathedral, 8 clear+brass mesh, 9 frosted mango leaves, 10 smoked+etched bells", astra="8.8/9.0/9.1 PASS"))
out = f"{K}/research/critique"
for n, r in enumerate(rows, 1): r["no"] = n
for n, r in enumerate(glass, 1): r["no"] = f"G{n}"
with open(f"{out}/CANDIDATES.md", "w") as fh:
    fh.write("# Critique shortlist\n\nDoors #1–#%d (one image each); glass G1–G%d. Astra scores are looks/realism/build from earlier blind reviews.\n\n| # | ID | File | Name | Description | Earlier Astra |\n|---|---|---|---|---|---|\n" % (len(rows), len(glass)))
    for r in rows + glass: fh.write(f"| {r['no']} | {r['id']} | {r['file']} | {r['name']} | {r['desc']} | {r['astra']} |\n")
json.dump(rows + glass, open(f"{out}/candidates.json", "w"), indent=1)
def sheet(items, path, cols=4, W=560):
    ims = []
    for r in items:
        im = Image.open(f"{K}/{r['file']}").convert("RGB"); im.thumbnail((W, int(W * 1.6))); ims.append((r, im))
    H = max(i.height for _, i in ims) + 44; rows_ = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * W, rows_ * H), "white"); d = ImageDraw.Draw(S)
    try: font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 26)
    except Exception: font = None
    for k, (r, i) in enumerate(ims):
        x = (k % cols) * W; y = (k // cols) * H; S.paste(i, (x, y + 44)); d.text((x + 8, y + 8), f"#{r['no']}  {r['id']}  {r['name'][:28]}", fill="black", font=font)
    S.save(path, quality=85)
for k in range(0, len(rows), 8): sheet(rows[k:k+8], f"{out}/sheet_doors_{k//8+1}.jpg")
sheet(glass, f"{out}/sheet_glass.jpg")
print(len(rows), "doors,", len(glass), "glass;", sorted(os.listdir(out)))
