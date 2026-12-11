# Lessons from the owner's earlier image runs (read before every session)

The same tools (Codex + the built-in image tool) ran 5 kits. These rules come from what failed and what worked.

| # | What went wrong before | NEVER-AGAIN rule here |
|---|---|---|
| 1 | Scripts pasted, masked and "fixed" images, which gave a collage or flat CGI look. | ONE image-tool output per image, saved as it is. No compositing. |
| 2 | Pixel-exact geometry checks rejected good, natural images. | Check by eye. Small drift is fine. Exact sizes live in `drawings/`, not in renders. |
| 3 | **House elevation v2: 72 attempts, 0 approved.** An "all 4 pilots must pass" gate; "artwork redrawn" = fail (impossible for an edit model); inch tolerances; "garden must be unchanged"; the generator vetoing a reviewer PASS; prompts that grew into coordinate essays. After the reset (no gate, publish everything, recognisable not identical, short prompts) it produced 14 approved images quickly. | No gate. Max 3 attempts, then publish ✅ or ⚠. References guide the style; they are not copied exactly. Plain prompts of about 150–250 words, no coordinates. Astra alone labels. |
| 4 | A centred door and a corner view were invented. | The unit stays near the RIGHT end, as in the site photo. Nothing past the wall end. |
| 5 | 14 options looked the same (all night, all orange, thin-stripe differences). | Systems differ in at least 3 of 9 dimensions (DESIGN_BRIEF §2); the HC2 contact-sheet check enforces it. Day + night. |
| 6 | Regional styles were stuck on a generic design. | Each system is designed whole: casing, crown, door, grill, granite, lock and light belong together. |
| 7 | Reviewers rubber-stamped 5/5. | Astra reviews blind, names a flaw in every pass, and marks unseen items N/A. A fresh Astra spot-checks. |
| 8 | Retries started from failed outputs, so errors piled up. | Retries start from the base (children from the published parent). |

## Risks specific to the main door
- **A double/split door sneaking in.** Many references (achari C03, C05, C06, C10) are double doors, and image models copy them. H1 and HC3 check for this on every image. Always write "one single door leaf".
- **The unit drifting to the centre of the wall, or the crown or granite running past the wall end on the right.**
- **A mirrored Shankha–Namam–Chakra; garbled god faces.**
- **A door that looks too narrow.** The real leaf is about 2 ft 8 in to 3 ft; don't make it look like a 4 ft door.
- **The lock missing or unrealistic.** Show a real handle and lock at hand height.
