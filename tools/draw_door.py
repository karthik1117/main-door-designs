"""Dimensioned front elevations of the main entrance (single door + 2 side-lights)
for each granite option. Optionally pass ranked systems, e.g. MD-01 MD-02 MD-05.
Red = TBC estimate (measure before cutting), blue = proposed design size.
"""
import argparse
import json
import os
from dataclasses import dataclass
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, Arc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "measurements.json")))
OUT = os.path.join(ROOT, "drawings"); os.makedirs(OUT, exist_ok=True)
v = lambda k: M[k]["value"]
tbc = lambda k: M[k]["status"] == "TBC"
RED = "#c62828"
TEAK, TEAKL, GRAN, WALL, BRASS, ROD = "#9a5a2a", "#c98d55", "#1c1c1c", "#d9d9d6", "#c9a03c", "#444"

def fmt(x):
    ft, i = divmod(round(x * 2) / 2, 12)
    i = int(i) if float(i).is_integer() else i
    return f"{int(ft)}'-{i}\"" if ft else f'{i}"'

def lab(k, val=None):
    suffix = {"TBC": " TBC", "OWNER": " approx. (owner)"}.get(M[k]["status"], "")
    return fmt(v(k) if val is None else val) + suffix

def dim(ax, x1, y1, x2, y2, text, off, red=False, vert=False):
    c = RED if red else "#1d3d6b"
    if vert:
        x = x1 + off
        ax.annotate("", (x, y1), (x, y2), arrowprops=dict(arrowstyle="<->", color=c, lw=0.9))
        ax.text(x + (1 if off > 0 else -1), (y1 + y2) / 2, text, color=c, fontsize=7, rotation=90,
                va="center", ha="left" if off > 0 else "right")
    else:
        y = y1 + off
        ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<->", color=c, lw=0.9))
        ax.text((x1 + x2) / 2, y + (1 if off > 0 else -1), text, color=c, fontsize=7, ha="center",
                va="bottom" if off > 0 else "top")

@dataclass(frozen=True)
class DoorSystem:
    name: str
    granite: str
    profile: str
    crown: str
    casing: tuple
    layout: str
    panels: tuple
    side_light: str
    hardware: str
    fittings: str


SYSTEMS = {
    "MD-01": DoorSystem("Gaja Lakshmi classic", "G1", "arch",
        "Gaja Lakshmi on a lotus, twin elephants to either side",
        ("Elephant-head capitals; lotus rosettes and creepers",), "raised",
        ("Kalasam and mango leaves", "Lotus medallion", "Plain lower panel"),
        "Horizontal rods, brass caps", "Brass mortise lever", "lever"),
    "MD-02": DoorSystem("Tirumala", "G2", "tiered",
        "Discus LEFT | Namam CENTER | Conch RIGHT. Garuda and Hanuman facing inward.",
        ("High panels: Rama left, Krishna right", "Lotus creepers below"), "studs",
        ("Venkateswara-namam lotus", "Brass kumizh studs"),
        "Black iron lotus grille", "Long brass pull + mortise", "pull"),
    "MD-03": DoorSystem("Vinayakar guardian", "G0", "frieze",
        "Vinayakar; carved mango leaves and small brass bells",
        ("Creepers above kalasam base panels",), "raised",
        ("Om inside a lotus", "Plain raised panel", "Plain lower panel"),
        "Vertical iron rods", "Brass lever + kadi", "lever"),
    "MD-04": DoorSystem("Peacock court", "G1", "scalloped",
        "Two peacocks facing a central vel and small rooster flag",
        ("Feather and creeper relief",), "raised",
        ("Peacock-feather fan", "Plain middle panel", "Plain lower panel"),
        "Antique-brass peacock grille", "Brass smart lock", "smart"),
    "MD-05": DoorSystem("Chettinad mansion", "G2", "cornice",
        "Heavy cornice; lotus-bud frieze and central brass lotus",
        ("Brass caps above thick teak and lotus capitals",), "grid",
        ("Brass stud grid", "Brass lotus boss"),
        "Rods with etched frosted glass", "Brass ring pull + mortise", "ring"),
    "MD-06": DoorSystem("Kerala tharavadu", "G0", "slope",
        "Low sloping cornice with hanging brass bells",
        ("Bold plain teak; brass-sheathed edges and knobs",), "planks",
        ("Plain vertical planks", "Brass bead bands and lotus boss"),
        "Turned wood bars over security rods", "Brass bolt latch + mortise", "lever"),
    "MD-07": DoorSystem("Ashta Lakshmi", "G4", "frieze",
        "Standing Lakshmi on a lotus; eight lotus medallions",
        ("Two high Lakshmi panels on each pillar",), "lattice",
        ("Solid carved lotus lattice", "Kalasam", "Plain lower panel"),
        "Horizontal rods and frosted glass", "Brass mortise lever", "lever"),
    "MD-08": DoorSystem("Kamadhenu village", "G6", "arch",
        "Kamadhenu and calf under the kalpavriksha",
        ("Cow relief above lotus pond base panels",), "raised",
        ("Cow-and-calf medallion", "Plain middle panel", "Plain lower panel"),
        "Vertical rods, brass collars", "Wood and brass pull", "pull"),
    "MD-09": DoorSystem("Vijayanagara yali", "G2", "bracket",
        "Central lotus and outward-facing yali heads",
        ("Yali brackets above lotus base panels",), "raised",
        ("Lotus medallion", "Frame-and-panel", "Lotus medallion"),
        "Black iron lattice", "Brass lever", "lever"),
    "MD-10": DoorSystem("Modern teak and granite", "G3", "flat",
        "Brass inlay: Discus LEFT | Namam CENTER | Conch RIGHT",
        ("Slim, vertically fluted teak",), "grooves",
        ("Vertical grooves", "Thin brass inlay lines"),
        "Vertical rods and frosted glass", "Black smart lock", "smart_black"),
    "MD-11": DoorSystem("Annapakshi lotus pond", "G1", "frieze",
        "Two annapakshi swans facing a lotus",
        ("Light lotus stem and swan carving",), "raised",
        ("Lotus pond relief", "Plain middle panel", "Plain lower panel"),
        "Brass-finish creeper grille", "Brass lever", "lever"),
    "MD-12": DoorSystem("Thoranam festival", "G5", "scalloped",
        "Mango-leaf thoranam, kalasam and central Kirtimukha; gold highlights",
        ("Medium carving with bell panels",), "lattice",
        ("Solid carved diamond lattice", "Plain middle panel", "Plain lower panel"),
        "Rods and painted floral glass", "Brass mortise lever + kadi", "lever"),
}

# Relative heights along each cap from left to right. The horizontal span
# always ends inside the casing and at or before the right wall end.
CROWN_PROFILES = {
    "arch": ((0, 0), (.12, .38), (.32, .86), (.5, 1), (.68, .86), (.88, .38), (1, 0)),
    "tiered": ((0, .08), (.13, .08), (.13, .32), (.25, .32), (.25, .56), (.37, .56),
               (.37, .8), (.43, .8), (.43, 1), (.57, 1), (.57, .8), (.63, .8),
               (.63, .56), (.75, .56), (.75, .32), (.87, .32), (.87, .08), (1, .08)),
    "frieze": ((0, .42), (.08, .42), (.08, 1), (.92, 1), (.92, .42), (1, .42)),
    "scalloped": ((0, .08), (.12, .42), (.22, .68), (.32, .52), (.42, .86),
                  (.5, 1), (.58, .86), (.68, .52), (.78, .68), (.88, .42), (1, .08)),
    "cornice": ((0, .78), (.06, .78), (.06, 1), (.94, 1), (.94, .78), (1, .78)),
    "slope": ((0, .12), (.08, .12), (.27, 1), (.73, 1), (.92, .12), (1, .12)),
    "bracket": ((0, .86), (.18, .86), (.25, .49), (.38, .49), (.5, 1),
                (.62, .49), (.75, .49), (.82, .86), (1, .86)),
    "flat": ((0, 1), (1, 1)),
}
CROWN_HEIGHT_SCALE = {
    "arch": 1, "tiered": 1, "frieze": .46, "scalloped": .88,
    "cornice": .68, "slope": .53, "bracket": .78, "flat": 0,
}


def draw_side_light(ax, x, y, width, height, style):
    ax.add_patch(Rectangle((x, y), width, height, fc="#bcd3dc", ec="k", lw=.6, zorder=4))
    vertical = any(word in style.lower() for word in ("vertical", "turned", "grille", "lattice"))
    if vertical:
        for column in range(1, 6):
            xx = x + column * width / 6
            ax.plot([xx, xx], [y, y + height], color=ROD, lw=.8, zorder=5)
    else:
        for row in range(1, 18):
            yy = y + row * height / 18
            ax.plot([x, x + width], [yy, yy], color=ROD, lw=.9, zorder=5)
    if "grille" in style or "lattice" in style:
        for row in range(1, 6):
            yy = y + row * height / 6
            ax.plot([x + 1, x + width / 2, x + width - 1, x + width / 2, x + 1],
                    [yy, yy + 3, yy, yy - 3, yy], color=ROD, lw=.7, zorder=5)


def draw_leaf_panels(ax, x, y, width, height, system):
    layout = system.layout if system else "raised"
    names = system.panels if system else ("High carved panel", "Plain middle panel", "No deity below")
    inner_x, inner_w = x + 2.2, width - 8.5  # solid lock stile at right in this elevation
    if layout in ("grooves", "planks"):
        for index in range(1, 8):
            px = inner_x + index * inner_w / 8
            line_color = BRASS if layout == "grooves" and index in (2, 6) else TEAK
            ax.plot([px, px], [y + 4, y + height - 4], color=line_color, lw=.75, zorder=5)
        if layout == "planks":
            for level in (.28, .72):
                yy = y + height * level
                ax.plot([inner_x, inner_x + inner_w], [yy, yy], color=BRASS, lw=1.4, zorder=5)
            ax.add_patch(Circle((inner_x + inner_w / 2, y + .56 * height), 2, fc=BRASS, zorder=6))
        return
    if layout == "grid":
        panel_height = (height - 8) / 6
        for row in range(6):
            for col in range(3):
                px = inner_x + col * inner_w / 3
                py = y + 4 + row * panel_height
                ax.add_patch(Rectangle((px, py), inner_w / 3, panel_height, fill=False,
                                       ec=TEAK, lw=.6, zorder=5))
                ax.add_patch(Circle((px + inner_w / 6, py + panel_height / 2), .65,
                                    fc=BRASS, ec=TEAK, lw=.4, zorder=6))
        ax.add_patch(Circle((inner_x + inner_w / 2, y + .56 * height), 2, fc=BRASS, zorder=6))
        return

    label_lines = [(.67, .26, names[0]), (.36, .23, names[1])]
    if len(names) > 2:
        label_lines.append((.07, .22, names[2]))
    for low, fraction, label in label_lines:
        py, ph = y + height * low, height * fraction
        ax.add_patch(Rectangle((inner_x, py), inner_w, ph, fc=TEAKL, ec=TEAK, lw=.8, zorder=5))
        if layout == "lattice" and low > .6:
            for a in range(1, 4):
                for b in range(1, 4):
                    px, cy = inner_x + a * inner_w / 4, py + b * ph / 4
                    ax.plot([px - 1.6, px, px + 1.6, px, px - 1.6],
                            [cy, cy + 1.6, cy, cy - 1.6, cy], color=TEAK, lw=.65, zorder=6)
        elif layout == "studs" and low < .6:
            for a in range(1, 5):
                for b in range(1, 4):
                    ax.add_patch(Circle((inner_x + a * inner_w / 5, py + b * ph / 4),
                                        .55, fc=BRASS, zorder=6))
        else:
            ax.text(inner_x + inner_w / 2, py + ph / 2, label.replace(" ", "\n", 1),
                    ha="center", va="center", fontsize=5.4, zorder=6)


def draw_lock(ax, x, height, kind):
    color = "#242424" if kind == "smart_black" else BRASS
    if kind == "ring":
        ax.add_patch(Circle((x, height + 1), 1.3, fill=False, edgecolor=color, lw=1.4, zorder=6))
    else:
        plate_height = {"pull": 10, "smart": 8, "smart_black": 8, "lever": 5}[kind]
        ax.add_patch(Rectangle((x - .6, height - plate_height / 2), 1.2, plate_height,
                               fc=color, ec="k", lw=.5, zorder=6))
        if kind == "lever":
            ax.plot([x - 2.2, x], [height, height], color=color, lw=2, zorder=6)
    ax.plot([x, x], [height, height], marker=".", color="black", markersize=2, zorder=7)


def unit(ax, x0, y0, system):
    width, height = v("unit_w"), v("unit_h")
    side, member, padi = v("sidelight_w"), v("frame_member"), v("threshold_h")
    ax.add_patch(Rectangle((x0, y0), width, height, fc=TEAK, ec="k", lw=1, zorder=3))
    for x in (x0 + member, x0 + width - member - side):
        draw_side_light(ax, x, y0 + member, side, height - 2 * member,
                        system.side_light if system else "Horizontal rods")
    dx, dwid = x0 + 2 * member + side, width - 2 * (2 * member + side)
    leaf_y, leaf_h = y0 + padi, height - member - padi
    ax.add_patch(Rectangle((dx, leaf_y), dwid, leaf_h, fc=TEAKL, ec="k", lw=.9, zorder=4))
    ax.add_patch(Rectangle((dx, y0), dwid, padi, fc=GRAN, ec="k", lw=.6, zorder=5))
    draw_leaf_panels(ax, dx, leaf_y, dwid, leaf_h, system)
    draw_lock(ax, dx + dwid - 3.3, v("handle_h"), system.fittings if system else "lever")
    return dx, dwid


def casing_and_crown(ax, x0, y0, right_return, system):
    width, height = v("unit_w"), v("unit_h")
    casing, head = v("casing_w"), v("casing_head_h")
    right_casing = min(casing, right_return)
    left, right = x0 - casing, x0 + width + right_casing
    for pillar_x, pillar_width in ((left, casing), (x0 + width, right_casing)):
        if pillar_width <= 0:
            continue
        ax.add_patch(Rectangle((pillar_x, y0), pillar_width, height + head,
                               fc=TEAK, ec="k", lw=.8, zorder=2))
        if system:
            margin = min(.55, pillar_width / 5)
            if system.layout == "grooves":
                for i in range(1, 4):
                    xx = pillar_x + i * pillar_width / 4
                    ax.plot([xx, xx], [y0 + 2, y0 + height - 1], color=TEAKL, lw=.7, zorder=2.2)
            else:
                bands = ((.58, .16), (.78, .16)) if system.name == "Ashta Lakshmi" else ((.73, .20),)
                for low, high in bands + ((.06, .12),):
                    ax.add_patch(Rectangle((pillar_x + margin, y0 + height * low),
                                          pillar_width - 2 * margin, height * high,
                                          fill=False, ec=TEAKL, lw=.8, zorder=2.2))
    head_y = y0 + height
    ax.add_patch(Rectangle((left, head_y), right - left, head, fc=TEAK, ec="k", lw=.8, zorder=2))
    top = head_y + head
    profile = system.profile if system else "arch"
    crown_h = v("crown_h") * CROWN_HEIGHT_SCALE[profile]
    if crown_h > 0:
        points = [(left, top)] + [(left + (right - left) * x, top + crown_h * y)
                                  for x, y in CROWN_PROFILES[profile]] + [(right, top)]
        ax.add_patch(Polygon(points, fc=TEAKL, ec=TEAK, lw=.8, zorder=2.2))
    if system and system.name in ("Tirumala", "Modern teak and granite"):
        center_y = top + crown_h * .52 if crown_h else head_y + head / 2
        for i, symbol in enumerate(("Discus", "Namam", "Conch"), start=-1):
            ax.text(x0 + width / 2 + i * 12, center_y, symbol, fontsize=5.5, color=BRASS,
                    ha="center", va="center", fontweight="bold", zorder=3)
    elif system and system.name == "Ashta Lakshmi":
        ax.text(x0 + width / 2, top + crown_h * .52, "Lakshmi", fontsize=5.5,
                ha="center", va="center", zorder=3)
        for step in (-24, -19, -14, -9, 9, 14, 19, 24):
            ax.add_patch(Circle((x0 + width / 2 + step, top + crown_h * .51), 1.15,
                                fill=False, ec=TEAK, lw=.55, zorder=3))
    elif crown_h > 0:
        ax.add_patch(Circle((x0 + width / 2, top + crown_h * .5), min(3, crown_h / 3),
                            fc=BRASS, ec="k", lw=.5, zorder=3))
    if system and system.profile == "slope":
        for i in range(1, 12):
            xx = left + i * (right - left) / 12
            ax.add_patch(Circle((xx, head_y + .32 * head), .6, fc=BRASS, zorder=3))
    return right_casing, top + crown_h


def granite(ax, g, x0, y0, cwr):
    W, H, cw, ch, C = v("unit_w"), v("unit_h"), v("casing_w"), v("casing_head_h"), v("ceiling_h")
    rr = v("right_return")
    left, right = x0 - cw, x0 + W + cwr
    wall_end = x0 + W + rr
    # Stone beyond the right corner belongs to the return face, outside this elevation.
    # Keep both the front stone and its dimensions inside the wall line.
    if g == "G1":
        w = v("granite_g1_w")
        ax.add_patch(Rectangle((left - w, y0), w, H + ch + w, fc=GRAN, zorder=1))
        ax.add_patch(Rectangle((left - w, y0 + H + ch), min(right + w, wall_end) - (left - w), w, fc=GRAN, zorder=1))
    elif g == "G2":
        ax.add_patch(Rectangle((left - 7.5, y0), 7.5, H + ch + 6, fc=GRAN, zorder=1))
        ax.add_patch(Rectangle((left - 8.5, y0), 9.5, 10, fc="#333", zorder=1))
        ax.add_patch(Rectangle((left - 9, y0 + H + ch), wall_end - (left - 9), 6, fc=GRAN, zorder=1))
    elif g == "G3":
        ax.add_patch(Rectangle((left - 18, y0 - v("sill_h")), wall_end - (left - 18), C, fc=GRAN, alpha=0.85, zorder=1))
    elif g == "G4":
        ax.add_patch(Rectangle((left - 12, y0 - v("sill_h")), 12, C - 8, fc=GRAN, zorder=1))
        ax.add_patch(Rectangle((left - 12, y0 - v("sill_h") + C - 14), wall_end - (left - 12), 6, fc=GRAN, zorder=1))
    elif g == "G5":
        ax.add_patch(Rectangle((left - 8, y0), 8, H + ch, fc=GRAN, zorder=1))
    elif g == "G6":
        ax.add_patch(Rectangle((left - 30, y0 - v("sill_h")), wall_end - (left - 30), C, fc="#8d8d8a", zorder=0.5))
        for k in range(1, 12):
            yy = y0 - v("sill_h") + k * C / 12
            ax.plot([left - 30, wall_end], [yy, yy], color="#6d6d6a", lw=0.8, zorder=0.6)
        w = v("granite_g1_w")
        ax.add_patch(Rectangle((left - w, y0), w, H + ch + w, fc=GRAN, zorder=.8))
        ax.add_patch(Rectangle((left - w, y0 + H + ch), min(right + w, wall_end) - (left - w),
                               w, fc=GRAN, zorder=.8))
    if g != "G0":
        wording = "Stone wraps\nonto side face" if g == "G3" else "Optional stone\non side face only"
        ax.annotate(wording, (wall_end, y0 + 6), (wall_end + 3, y0 + 10),
                    arrowprops={"arrowstyle": "-", "color": GRAN, "lw": .65}, fontsize=6)

DESC = {"G0": "no granite - carved casing on the plaster", "G1": "slim 4 in black granite frame",
        "G2": "stepped black architrave + head cap + plinth blocks", "G3": "full black granite feature panel (wraps the wall end)",
        "G4": "black granite pilasters + top band", "G5": "black granite at the sides, carved crown above",
        "G6": "grooved grey stone field + black frame"}

def elevation(g, code=None):
    system = SYSTEMS[code] if code else None
    W, H, C, sh, rr = (v(k) for k in ("unit_w", "unit_h", "ceiling_h", "sill_h", "right_return"))
    fig, ax = plt.subplots(figsize=(9.5, 10))
    x0, y0 = 0, sh
    wall_end = W + rr
    ax.add_patch(Rectangle((-60, 0), 60 + wall_end, C, fc=WALL, ec="none", zorder=0))
    ax.plot([-60, wall_end + 30], [0, 0], color="k", lw=1.2)
    ax.plot([-60, wall_end], [C, C], color="k", lw=1.2, ls="--")
    ax.text(-58, C + 1.5, "Verandah ceiling", fontsize=7)
    beam = sh + H + v("casing_head_h") + 2  # schematic until the owner measures
    ax.add_patch(Rectangle((wall_end, beam), 23, C - beam, fc="#9a9a96", ec="k", lw=.8, zorder=.4))
    ax.text(wall_end + 11.5, beam + 5, "Concrete beam", fontsize=7, ha="center")
    ax.annotate("Beam underside TBC", (wall_end + 9, beam), (wall_end + 1.5, beam - 5),
                arrowprops={"arrowstyle": "-", "color": RED, "lw": .7}, color=RED, fontsize=6)
    ax.plot([wall_end, wall_end], [0, C], color="k", lw=2)
    ax.text(wall_end + 2, C / 2, "Wall end\nopen side", fontsize=7, va="center")
    ax.add_patch(Rectangle((-60, 0), 60 + wall_end, 6, fc=GRAN, zorder=.7))
    cwr, crown_top = casing_and_crown(ax, x0, y0, rr, system)
    granite(ax, g, x0, y0, cwr)
    dx, dwid = unit(ax, x0, y0, system)

    dim(ax, x0, y0, W, y0, "Unit " + lab("unit_w"), -14,
        red=M["unit_w"]["status"] in ("OWNER", "TBC"))
    width_text = "Nominal single opening " + fmt(dwid)
    if any(tbc(key) for key in ("door_w", "sidelight_w", "unit_w", "frame_member")) or M["unit_w"]["status"] == "OWNER":
        width_text += " TBC"
    else:
        width_text = "Single opening " + lab("door_w")
    dim(ax, dx, y0, dx + dwid, y0, width_text, -7, red="TBC" in width_text)
    dim(ax, v("frame_member"), y0, v("frame_member") + v("sidelight_w"), y0,
        lab("sidelight_w") + " each", -2, red=tbc("sidelight_w"))
    dim(ax, wall_end, 0, wall_end, C, "Finished floor to ceiling " + lab("ceiling_h"),
        29, red=tbc("ceiling_h"), vert=True)
    dim(ax, -58, y0, -58, y0 + H, "Unit " + lab("unit_h"), -5, red=tbc("unit_h"), vert=True)
    dim(ax, -49, 0, -49, sh, "Sill " + lab("sill_h"), -2, red=tbc("sill_h"), vert=True)
    if crown_top > y0 + H + v("casing_head_h"):
        dim(ax, -58, y0 + H + v("casing_head_h"), -58, crown_top,
            "Crown " + fmt(crown_top - y0 - H - v("casing_head_h")), -5, vert=True)
    return_label = "To wall end " + lab("right_return")
    return_color = RED if tbc("right_return") else "#1d3d6b"
    arrow_y = y0 + 21
    ax.annotate("", (W, arrow_y), (wall_end, arrow_y),
                arrowprops={"arrowstyle": "<->", "color": return_color, "lw": .9})
    ax.annotate(return_label, ((W + wall_end) / 2, arrow_y),
                (wall_end + 3, y0 + 14), color=return_color, fontsize=6,
                arrowprops={"arrowstyle": "-", "color": return_color, "lw": .65})
    if C > crown_top:
        gap_status = " TBC" if any(tbc(key) for key in ("ceiling_h", "sill_h", "unit_h")) else ""
        ax.text(W / 2, crown_top + (C - crown_top) / 2,
                "Above crown ~" + fmt(C - crown_top) + gap_status,
                fontsize=6.5, ha="center", color=RED if gap_status else "#1d3d6b")
    ax.text(-56, 2, "Finished floor", fontsize=6.5, color="white", zorder=8)
    if system:
        lock_y = v("handle_h")
        ax.annotate("Lock centre " + fmt(lock_y) + "\nabove finished floor",
                    (dx + dwid - 3.3, lock_y), (wall_end + 3, lock_y - 9),
                    arrowprops={"arrowstyle": "-", "color": "#1d3d6b", "lw": .65},
                    color="#1d3d6b", fontsize=6, zorder=10)

    title = f"{code}  {system.name}" if system else "Main entrance"
    ax.set_title(f"{title} | Front elevation | {g}\n{DESC[g]}\n"
                 "Red = site dimension to verify. Diagram is for coordination before shop drawings.",
                 fontsize=9)
    if system:
        fig.text(.11, .115, "Crown  " + system.crown, fontsize=8)
        fig.text(.11, .097, "Casing  " + " · ".join(system.casing), fontsize=8)
        fig.text(.11, .079, "Single leaf  " + " · ".join(system.panels), fontsize=8)
        fig.text(.11, .061, f"Side-lights  {system.side_light}  |  Lock  {system.hardware}", fontsize=8)
        height_note = f"Door height {lab('door_h')}; confirm clear opening and handing."
        fig.text(.11, .043, height_note, fontsize=7,
                 color=RED if tbc("door_h") else "#1d3d6b")
        fig.subplots_adjust(bottom=.15)
    ax.set_xlim(-68, wall_end + 43)
    ax.set_ylim(-18, C + 6)
    ax.set_aspect("equal")
    ax.axis("off")
    output = os.path.join(OUT, f"DWG_front_{code or g}.png")
    fig.savefig(output, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return output


def plan():
    W, sl, fm, dw, rr = v("unit_w"), v("sidelight_w"), v("frame_member"), v("door_w"), v("right_return")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.add_patch(Rectangle((-40, 0), 40, 9, fc="#bbb", ec="k")); ax.add_patch(Rectangle((W, 0), rr, 9, fc="#bbb", ec="k"))
    ax.add_patch(Rectangle((0, 0), W, 4, fc=TEAK, ec="k"))
    dx = fm + sl + fm; dwid = W - 2 * (2 * fm + sl)
    ax.add_patch(Rectangle((dx, 4), 1.8, dwid, fc=TEAKL, ec="k"))
    ax.add_patch(Arc((dx, 4), 2 * dwid, 2 * dwid, theta1=0, theta2=90, ls="--", color=TEAK))
    ax.text(dx + dwid / 2, dwid / 2, "single leaf opens INWARD\n(hinge side TBC; clockwise per tradition)", fontsize=7, ha="center")
    ax.text(W / 2, -6, "OUTSIDE (verandah)", ha="center", fontsize=8); ax.text(W / 2, dwid + 8, "INSIDE (hall)", ha="center", fontsize=8)
    ax.text(W + rr + 2, 4, "wall end", fontsize=7)
    ax.set_title("Main entrance - PLAN (door swing)", fontsize=9)
    ax.set_xlim(-44, W + rr + 20); ax.set_ylim(-12, dwid + 14); ax.set_aspect("equal"); ax.axis("off")
    p = os.path.join(OUT, "DWG_plan_swing.png"); fig.savefig(p, dpi=160, bbox_inches="tight"); plt.close(fig)
    return p

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("systems", nargs="*", metavar="MD-ID",
                        help="named door systems (MD-01 through MD-12)")
    args = parser.parse_args()
    invalid = [code for code in args.systems if code not in SYSTEMS]
    if invalid:
        parser.error("unknown door system: " + ", ".join(invalid))
    if args.systems:
        for code in dict.fromkeys(args.systems):
            print(os.path.relpath(elevation(SYSTEMS[code].granite, code), ROOT))
    else:
        for g in DESC:
            print(os.path.relpath(elevation(g), ROOT))
        print(os.path.relpath(plan(), ROOT))


if __name__ == "__main__":
    main()
