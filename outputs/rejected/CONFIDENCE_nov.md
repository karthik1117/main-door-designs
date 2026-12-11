# Confidence and site handoff

The gallery contains **91 published cards**. Astra marked **81 Passed** and **10 Not passed**. It includes all 12 entrance systems and their day, close, night, door-only and detail views, plus the two cleaned bases, stone, side-light and lock studies, and the shortlist’s finished-wall and lighting views. The gallery also links **104 other attempts**. [Open the gallery](gallery.html)

## What was checked by eye

A fresh blind review covered all 91 published images at full size. Reviewers checked the single teak leaf and lock where shown, both barred side-lights in wider views, the entrance’s position near the right end of the wall, the asymmetrical trim and the crown’s termination at the concrete beam. The review also checked visible carvings and deity placement, including the viewer-facing order of the Tirumala symbols where legible: discus on the left, namam in the middle and conch on the right. Details outside each crop could not be judged.

Several confidence retries picked up Gaja Lakshmi wording from a reused prompt. Astra rejected those mismatched images and the gallery preserves them under Rejected attempts. The selected MD-01 close view shows the revised carvings and simpler plain foot blocks. It omits the black surround, so use the dedicated G1 study for how the proposed black granite reads. Use the granite brief to size and detail the pieces. [G1 stone study](approved/G_G1.png) · [Granite brief](GRANITE_NOTE.md)

Headless Chrome opened the gallery and decoded all **201 distinct image files** across 321 references, with zero failures. It displayed all 91 published cards, all 104 archived alternatives and six badges. The gallery HTML matched its original file hash. [Final screenshot](../research/screens/gallery-final.png) · [Health checks](../logs/health.md)

## Images marked Not passed

These are the final gallery labels and Astra’s recorded reasons.

| Image | Reason |
| --- | --- |
| [V1_MD-02](not_passed/V1_MD-02.png) | Crown projects beyond the casing at the beam, stepped granite is absent, and avatars are in the crown instead of high on the pillars |
| [V1_MD-07](not_passed/V1_MD-07.png) | Six crown medallions, seated Lakshmi and one deity per pillar instead of the specified Ashta Lakshmi arrangement |
| [V1_MD-09](not_passed/V1_MD-09.png) | Yali face inward and straight bars replace the black lattice |
| [V2_MD-03](not_passed/V2_MD-03.png) | Black surround differs from G0 and the kadi sits entirely on the door leaf with no jamb keeper |
| [V5_MD-12](not_passed/V5_MD-12.png) | The crown adds Tirumala symbols and the kadi’s fixed jamb keeper is not resolved |
| [V5_MD-08](not_passed/V5_MD-08.png) | The key cylinder appears on the narrow door edge where it would be inaccessible with the leaf shut |
| [V3_MD-02](not_passed/V3_MD-02.png) | The crown projects outside the casing at both ends, including into the right beam junction. Avatars sit in the crown instead of the pillars |
| [V3_MD-04](not_passed/V3_MD-04.png) | The right crown tip still projects beyond the casing toward the beam junction |
| [V3_MD-07](not_passed/V3_MD-07.png) | Six lotus medallions and seated central Lakshmi are visible, with one figure per pillar instead of two |
| [V3_MD-09](not_passed/V3_MD-09.png) | Both yali still face inward toward the lotus and straight bars replace the lattice |

## Measure before the achari cuts

Use inches in [measurements.json](../measurements.json). Record the measured values, mark them as `MEASURED` and rerun the drawing script. The approximately 6 ft unit width, roughly 6½–7 ft height, 6–8 in right return and around 3 ft above the unit are estimates. Confirm all dimensions shown in red in the drawings.

1. Measure the clear passage width and height with the leaf open to its usable position. Aim for at least **900 mm (about 35½ in) clear**. A nominal 36 in leaf still needs room for the stops, hinge and opened leaf.
2. Measure the existing timber unit’s overall width and height, outside edge to outside edge, and the masonry opening behind it.
3. Measure each side-light’s clear width separately. Check whether about 13 in side-lights and a roughly 32 in leaf can be retained, or whether about 11 in side-lights allow a nominal 36 in leaf. Confirm actual clear passage after choosing the layout.
4. Measure from the existing unit’s right edge to the end of the wall. Check the right casing, crown termination and any stone return together at full size.
5. Measure from the unit top to the verandah ceiling and separately to the underside of the concrete beam on the right. Record the beam’s position relative to the casing. Confirm the available headroom for the crown and its fixtures.
6. Set the finished verandah floor datum and measure its difference from the existing concrete sill. Use those levels to establish the final granite padi height, bedding and door undercut.
7. Measure the wall thickness and existing timber rebates and jambs. Confirm leaf thickness, hinge capacity, strike mounting, grille anchoring, glazing clearances and the swing before selecting hardware.

The current site photos show location and shape. The fit, measured clear width, frame condition, actual teak stain and granite sheen require on-site checks or physical samples. The cut sizes and fit remain provisional. [Owner’s measurement sheet](../OWNER_TO_MEASURE.md)

## Decisions still open

- Choose the entrance system and the amount of carving after an in-place outline check at the beam and corner.
- Decide whether to retain the installed inner frame and sound iron rods and add an outer casing, crown and new leaf, or replace the frame. Set the passage width, then the side-light widths and glass.
- Confirm the hinge side and inward swing on site. Select a keyed brass mortise or a suitable digital lock, verify the lock fittings and battery or power plan, and choose a viewer or video doorbell.
- Select G0–G6 after seeing a physical stone sample beside the planned wall finish. Confirm the black padi, left and top pieces, right termination and the final sheen.
- Compare honey and reddish teak stain samples in daylight against the grey wall, the stone and the pooja frame. Approve the actual finish.
- Set the lantern and crown light locations, access and controls before plaster, stone and carpentry are closed up. [Electrician’s brief](ELECTRICIAN_BRIEF.md)

Optional site photo for any later close render: stand roughly 10 ft in front of the door, hold the phone level at chest height, and include the whole unit, about 3 ft of wall at the left, the wall end at right and the ceiling edge in daylight. Save it as `inputs/R0_NEW_front_door_straight.jpg`.

[Recommendation](RECOMMENDATION.md) · [Achari’s brief](ACHARI_BRIEF.md) · [Astra review log](../logs/astra_reviews.md) · [Health checks](../logs/health.md)
