# Main door · FINAL ROUND (10 Dec 2026)

This file is the newest instruction in this folder. Where it differs from START_HERE, DESIGN_BRIEF or RUNBOOK, **this file wins**. AGENTS.md and LESSONS.md rules still apply (one image-tool output per image, never composite, single door leaf, retries from the base).

## 1. What changed on site (binding truth)

New photo: `inputs/R3_BASE_AS_BUILT_door_granite_steps_10Dec.png` (phone photo, 720×1280, portrait). Look at it before anything else.

| # | As built now | Consequence |
|---|---|---|
| T1 | The wall around the unit is **finished**: flamed salt-and-pepper grey granite with glossy black horizontal bands, on the left, right and above. | The November renders on a plain grey wall, and the granite options G0–G6, are superseded. The granite is never redesigned, covered or recoloured. |
| T2 | The **teak frame is installed**: a carved floral outer casing, and one side-light on each side with horizontal round bars. The leaf in the photo is a temporary flush shutter. | The **door leaf is the main thing to design.** The frame is kept; options may only add to it (finish tone, an applied crown or head piece, brass work, a screen behind the bars). |
| T3 | **Two steps**: black granite treads with a moulded rounded nosing, grey speckled granite risers. The lower step is wider than the upper one. | Every image shows these two steps exactly. **No light under the nosings, ever** (the photo shows a warm strip there; the owner has ruled it out). |
| T4 | Floor: **glossy black with fine white veining**, large slabs, thin joints. | Never the matte grey tile of the November renders. |
| T5 | Two small square electrical boxes sit in the granite at the upper left of the unit. Round vents sit higher on the wall. | Lights are drawn only on real points: these boxes, the ceiling points, and anything fixed to the teak. Never invent a glow without a visible fitting. |

Unknown until measured: leaf size, the wall above the head, the depth of the casing. Say TBC, never a measured number.

## 2. The ambition

The owner's words: this is the **final round**, it must be far better than the November set, "badass", not "okay". The test: a guest stops on the lower step and looks. A local achari, a brass worker and an electrician must still be able to build every design from the brief.

Bold comes from craft, proportion and light: a leaf with real depth and one confident idea, brass used with restraint, a finish tone that suits grey granite and glossy black, a head piece that earns its place against the stone. It never comes from clutter, plastic gold, or a second design stuck on the first.

## 3. Step A · forensic audit first (no rendering before this)

Write `logs/FINAL_audit.md`:
1. Go through **every** November image (`outputs/`, `approved/`, `not_passed/`, `rejected/`), `logs/astra_reviews.md` and `outputs/RECOMMENDATION.md`.
2. List every flaw by design code: timid or generic choices, carving that reads as a stuck-on sticker, proportion errors, wrong wall or floor, garbled faces, lighting with no source, things an achari could not build.
3. Mark what is now impossible or pointless because of T1–T5.
4. Give an honest score out of 10 for the November top three **as they would look on the real granite wall**.
5. End with "never again" rules and the three biggest opportunities.

## 4. Step B · research (browser, read-only)

Use the Chrome plugin on Pinterest (the owner is signed in; read-only, never save, like or message), then design sites and maker sites. Search in the owner's region's terms too: Telugu and Tamil main doors (simha dwaram, vasakal, gadapa), Chettinad and Kerala doors, Pembarthi and Kumbakonam brass work, temple doors, and the best contemporary teak-and-brass doors. Also search specifically for **teak doors set in grey or black granite**.

Save 40–60 references to `research/final/` with one line each: what is strong, what is buildable, what to steal. Then write `research/final/TAKEAWAYS.md` (one page).

## 5. Step C · concepts in words (cheap, before any image)

Write `logs/FINAL_concepts.md` with **at least 14 concepts**, each one paragraph plus a parts list: leaf, what happens to the existing frame, head piece (or none), side-lights, hardware, threshold, light, finish tone. Rules:
- Each concept differs from the others in at least 3 of those parts.
- At least 4 are bold "reach" ideas the November set never tried. Seeds to beat, not to copy: a deep-relief single slab leaf with one large carved medallion; a brass-studded Chettinad leaf with a hand-forged ring pull; a leaf of vertical teak fins with a brass spine; a low carved lintel band instead of a tall crown; brass sleeves on the existing bars; a brass-clad gadapa threshold; a quiet modern leaf with one full-height brass inlay line.
- Every religious motif follows the RUNBOOK rules (correct, respectful, never mirrored, never low on the door).

A fresh Astra reviewer attacks the list in text, scores wow / fit with the granite / buildability, and picks the **top 8**. Log disagreements.

## 6. Step D · renders

1. **CLEAN-3 base first:** one edit of the R3 photo: same camera, cement bags, bucket and newspaper removed, step lights OFF, nothing else changed. It must pass the structure check (unit, bars, both steps, granite bands, the two boxes) before any design job. All design images are edits of CLEAN-3.
2. **Breadth:** one whole-view daylight image for each of the top 8.
3. **Judge and cull to 4** (section 7).
4. **Depth for the 4:** close-up of the leaf and hardware · evening with the real lights on · a head-on detail sheet (leaf, lock, bars, head piece).
5. **Top 2:** festival evening (thoranam, lamps on the steps' ends, never blocking the walk) and a monsoon dusk view.
6. Max 3 attempts per image, each from the base. Publish every one in the gallery as ✅ Passed or ⚠ Not passed. Never hide a weak one.

## 7. Judges and checkpoints

- Every image: your own check, then a **blind Astra** review on a contact sheet (batched, never one call per image). Astra must name at least one flaw in every image and never rounds up.
- **Checkpoint 1** (after concepts): top 8 chosen with reasons.
- **Checkpoint 2** (after breadth): a second, fresh Astra argues **against** the leader. Keep, fix or drop each of the 8 in writing.
- **Checkpoint 3** (after depth): hard checks on every finalist: single leaf, the steps exactly as built with no light under them, granite untouched, frame kept, lights only on real points, real lock at hand height.
- The bar for a finalist: wow ≥ 8.5, realism ≥ 8.5, buildability ≥ 9, from both reviews. If nothing reaches it, say so plainly and show the gap.

## 8. Deliver

`outputs/FINAL_RECOMMENDATION.md` (top 3, with the argument against the winner), an updated `ACHARI_BRIEF.md`, a short `BRASS_NOTE.md` and `ELECTRICIAN_BRIEF.md`, `CONFIDENCE.md`, and the gallery with the final round shown first.

## 9. Usage (the owner's limits are tight)

- Run `zsh tools/codex_quota.sh` before each wave. **If less than 25% of the Codex week is left, do Steps A–C only (text and research) and stop with a clear note; render after the reset.**
- Lead at medium effort. Helpers at low. High effort only for the concept list and the final ranking. One batched review per wave.
- Never ask the owner a question mid-run. Log blockers and keep going.
