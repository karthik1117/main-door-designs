# Confidence · FINAL ROUND (10 Dec 2026)

Replaces the November note (kept at `rejected/CONFIDENCE_nov.md`).

## Verified by eye (lead + blind Astra)
- In every final image the door is one single closed leaf, and the installed frame and horizontal bars are kept.
- The steps keep their built shape, and the nosings are unlit in every published image. Evening first attempts that showed hot-spots at the foot of the steps were rejected and redone.
- The Shankha–Namam–Chakra order in C09 is correct (discus left, namam middle, conch right). C09 was dropped for design reasons, not symbol errors.
- The C08 swans are true swans in v2. Peacock-like birds in v1 were rejected.
- Gallery: 25 final-round cards, shown first. All 116 image paths load (headless Chrome screenshot `research/screens/gallery-final-round.png`).

## NOT verified / still TBC
- **All sizes:** leaf width and height, clear opening (aim ≥ 900 mm), jamb timber depth and hinge capacity, height of the teak sill above the top step, wall above the head. See `OWNER_TO_MEASURE.md`.
- **Granite realism:** the base (CLEAN-3) drew the granite grain coarser and loopier than the real stone, and every image inherits this. The granite in the renders is not a true likeness, even though its layout and bands are right.
- **Real stain colour and brass patina.** Renders drift (C08 toward orange). Only physical samples in daylight decide.
- **Pembarthi maker, price and lead time;** whether the achari can carve C01's 16-petal medallion at depth.
- **The electrical box:** only one box is clearly visible in the photo (T5 says two). The fittings in the renders cover the one that is visible.
- **Pinterest was not used:** Chrome access failed ("browser access host is unavailable"). The research used 49 public web pages instead (`research/final/REFERENCES.md`).

## Every ⚠ Not passed image and why
| Image | Reason (blind Astra) |
|---|---|
| F_D2_evening_C11, C01, C08, C03 | Glow behind the side-light glass with no visible fitting (it is the hall light; drawn too bright and patchy). C03 also has amber floor reflections. |
| F_D3_sheet_C01 | The elevation fills the side-light openings with granite, contradicting its own bar detail. |
| F_D3_sheet_C03 | The frame edge is drawn as blocks instead of the installed floral carving. |
| F_T1_festival_C01, C11 · F_T2_monsoon_C01, C11 | Granite shows looping marks instead of fine salt-and-pepper grain (inherited from the base). |
| F_V1_C05 | The lantern sits beside, not on, the electrical box. |
| F_V1_C12 | Lotuses float in the jaali; the lattice stops short. |
Rejected attempts (18) are listed with reasons in the gallery's "Other rejected attempts".

## Decisions still open for the owner
1. C11 (brass panel) or C01 (carved teak medallion)? It hinges on a Pembarthi sample and quote.
2. Stain: deep walnut-brown is recommended; confirm it on a sample against the granite.
3. Removing the step LED strips (the owner's rule, already in the electrician brief).
4. Lock: mechanical mortise (recommended) or a digital lock.

## Process notes
- Quota: Codex went from 68% to about 71% of the week used during the run. All waves started with more than 25% left. At the end `tools/codex_quota.sh` errored (zsh "no matches found" on an empty archive folder). Fix: add `setopt null_glob` at the top of the script.
- Rules followed: one $imagegen output per image, no compositing, retries from the parent, at most 3 attempts per image, Astra alone labels. The lead disagreed with no Astra label, but chose C01 v1 over the Astra-passed v2 as the parent (logged).
- Next round, if wanted: (1) re-make CLEAN-3 with the true granite grain; (2) re-render the C11 and C01 views from it; (3) tone down the side-light glow in the evenings.
