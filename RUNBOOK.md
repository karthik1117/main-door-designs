# Main entrance kit: runbook for Codex

You run unattended for many hours. First read `AGENTS.md`, `LESSONS.md` and `DESIGN_BRIEF.md`. After the start-up (§1), never ask the owner anything. If something is unclear, choose what best follows these files, write the choice in `logs/decisions.md`, and continue.

## 0. Goal

The owner is designing the **main entrance** of their new South Indian (Telugu + Tamil, Tirupati Venkateswara) home: **one solid teak SINGLE door with a lock**, in a ~6 ft unit with a barred side-light on each side, a carved outer casing and crown by the achari, and black granite around it (or not). They want many **worthwhile, clearly different, buildable** complete looks, with temple motifs (Gaja Lakshmi, elephants, peacocks, Kamadhenu, swans, yali, Vinayakar, Shankha–Namam–Chakra…) and other South Indian designs. **Show everything: the owner decides.**

Each system MD-xx (DESIGN_BRIEF §3) is shown 5 ways:
- **V1 Complete, day:** the whole front wall from the real site photo, finished (light-grey wall, black granite floor band, dark granite verandah floor), with the new entrance.
- **V2 Close-up, day:** the same entrance up close (from the site crop).
- **V3 Night:** V1 at dusk/night, with the lanterns and crown light on and warm light glowing through the side-lights.
- **V4 Door only:** the single carved door leaf with its lock and handle, like a carpenter's catalogue photo.
- **V5 Detail sheet:** close-ups of the crown carving, the side-light grill and the lock/handle, as a photo of the real carved pieces.

Plus studies (§4): granite G0–G6, side-light grills SL-1…6, locks LK-1…4, lighting LT. Then a ranking, drawings, ACHARI_BRIEF.md, a granite note, ELECTRICIAN_BRIEF.md and CONFIDENCE.md.

## 0b. Owner's rule: show EVERY design, never restrict

- **Every** planned design and view (and your own additions) gets a **card** in `outputs/gallery-data.js`, passed or not. Nothing is skipped or hidden.
- **"Published"** = the chosen image of a view: `outputs/approved/` (✅ Passed) or `outputs/not_passed/` (⚠ Not passed, with a one-line reason). Child views (V3 from V1, studies from their parent) build on the published parent, passed or not.
- Failure never stops the run, a step or a system. **Pilots never block.**
- **Freedom:** you may add worthwhile systems (MD-13+), grills, granite ideas and crowns from research, as long as each is a single door, buildable in teak by the achari, fits the real wall (DESIGN_BRIEF §1), is clearly different and genuinely attractive. Log each addition and why in `logs/decisions.md`.

## 1. Start-up: get every permission NOW, while the owner is awake (about 5 minutes)

Log each step in `logs/decisions.md`:
1. Write a test line to `logs/decisions.md`.
2. `python3 -m venv .venv && .venv/bin/pip install matplotlib pillow`, then `.venv/bin/python tools/draw_door.py` (8 PNGs to `drawings/`). If pip is blocked, log it and continue.
3. Open Chrome through the Codex Chrome plugin on `https://in.pinterest.com/search/pins/?q=teak%20main%20door%20single%20carved` (read-only).
4. Spawn the **Astra** reviewer subagent with a tiny task ("open `inputs/R1_BASE_WIDE_site_main_door.png` and describe it in one line").
5. Generate **CLEAN-1** (§4 step 0, `prompts/P0_CLEAN.txt`) with `$imagegen`.
6. Take a headless Chrome screenshot of `outputs/gallery.html`.

Then tell the owner **"All permissions granted. Running unattended."** and never ask anything again. If subagents are unavailable, run each Astra review as a fresh, separate pass that sees only what §7 lists.

## 2. Inputs

| File | Use |
|---|---|
| `inputs/R1_BASE_WIDE_site_main_door.png` | **Source of CLEAN-1** (§4 step 0), which is the base for V1 (and therefore V3). The real front wall: brick, pipes, ladder, the wooden door unit near the right end, the open side on the right. |
| `inputs/R0_NEW_front_door_straight.*` (if the owner added it) | **Preferred base for V2.** Log that you used it. |
| `inputs/B1_BASE_CLOSE_site_door_crop.png` | **Source of CLEAN-2** (when there is no R0), which is the base for V2. A close crop of R1 around the unit. (The G and SL studies edit MD-01's published V2; LT edits the published V1.) |
| `inputs/R2_BASE_FINISHED_WALL_from_elevation_kit.png` | An approved render from the elevation kit: the front wall already finished (light-grey field, black granite surround and strips, black floor band). Use it **only for V6** (top 3, §4.8), to show the entrance in the owner's chosen wall style. Its door unit is the old one; replace it. |
| `refs_style/S3_neighbour_carved_teak_frame.png` | The carving quality and casing style the owner likes. |
| `refs_style/S4_shankha_namam_chakra_symbol.png` | The symbol for the Tirumala systems (order: discus, namam, conch). |
| `refs_style/S1`, `S2` | Front-wall looks: the slim granite frame (S1) and the grey grooved stone (S2). |
| `refs_carpenter/C01–C10` | **Attach ONLY C01, C02, C07, C08 or C09 to renders.** NEVER attach C03, C04, C05, C06 or C10 (C03, C05, C06 and C10 are double doors; C04 is a geometric door with stained glass): look at them for ideas only. What the achari makes: carved crowns, single and double doors, painted and etched glass side-lights, Om door, lattice. Style references only (and remember: SINGLE door). |
| `reference_only/R1_labels_REVIEWER_ONLY.jpg` | For checking only. NEVER attach it to the image tool. |
| `drawings/`, `measurements.json`, `tools/draw_door.py` | Sizes. TBC stays TBC. |
| `research/00_worker_research_UNVERIFIED_links.md` | Starting links and facts from a web search. Unverified: open and check them before relying on them. |

Attach at most **3 images** per edit (the base + up to 2 references), and say what each one is for in the first line. When you attach S3 (the neighbour's frame), always say: "casing carving style only; it has no door, so ignore its open doorway; our single door is CLOSED."

## 3. Phase 1: research (Chrome, read-only, about 60–90 minutes)

Never log in, save, like, follow, comment or message.
1. Pinterest (`in.pinterest.com`): open at least 5 strong pins for each of these searches: teak main door single carved · south indian main door design single door · gaja lakshmi door frame carving · main door with side window grill · chettinad main door · kerala main door brass · temple style main door frame · main door granite frame design · black granite door frame elevation · main door crown carving teak · peacock carving main door · elephant carving door frame · decorative grill for door side window · teak door brass studs · digital lock wooden main door.
2. If Pinterest shows a login wall or fails twice, use Google/Bing image search plus Houzz India, Livspace, Design Cafe and carpenter/carving sites. Also open the links in `research/00_worker_research_UNVERIFIED_links.md`.
3. Save screenshots to `research/screens/`. Write `research/IDEAS.md`: at least 30 references (URL, what to borrow, which MD/G/SL it feeds) and end with **"What research changes in the plan"** (improvements, up to 3 new systems MD-13+). From then on, these override DESIGN_BRIEF §3 for the systems they name.

## 4. What to make (breadth first)

0. **Clean bases first (two edits, before any design):** **CLEAN-1** = an edit of R1 (or **CLEAN-2** = an edit of R0/B1) that ONLY removes the ladder, hose, pipes, gravel and debris, turns the brick into smooth light-grey textured plaster, adds a black granite band along the floor and a matt dark-grey granite verandah floor, and KEEPS the old door unit exactly. Prompt: `prompts/P0_CLEAN.txt`. Publish both as cards (theme SYS, id BASE-1/BASE-2). From then on, **V1 edits CLEAN-1 and V2 edits CLEAN-2**, so each design prompt only has to change the entrance. **CLEAN images pass on H1, H2, H7 and H9 only** (no beauty score needed; they are plain bases). **Fallback:** if no CLEAN attempt passes H1 (the unit moved, resized or changed), V1/V2 edit R1/B1 directly with P0's REMOVE and FINISH lines added to the design prompt; log it.
1. Pilots P1–P4 (§6).
2. **V1** for every system MD-01…MD-12 (+ yours).
3. **V2** for every system.
4. **V4** (door only) and **V5** (detail sheet) for every system.
5. **V3** (night) for every system, from its published V1.
6. **Granite study** G0–G6 (DESIGN_BRIEF §4) on **MD-01**, each as an edit of MD-01's **published V2** (G3 and G6 are wide-wall ideas, so edit its published V1 for those), changing ONLY the granite. **If that parent failed H1, use the best H1-passing V2 (or V1) of any system as the parent instead,** and log it, so the door, casing and crown stay the same and the granite options can be compared fairly.
7. **Side-light grills** SL-1…SL-6, each an edit of the published V2 of MD-01, changing ONLY the side-lights: SL-1 horizontal rods with brass caps · SL-2 vertical rods · SL-3 black iron lotus grill · SL-4 peacock-feather grill in antique brass · SL-5 rods + frosted etched glass · SL-6 rods + painted floral glass. **Locks** LK-1…LK-4 as V5-style close-up generations: LK-1 brass mortise lever · LK-2 long brass pull + mortise · LK-3 digital lock, brass finish · LK-4 digital lock, matt black.
8. **Ranking** (§9). Then for the **top 3**: **V6** (the entrance edited into R2, the finished-wall render) and **lighting studies** LT-a (brass lanterns), LT-b (grazing strip under the crown), LT-c (downlights + uplights), each a night edit of the system's published V1.
9. Drawings and briefs (§10); the confidence loop (§11).

File names: `outputs/<VIEW>_<CODE>_v<n>.png` (for example `V1_MD-03_v2.png`, `G_G4_v1.png`, `SL_3_v1.png`, `LK_2_v1.png`, `LT_b_MD-01_v1.png`). Copy the published image to `approved/` or `not_passed/`, named without `_v<n>`.

Expected volume: about 85–100 published images. If the quota runs low, finish the current step and list every design not yet made in CONFIDENCE.md.

## 5. Prompt rules and templates

- **Plain English, about 150–250 words (not counting the "Images:" line).** One list of changes. No coordinates, pixel percentages or inches in render prompts; use relative words ("about the width of a hand", "just under the ceiling").
- The fixed blocks (KEEP / NEVER) stay word for word, as in `prompts/P1…`.
- Describe each system in your own plain words from DESIGN_BRIEF §3 (and research), always saying **"one single door leaf"**.

**V1:** model on `prompts/P1_V1_MD-01.txt`. **V2:** model on `prompts/P2_V2_MD-02.txt`. **V4:** model on `prompts/P3_V4_MD-05.txt` (a generation). **V5:** model on `prompts/P4_V5_MD-01.txt` (a generation).

**V3 / lighting variant of a published image:**
```
Edit Image 1 to show exactly the same entrance, wall and camera at dusk turning to night: the sky beyond the open side deep blue, [the two brass lanterns glowing warm | a hidden warm strip under the crown grazing the carving | warm downlights and small uplights], and soft warm light from inside glowing through the side-light rods. Change ONLY the light, its glow and its reflections on the granite floor. Keep the carvings, the door, the lock, the granite and the wall recognisably the same.
```

**V6 (top 3 only, edit of R2):**
```
Edit Image 1 (an approved render of the finished front wall). Replace ONLY its old door unit with this entrance (Image 2 = the system's published V2): [the system in plain words]. Keep the light-grey wall, the black granite strips and floor band, and the floor. Keep the unit near the right end: R2 shows too much wall right of the unit and a slanted side-light, so make the casing reach close to the wall end and the side-lights straight.
```

**Study edits (G, SL):** "Edit Image 1. Change ONLY [the granite around the entrance to: … | the two side-lights to: …]. Keep the carved casing, crown, single door, lock, wall, floor, light and camera recognisably the same." (The same parent-fallback rule applies to SL: if MD-01's V2 failed H1, use the best H1-passing V2.)

## 6. Pilots (they never block anything)

P1 `V1_MD-01` · P2 `V2_MD-02` · P3 `V4_MD-05` · P4 `V5_MD-01`. Use the prompt files exactly for the first attempt; they are the first catalogue images and the place to tune the wording. For a pilot that keeps failing: rewrite it shorter and plainer (log why), then publish the best attempt as ⚠ Not passed and continue.

## 7. Review loop (every image)

**Step 1, self-check** in `logs/review_log.md`. Mark each item PASS / FAIL / N/A (N/A if it can't be seen; never PASS something not visible):
- **H1 Structure:** ONE single door leaf (never two leaves) in the middle, one barred side-light on each side; the unit stays near the RIGHT end of the wall, not centred, not moved or shrunk; nothing sticks out past the wall end; the crown ends at the concrete beam and stays below the visible top of the frame; no extra doors, windows or openings. **The asymmetry is correct:** a slim casing reaching the right corner, with granite only on the left and top.
- **H2 Camera:** the same viewpoint as the base (small drift and a slightly different image shape are fine).
- **H3 Option match:** the system's crown, casing, door design, side-light type, granite option, lock and light are visible as described.
- **H4 Symbol** (Tirumala systems): discus on the left, namam in the middle, conch on the right. Mirrored = FAIL. Too small to read: N/A.
- **H5 Gods, animals and respect:** recognisable, with the right attributes; mirror-image animal pairs are correct; no garbled faces or extra limbs in close-ups; no deity below about 3 ft on the casing, or below about 1.4 m on the door leaf; nothing crossed by the lock or handle.
- **H6 Buildable:** carved solid teak with sensible depth and real joints; a real lock and handle at a normal height; hinges plausible; flat granite pieces; lights are real fittings.
- **H7 Photoreal:** one consistent light; real wood grain, carving depth and stone texture; no smears, warping or plastic CGI look.
- **H8 Beauty and harmony:** the entrance is the focal point; it works with the light-grey wall and black granite; not cluttered; as good as the best Pinterest entrances.
- **H9 Clean:** no text, watermark, people, ladder, pipes, hose or debris.

**Step 2, Astra (blind).** Give Astra ONLY: the image, its base, `reference_only/R1_labels_REVIEWER_ONLY.jpg`, S4 if the symbol is used, the system's description from DESIGN_BRIEF, and the H-list. Never your notes. Astra writes in `logs/astra_reviews.md`: PASS/FAIL/N/A per H-item, **at least one visible flaw (even in a pass)**, and beauty from 1 to 5 (half points allowed).

**✅ Passed** = H1, H4, H5, H7 and H9 pass (N/A counts as a pass); beauty ≥ 4; and at most ONE fail among H2, H3 and H6 (which Astra calls minor and names). **Astra alone gives the label;** you can never veto an Astra pass. Don't fail an image for things the owner would not notice at a glance (exact rod count, a few inches of proportion, panel counts). The drawings carry the sizes.

**Step 3, fix loop:** regenerate from the BASE (children: from the published parent), with ONE plain correction sentence per failure. **Max 3 attempts.** If carved deity figures keep failing H5/H7, make the last attempt with fewer, larger figures. Then publish the best attempt: the one that passes H1 with Astra's highest beauty score (if none passes H1, the highest beauty score).

**Step 4, publish (always):** copy it to `approved/` or `not_passed/`, add a row to `outputs/results.csv`, and add or update the card in `outputs/gallery-data.js` (format at the top of that file). Update `logs/progress.json`.

## 8. Health checks and spot checks

After every 10 published images, and at the end of each step in §4, write to `logs/health.md`:
- **HC1 Counts:** what is published per system and study, against §4; the missing items go in progress.json.
- **HC2 Distinctness:** make a contact sheet of all V1 images (a thumbnail script is allowed). If two systems look alike (fewer than 3 of the 9 dimensions in DESIGN_BRIEF §2 differ), add a redesigned card MD-xx-B with all its views. Keep the original. Once per system.
- **HC3 Single door:** check every published image for a split or double door. Any image with one is relabelled ⚠ Not passed and regenerated once.
- **HC4 Gallery:** a headless Chrome screenshot of the gallery; every path in gallery-data.js exists.
- **HC5 Drift:** in the last 5 V1/V3 images, the unit is near the right end, the wall end is right, and nothing sticks out past it.

**Spot check:** at the end of §4 steps 2, 3, 4 and 6, a **fresh** Astra re-reviews a random 1 in 5 of the newly Passed images, blind. A fail gets relabelled ⚠ Not passed and regenerated once; its siblings are re-checked once.

## 9. Ranking and devil's advocate

When every system has V1–V5 (passed or not), a fresh Astra ranks all systems, preferring Passed images and saying when a pick rests on a Not-passed one. For each: one line on looks, one on risk (cost, carving time, weathering under the verandah, security, cleaning), one on buildability. Astra then argues **against** the leading pick and you answer it. Write it all to `outputs/RECOMMENDATION.md`: a top 3, the recommended granite option, side-light grill, lock and lighting. Add gallery badges: 🏆 Best overall · 🪔 Most traditional · ✨ Best at night · 🧰 Easiest to build · 💰 Best value · 🔒 Best security.

## 10. Drawings and briefs (scripts allowed here)

1. Extend `tools/draw_door.py` so that each top-3 system has a front elevation with its crown shape, casing panel layout, door panel layout and granite option. Keep the red TBC labels.
2. `outputs/ACHARI_BRIEF.md` for #1, with short notes for #2 and #3:
   - sizes (TBC);
   - the casing and crown carving list, top to bottom (which god or motif goes where, and at what height);
   - the door leaf panels, thickness, hinges and lock prep;
   - the side-light grill and glass;
   - the threshold;
   - wood, finish and the stain-sample step;
   - questions for the achari, including "keep the existing inner frame or make a new one?".

   Reference the published images by file name.
3. `outputs/GRANITE_NOTE.md`: the chosen granite option's pieces (item · size TBC · finish · position), and how the granite meets the wood.
4. `outputs/ELECTRICIAN_BRIEF.md`: the lanterns, crown strip, downlights and uplights, doorbell, video doorbell/CCTV and digital-lock power if any, all wired before plaster and granite.

## 11. Confidence loop (finish only when confident)

1. A fresh Astra does a final blind pass over ALL published images and lists anything under 4/5 or with an H-doubt. Give each of those ONE extra attempt and keep the better of the two; at most 2 rounds.
2. Write `outputs/CONFIDENCE.md`:
   - what was verified by eye;
   - what was NOT: every TBC size, the door width (side-lights vs door), whether the inner frame is kept, the real stain colour, and the granite sheen;
   - every Not-passed image with its reason;
   - the owner decisions still open;
   - the items in OWNER_TO_MEASURE.md.
3. Open `outputs/gallery.html` in headless Chrome and confirm that every image loads.

## 12. Limits and resuming

- If the image tool is refused or out of quota: log the time, keep `logs/progress.json` current (`phase`, `done`, `next`), and still write RECOMMENDATION, the briefs and CONFIDENCE for what exists. On "resume", continue from progress.json.
- Never delete files. Never edit `inputs/`, `AGENTS.md`, `LESSONS.md` or `DESIGN_BRIEF.md` (log proposed changes; research overrides go in `research/IDEAS.md`). Never create another folder or runbook.
