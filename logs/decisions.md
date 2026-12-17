# Decisions log

- Kit created 13 Nov 2026 by Claude. Facts: DESIGN_BRIEF §1. Systems: §3.

- 2026-11-13 IST — Startup write test: authorized append to the project decisions log.
- §1.3: Read-only Chrome extension access succeeded; the specified Pinterest page displayed pin results. 
- §1.4: Astra startup reviewer visually opened R1 and described its plain leaf, two barred side-lights, exposed wiring, scaffolding and hoses.
- §1.5: Built-in imagegen produced CLEAN-1 from R1 with P0; unchanged attempt saved at outputs/CLEAN_1_v1.png, pending blind review and publication after research.
- §1.6: Headless Chrome saved research/screens/gallery-startup.png.
- §3: Completed all 15 Pinterest search topics using read-only Chrome. The three searches together opened at least five direct detail pages per assigned topic. Some media remained blank; the ideas file identifies search-grid evidence or excludes these results. No login, saves, likes or messages. Logged-out headless capture showed a Pinterest login overlay.
- §4: No R0 straight-on photo in inputs/; use B1 as the CLEAN-2 edit target. Twelve systems retained.
- §1.2: .venv installed matplotlib and Pillow, then the supplied script generated all eight drawings.
- §4.1: All pilots published. P1 retry constrained right casing/head to the wall end; P2 retry removed low figures by naming only two high niches. Rejected attempts remain visible in the gallery.
- §4.5: Two lighting-only attempts were enough to confirm the four remaining V3 failures are carried by the required day parent (right crown junction, deity scheme or guardian direction). A third lighting-only edit would not correct the structure or motifs without violating the edit scope. Publish the best blind-reviewed examples and keep the other attempts visible.

- §4.8 recommendation: fresh Astra ranks MD-01, MD-11, MD-03 as the finalists. Select slim honed G1, sound iron with restrained frosted glazing (SL-5), keyed brass lever (LK-1) and a serviceable warm grazing strip. Keep a left lantern optional and independently switched.
- Gallery data was rebuilt from the published CSV rows and review log after a Unicode badge encoding error. Images and HTML were untouched; all 79 cards, eight flags, 42 separately archived attempts and six badges are represented. Subsequent gallery serialization escapes Unicode.
- During the confidence pass, a wide/close prompt template included the full MD-01 description in several other systems. Astra identified the mismatches. Rebuilt the prompts with only the requested system plus the fixed instructions, reviewed the corrected attempts and archived all weaker images. Night retries used the published V1 parent.

## FINAL ROUND (10 Dec 2026) — lead: Claude Opus 5.5 (medium), judge
- 10 Dec ~01:00: thread moved off Fable 5.2 to Opus 5.5 medium (owner rule). Codex quota 68% used / 32% left (resets Thu 10 Dec 13:04) → renders allowed; re-check before each wave.
- Wave 1: Step A audit (Codex gpt-6.2-sol, low) and Step B research (Codex gpt-6.2-sol, low, Chrome read-only) run in parallel; Claude reviews both.
- 00:42 Step B research attempt 1 failed (browser page inspection timed out, 0 refs). Retried once with a web-search fallback (rule 8: a step that fails twice is logged and skipped).
- 00:50 Step A audit done (logs/FINAL_audit.md; Nov top 3 on the real wall: MD-01 5.7, MD-11 6.4, MD-03 5.9). Quota 69% used / 31% left → CLEAN-3 render started (Codex sol low).
- Naming: final-round images go in outputs/ with prefix F_ (RUNBOOK §12 forbids new folders).
- CLEAN-3 keeps the temporary shutter OPEN as in R3 (FINAL-ROUND §6.1 "nothing else changed"); design edits will draw the new leaf closed.
- 01:05 Step B done on retry: 49 refs (research/final/REFERENCES.md, TAKEAWAYS.md). Pinterest/Chrome unavailable ("browser access host is unavailable") → public web pages used. Blocker logged.
- 01:05 CLEAN-3 accepted by Claude: outputs/F_CLEAN-3_v2.png (attempt 2). Structure OK, steps unlit. Flaw: granite texture coarser/swirlier than real; slightly wider floor crop. All design images edit this file.
- 01:15 Checkpoint 1 done (logs/FINAL_concepts.md): top 8 = C03, C01, C11, C02, C09, C05, C12, C08; killed C06, C07, C14. Head pieces only on the face of the existing teak head (a black band sits right at the frame top).
- 01:15 Quota 69% used / 31% left → breadth wave started: 8 V1 daylight edits of F_CLEAN-3_v2 (prompts/F_V1_*.txt), two Codex sol low workers, 4 each.
- 01:40 Breadth judged. Blind Astra rank C11>C01>C03>C02>C09>C12>C08>C05; lead's own scores in review_log. Checkpoint 2 (fresh Astra, devil's advocate vs C11): KEEP C01; FIX C03, C08, C11; DROP C02, C09, C05, C12. Lead agrees → 4 for depth: C01, C03, C08, C11. None meets the 8.5/8.5/9 bar in both reviews yet.
- Fixes before depth: C08 V1 v2 (true swans, lantern ON the box); C01 V1 v2 (16 clear petals); C11 V1 v3 (no corner scrolls, aged hand-chased). C03 is at its 3-attempt limit → grip-clearance fix shown in its close-up only (logged as a known difference).
- 02:05 Parents for depth (lead's call): C01 = F_V1_C01_v1 (v2 rejected: medallion lost its panel and reads as a stuck-on sunflower with >16 petals); C11 = F_V1_C11_v3 (calmer hand-chased panel; small step drift accepted per RUNBOOK "small drift is fine"); C08 = F_V1_C08_v2 (true swans, lantern on the box); C03 = F_V1_C03_v3 (3-attempt limit).
- 02:40 gallery.html: added theme FIN ('Final round (Dec)') and a stable sort putting FIN cards first (FINAL-ROUND §8 overrides RUNBOOK 'never rewrite gallery.html'). Backup: outputs/rejected/gallery_nov_backup.html.
- 03:15 Checkpoint 3 (blind Astra): C11 9/8.5/8.5, C01 8.6/8.4/8.8, C08 8/8.5/8.9, C03 7.9/8/8.4 — none meets the bar. Top-2 festival/monsoon (C01, C11) all ⚠ on inherited granite grain.
- 03:20 Published 25 FIN cards (approved/ + not_passed/), 18 other attempts moved to outputs/rejected/ with reasons; results.csv rows added; badges: Final #1 C11, #2 C01, #3 C08.
- 03:25 Deliverables: outputs/FINAL_RECOMMENDATION.md, ACHARI_BRIEF.md (Nov copy in rejected/), BRASS_NOTE.md, ELECTRICIAN_BRIEF.md, CONFIDENCE.md.
- Blocker logged: tools/codex_quota.sh fails when ~/.codex/archived_sessions is empty (zsh nomatch); suggested fix `setopt null_glob`. Not edited (owner's tool).

## ROUND 2 (10 Dec 2026, owner feedback after final round) — lead: Claude Opus 5.5 (medium)
- Thread had reverted to Fable 5.2 after /compact; moved back to Opus 5.5 medium before any work.
- Owner's new words override FINAL-ROUND.md where they conflict: (1) a square/rectangular carved surround with figure panels (Lakshmi, cows, peacocks, Murugan…) is now WANTED around the installed frame, including on the granite and across the black band above the head — overrides "only additions on the face of the teak head, zero overlap on stone"; (2) the side-light glass/strips must be covered by the design (carved or brass screens behind/over the bars); (3) single-motif leaves (C11 brass panel, C01 medallion) are rejected as "not worth a main door"; the leaf must be richly worked; (4) the arched Tirumala crown (F_D3 sheet C09-style) is disliked → no arched crowns; (5) options are wanted PER PORTION: frame, leaf, side-lights, brass centre pieces, handles.
- Quota 74% used / 26% left at start → one render wave allowed; re-check before the next wave.
- Research done by the lead with web search (no Codex quota) so the remaining Codex quota goes to renders; renders stay on Codex sol, reviews on Astra.
- CLEAN-4 base (prompts/R2_CLEAN-4.txt) started to fix CLEAN-3's wrong granite grain; step LEDs off; placeholder flat leaf.
- CLEAN-4 accepted by lead: outputs/R2_CLEAN-4_v3.png (3 attempts). Steps unlit, plain leaf, structure OK. Flaw: granite still shows small curls (better than CLEAN-3, not the true fine speckle); frame carving/bar spacing drift slightly. imagegen limit after 3 attempts.
- ~03:00 Wave done: 4 option sheets + 6 themes (GL v3, MU v2, KD v3, AL v3, CH v2, DV v3). Lead checks in review_log. Quota now 75% used / 25% left → no further renders until the 13:06 reset today (owner rule). Blind Astra review started (review only).
- 03:10 Astra blind review: none passes; rank MU 9.3/8.7/8.8 > CH 8.8/8.4/9.1 > KD > GL > DV > AL. Lead agrees MU and CH lead; GL kept for a fix as the owner's own reference. Fix prompts written (prompts/R2_FIX_{MU,CH,GL}.txt, parent edits). Gallery: theme R2 added and sorted first; 11 R2 cards, 18 other attempts moved to outputs/rejected/. Renders paused until quota reset 13:06.
- 13:20 Quota reset: 0% used / 100% left (resets Thu 17 Dec 13:12). Three parent-edit fixes started (R2_FIX_MU/CH/GL), Codex sol low.
- 13:45 Fixes back: MU v1 and CH v1 land all fixes; GL v3 hits the attempt limit and still reads as a double door with wrong steps. Blind Astra review of the three started.
- ~14:00 Blind Astra on fixes: CH (Q) 9.2/8.7/9.2 ✅, MU (P) 9.0/8.6/9.1 ✅ — first designs in the whole project to clear the 8.5/8.5/9 bar. GL (R) 8.8/8.1/8.7 ⚠ (still reads as two leaves; steps reversed). Lead agrees. Noted flaws: CH render moved the electrical point left (real box must be kept: flush service hatch or notch); MU side-light feather screens need shallow relief to clear the bars.
- ~14:40 Depth blind Astra: MU evening ✅ 9.2/8.7/9.0; MU close 9.1/8.8/9.0 ⚠ (pull finial changed); CH close 8.8/8.8/9.1 ⚠ (knocker face changed); CH evening 8.7/8.8/9.1 ⚠ (amber floor reflection). Astra depth pick MU; Astra fix-review pick CH. Lead's ruling: #1 CH (has the Lakshmi, cows and peacocks the owner named; higher buildability; one repeatable brass pattern), #2 MU (Murugan theme; best evening view). Published 7 R2 cards + badges; other attempts in outputs/rejected/.

## ROUND 3 (11 Dec 2026, owner message) — lead: Claude Opus 5.5 (medium)
- Owner: "also give zoomed in versions and make it even more 100X better without making that any impact, create in different folder" + "use fable (i'm approving) to review and design inspirations" + simple-but-attractive designs, every possible design for window/side-light, handle and brass, and improve the existing ones.
- Fable 5.2 approved by name in this chat for review + design inspiration only (subagent, low effort per default). Lead stays Opus. Renders stay Codex sol; blind reviews: Fable (owner's new choice) plus Astra as before.
- New folder outputs/R3/ for all round-3 images (owner's words override RUNBOOK "no new folders").
- Zoom views must not change the design ("without making any impact"): edits of the approved parents, detail only.
- 11 Dec: Fable subagent BLOCKED by a local PreToolUse hook ('Token rule: subagents never run on Fable'). Not worked around (owner's own guardrail); inspiration+review brief run on Opus (low) instead → research/round3/INSPIRATION.md. Owner can allow Fable by changing that hook. Quota 7% used / 93% left. Zoom wave started: 5 CH + 5 MU detail views → outputs/R3/.
- 11 Dec: R3 complete. Blind Astra: PLUS_CH 8.8/8.7/9.1 ✅, PLUS_MU 9.0/8.7/9.0 ✅ (both better than parents). Simple: S5 9.1/8.9/9.2 ✅ > S6 ✅ > S4 ✅ > S2 ✅ > S8 ✅ > S1 ⚠ > S3 ⚠ > S7 ⚠. Zooms: only MU pull matches parent exactly; 9 redraw details (published ⚠). All simple designs drifted the camera. Published 25 R3 cards (theme R3 first), other attempts in outputs/R3/rejected/. Summary: outputs/R3/ROUND3_SUMMARY.md. Quota: codex weekly used 8.0% (left 92%), reset

## ROUND 4 (11 Dec): owner asks for 30–50 more designs (Lakshmi-led mixes, other deities, no deity, simple, mixed), glass ideas for the side-lights (bars will be backed by glass), everything pushed to GitHub with a gallery for the carpenter, and freedom for Codex helpers to choose.
- Quota before wave: codex weekly used 8.0% (left 92%).
- GitHub: private repo karthik1117/main-door-designs (private by default: photos of the owner's home). index.html + outputs/all-images.html (every image by round) added; tools/build_all_images.py writes outputs/all-images-data.js (data only).
- New folder outputs/R4/ (same rule as R3). 49 concepts in research/round4/CONCEPTS.md, prompts in prompts/R4/. Every design now specifies side-light GLASS (bars in front), no brass screens. Prompts add a CAMERA LOCK and ONE LEAF line (R3 drift and double-door reads).
- 5 Codex gpt-6.2-sol helpers (low), each may reword a failing prompt within its concept and add ONE bonus design of its own (<ID>x).
- 11 Dec: batch 4 (S01–S10) failed at start: gpt-6.2-sol at capacity; relaunched on gpt-6.1-sol (low).
- 11 Dec: first single 1.2 GB push hit the 30-min background limit (upload ~0.5 MB/s). Re-done as batched commits: docs/prompts/logs/inputs pushed; image folders pushing one commit each.

2026-12-11 R4 design worker: added authorized bonus S99d (prompts/R4/S99d.txt): a single broad recessed panel and plain stepped mouldings, reeded glass, short aged-brass D-pull. It removes medallions, studs and carving to offer a calmer buildable alternative in this highly patterned granite setting. Saved unchanged built-in imagegen output at outputs/R4/S99d_v1.png.
- 11 Dec: R4 complete. 53 images (49 concepts + 4 helper bonuses L99a N99c S99d G99e); Astra blind: 30 PASS. Top: D04 9.4/9.1/9.4, L10, N08, M04, S03, S99d; glass G01/G99e/G02. Batches 1–2 helper runs dropped (websocket) after rendering; lead picked versions. Gallery: R4 theme first (53 cards, badges). Summary outputs/R4/ROUND4_SUMMARY.md. Quota: codex weekly used 11.0% (left 89%).
- 11 Dec: owner said 'make it public'. Checked first: no GPS in images, commit email is GitHub noreply. Repo made public; GitHub Pages on main → https://karthik1117.github.io/main-door-designs/

## CRITIQUE (17 Dec): owner asks for a multi-model critique of the best designs from every angle (dust, maintenance, moisture, summer…) to shortlist and mix on mobile.
- Shortlist research/critique/CANDIDATES.md: 37 doors (R4 passed + L03, R3 passed, FIN C08, R1 MD-01/04/05/11) + 8 glass; numbered sheets. Shared brief research/critique/BRIEF.md.
- Gemini panel via Antigravity Orchestrator (Neon) → 5 Gemini 4 Neon low critics: summer, moisture, dust, maintenance, tradition.
- Codex critics (low): E security/daily use (sol), G build/cost (sol), H facade/timelessness (astra), I mix-and-match (sol), J regret test (astra).
- Quota before: codex weekly used 1% (left 99%).
- 17 Dec: critique merged (10 lenses). Recommendation: #7 L10 Lakshmi crown + framed leaf + plain jamb feet + lever + G2 glass; tracks devotional/showpiece/calm; avoid Chettinad PLUS, Murugan PLUS, L03, D02. Page research/critique/index.html (linked from home). Antigravity reported workers ran on gemini-flash-worker-agy.
- 17 Dec: parts library parts/index.html (top 10 doors, crowns, jambs, leaves, centrepieces, handles; 8 glass) with tap-to-pick recipe codes; thumbnails only.

## 17 Dec 2026: Main Door Design Book
- Owner could not open the link (my reply had a typo: karthik1717). Rebuilt the home page as a phone-first design book modelled on the owner's pooja-room book: Best picks (7 shortlist, also, avoid, best parts, 5 mixes with copyable prompts, full score table), Top 10s and parts with a build-your-own prompt, and every round (552 pictures as phone-sized JPGs in img/ and th/). Old home kept as hub.html. Built by tools/build_book.py with tools/book_template.html. First Pages build errored (duration 0, transient); a re-requested build succeeded.
