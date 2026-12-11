# Start here: main entrance (single teak door, carved frame and crown, granite)

**What this makes:** complete-look renders of your real front wall with a new main entrance, in **12 clearly different systems**:
- MD-01 Gaja Lakshmi
- MD-02 Tirumala (matches the pooja room)
- MD-03 Vinayakar
- MD-04 peacocks
- MD-05 Chettinad brass studs
- MD-06 Kerala
- MD-07 Ashta Lakshmi
- MD-08 Kamadhenu
- MD-09 Vijayanagara yali
- MD-10 modern teak and granite
- MD-11 annapakshi swans
- MD-12 thoranam

Codex adds more if its research finds better ones.

Each system is shown 5 ways (plus a 6th for the top 3): the whole wall by day · close-up · night · the door on its own · a close-up detail sheet (crown carving, side grill, lock) · and, for the top 3, on the finished-wall render from the elevation kit.

You also get:
- **7 granite options** (none, slim frame, stepped frame, full panel, pilasters, sides only, grooved grey stone), all on the same door so you can compare;
- **6 side-light grills** and **4 locks**;
- lighting studies;
- a ranking where the reviewer argues against the top pick;
- drawings, an **ACHARI_BRIEF**, a **GRANITE_NOTE**, an **ELECTRICIAN_BRIEF** and **CONFIDENCE.md**.

**Every design is shown, marked ✅ Passed or ⚠ Not passed. You decide.**

## What I found in your photos (please read)
1. **Your door will be narrow if the side-lights stay wide.** The unit is 6 ft. With side-lights of about 13 in plus the frame members, the single leaf is only about **2 ft 8 in**. Side-lights of about 11 in give a standard 3 ft (36 in) door. See `drawings/DWG_front_G1.png`.
2. **Only about 4–8 inches of wall remains to the right of the unit** before the wall ends at a concrete beam. So the design is asymmetric: a slim casing reaches the corner on the right, and granite frames go on the left and top. The drawings mark the wall end and show the granite wrapping the corner; final drawings come after you measure.
3. **There's about 3 ft of wall above the unit**, so a proper carved crown (like your neighbour's) fits here, unlike the pooja room.
4. Your current frame looks like an installed inner frame. Most likely the achari adds a **carved outer casing + crown + a new single door leaf**. Please confirm with him (see `OWNER_TO_MEASURE.md`).

## Before you start (optional, better)
Take the straight-on photo described at the end of `OWNER_TO_MEASURE.md` and save it as `inputs/R0_NEW_front_door_straight.jpg`.

## Codex settings
The newest model, reasoning High, and approvals that allow edits and commands (full auto / workspace-write), with the Chrome plugin enabled.

## Paste this into Codex

```
Work ONLY inside this folder: /Users/karthik.kantam/Desktop/Home/main-door-kit
Treat it as the project root; every relative path in its files means a path inside this folder. cd there first. Do NOT read, reuse or write any other folder under Desktop/Home: earlier kits had different rules.

Read these files completely, in order: AGENTS.md, LESSONS.md, DESIGN_BRIEF.md, RUNBOOK.md, OWNER_TO_MEASURE.md. Then open and look at every image in inputs/, refs_style/, refs_carpenter/ and reference_only/, and write logs/00_understanding.md: one line per image saying what you actually see, plus 6 lines on where the door unit is and what must be kept. Re-read the five files after any context reset or on "resume".

Then follow RUNBOOK.md exactly, starting with §1: RIGHT NOW, while I am awake, trigger every permission you will need (writing files here, the .venv + pip install + tools/draw_door.py, the Chrome plugin on Pinterest read-only, spawning the Astra reviewer subagent with access to this folder's images, $imagegen via the CLEAN-1 edit (prompts/P0_CLEAN.txt), and headless Chrome for the gallery). Tell me when all are approved. After that I am away: never ask me anything, never stop for confirmation, and run to the end.

Key rules:
- SINGLE DOOR ONLY: one solid teak leaf with a real lock and handle; never a double or split door. The unit (door in the middle, one barred side-light on each side, about 6 ft wide) stays near the RIGHT end of the wall; nothing sticks out past the wall end; the right side is asymmetric (slim casing to the corner, granite on the left and top); the crown ends at the concrete beam.
- Every design image is ONE $imagegen output, saved as it is: an EDIT of the base the RUNBOOK names (only door-only and detail sheets are plain generations). Never composite, paste, mask or script-edit an image.
- Temple motifs must be correct and respectful: Gaja Lakshmi with twin elephants, peacocks, Kamadhenu, swans, yali, Vinayakar; no deity below about 3 ft on the casing, or below 1.4 m on the door leaf. The Shankha–Namam–Chakra order as you face it is discus left, namam middle, conch right, never mirrored.
- Research Pinterest first (read-only; if there's a login wall, use image search and design sites), then the two clean bases (CLEAN-1, CLEAN-2), then the pilots (they never block anything), then every system breadth first, then the granite, grill, lock and lighting studies.
- Every image: your self-check, then a blind Astra review; at most 3 attempts from the base. NEVER skip or hide a design: every one gets a gallery card, ✅ Passed or ⚠ Not passed with the reason, and I decide. Astra alone labels. Health checks every 10 images, plus random spot checks by a fresh Astra.
- You're free to add your own worthwhile designs from research (single door, teak, fits the wall, clearly different, attractive).
- Finish with the ranking + devil's advocate, the drawings, ACHARI_BRIEF.md, GRANITE_NOTE.md, ELECTRICIAN_BRIEF.md and the confidence loop (RUNBOOK §11).
- Keep outputs/gallery-data.js updated after every published image; never rewrite outputs/gallery.html.
```

**Before you leave:** stay about 5 minutes and approve every prompt until Codex says **"All permissions granted."**

**Afterwards:** open `outputs/gallery.html` and star your favourites. Then read `outputs/RECOMMENDATION.md`, `ACHARI_BRIEF.md`, `GRANITE_NOTE.md` and `CONFIDENCE.md`. Show the achari the images and drawings, and ask him for a stain sample.
