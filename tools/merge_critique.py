"""Merges critic score tables into research/critique/scores_merged.json (data only)."""
import re, json, glob, os
K = os.path.join(os.path.dirname(__file__), "..")
C = json.load(open(f"{K}/research/critique/candidates.json"))
doors = [c for c in C if isinstance(c["no"], int)]
lens_names = {"A": "Summer", "B": "Moisture", "C": "Dust", "D": "Upkeep", "F": "Tradition", "E": "Security/use", "G": "Build/cost", "H": "Facade/15 yrs", "J": "Regret"}
S = {}
for f in sorted(glob.glob(f"{K}/research/critique/*_[A-J]_*.md")):
    L = re.search(r"_([A-J])_", os.path.basename(f)).group(1)
    if L not in lens_names: continue
    for line in open(f):
        m = re.match(r"\|\s*#?(\d+)\s*\|\s*([^|]+?)\s*\|\s*(\d+(?:\.\d+)?)\s*\|\s*([^|]*)\|", line)
        if m and 1 <= int(m.group(1)) <= len(doors):
            S.setdefault(int(m.group(1)), {})[L] = (float(m.group(3)), m.group(4).strip())
out = []
for d in doors:
    s = S.get(d["no"], {})
    looks = float(d["astra"].split("/")[0]) if re.match(r"^\d", d["astra"]) else None
    prac = [v[0] for k, v in s.items()]
    avg = round(sum(prac) / len(prac), 2) if prac else None
    out.append(dict(no=d["no"], id=d["id"], name=d["name"], file=d["file"], looks=looks, lens={lens_names[k]: v for k, v in s.items()}, practical=avg,
                    overall=round(0.5 * avg + 0.5 * looks, 2) if (avg and looks) else avg))
json.dump(out, open(f"{K}/research/critique/scores_merged.json", "w"), indent=1)
for r in sorted(out, key=lambda r: -(r["overall"] or 0)):
    print(f'#{r["no"]:>2} {r["id"]:<10} looks {r["looks"]}  practical {r["practical"]}  overall {r["overall"]}  lenses {len(r["lens"])}  {r["name"][:40]}')
