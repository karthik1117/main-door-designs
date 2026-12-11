"""Adds round 4 cards to outputs/gallery-data.js from research/round4/scores.tsv (data only)."""
import json, re, os
K = os.path.join(os.path.dirname(__file__), "..")
src = open(f"{K}/outputs/gallery-data.js").read()
head, body = src.split("window.GALLERY = ", 1)
G = json.loads(body.rstrip().rstrip(";"))
G["designs"] = [d for d in G["designs"] if d.get("theme") != "R4"]
names = {}
for line in open(f"{K}/research/round4/CONCEPTS.md"):
    c = [x.strip() for x in line.split("|")]
    if len(c) > 8 and re.match(r"^[LDNSMG]\d\d$", c[1]):
        names[c[1]] = (c[2], c[3], c[5], c[7])
bonus = {"L99a": "Helper bonus: Lakshmi, elephants, kalasha, swan glass", "N99c": "Helper bonus: calm fan-crown casing", "S99d": "Helper bonus: plain framed slab", "G99e": "Helper bonus glass: graduated sandblasted dots"}
new = []
for line in open(f"{K}/research/round4/scores.tsv"):
    f, lo, re_, bu, lab, flaw = line.rstrip("\n").split("\t")
    i = f.split("_")[0]
    fam, nm, leaf, glass = names.get(i, ("Helper bonus", bonus.get(i, i), "", ""))
    new.append({"id": f"R4-{i}", "theme": "R4", "name": f"{i} · {nm}", "file": f"R4/{f}.png", "passed": lab == "PASS",
        "overall": None, "recommended": False, "badges": [], "views": [], "variants": [],
        "spec": {"description": f"{fam}. Leaf: {leaf}. Side-light glass: {glass}".strip(), "materials": [], "climate": ""},
        "scores": {"wow": float(lo), "realism": float(re_), "build": float(bu)},
        "review1": {"Lead check": "logs/review_log.md (R4 sections)"},
        "review2": {"Astra label": "PASS" if lab == "PASS" else "NOT PASSED", "Visible flaw": flaw},
        "original": "../outputs/R2_CLEAN-4_v3.png"})
new.sort(key=lambda d: (not d["passed"], -(d["scores"]["wow"] + d["scores"]["realism"] + d["scores"]["build"])))
G["designs"] = new + G["designs"]
G["generated"] = "2026-12-11 · ROUND 4 first (outputs/R4: 49 concepts + helper bonuses + glass), then round 3, round 2, final round, November"
open(f"{K}/outputs/gallery-data.js", "w").write(head + "window.GALLERY = " + json.dumps(G, indent=2) + ";\n")
print(len(new), "R4 cards;", sum(d["passed"] for d in new), "passed")
