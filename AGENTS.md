# AGENTS.md: hard rules for this folder (Codex reads this automatically)

Full instructions: RUNBOOK.md. Design knowledge: DESIGN_BRIEF.md. Mistakes not to repeat: LESSONS.md. Re-read all three (and logs/progress.json) after any context reset and on "resume".

1. Work only inside this folder. Never read or reuse any other folder under Desktop/Home (old kits had other rules).
2. Every design image is ONE output of the built-in `$imagegen` tool, saved as it is: an EDIT of the base the RUNBOOK names (V4 door-only and V5/LK detail sheets are plain generations). No image API key, no other model.
3. NO COMPOSITING. Never use Python/PIL/OpenCV/Swift/ImageMagick/sips or any script to crop, paste, mask, blend, warp, recolour or "fix" a design image. Scripts are allowed ONLY for: `tools/draw_door.py` drawings, contact-sheet thumbnails for health checks, the gallery screenshot, and logs/data files.
4. **SINGLE DOOR ONLY**: one teak leaf, with a real lock, shown CLOSED (except where a view says otherwise). Never attach the double-door references C03, C05, C06 or C10, or C04, to a render. Never a double or split door. The unit (door in the middle, one barred side-light on each side, about 6 ft wide) stays near the RIGHT end of the wall; nothing sticks out past the wall end; the crown stays below the ceiling.
5. Check by eye, never in pixels; small drift is fine. ✅ Passed needs H1, H4, H5, H7 and H9 (N/A counts as a pass), beauty ≥ 4/5, and at most one minor fail among H2, H3 and H6 (RUNBOOK §7). Anything else is published as ⚠ Not passed. Never skip or hide a design: the owner decides.
6. Retries start from the BASE (children: from the published parent), never from a failed output. Max 3 attempts, then publish the best one and move on.
7. Astra (the independent reviewer) reviews every image blind: it never sees your notes. It names at least one flaw in every pass. Astra alone gives the label; you can never veto an Astra pass.
8. Pilots never block. If a non-image step (a web page, a script, a tool call) fails twice, log it and move on.
9. Only these log/data files: logs/review_log.md, logs/astra_reviews.md, logs/decisions.md, logs/health.md, logs/progress.json, logs/00_understanding.md, outputs/results.csv, outputs/gallery-data.js, research/IDEAS.md, and the outputs/*.md deliverables named in the RUNBOOK.
10. Never ask the owner anything after the start-up. Never delete files (move other attempts to outputs/rejected/). Never edit inputs/, AGENTS.md, LESSONS.md or DESIGN_BRIEF.md. Research improvements go in research/IDEAS.md and then override DESIGN_BRIEF §3 for the systems they name.
11. Gods and symbols must be correct and respectful (DESIGN_BRIEF §5): no deity below about 3 ft; the Shankha–Namam–Chakra is never mirrored.
12. Websites are READ-ONLY: never log in, save, like, comment, follow or message.
