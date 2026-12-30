# Build + test plan — v2.1 3-band faceted CPC

Prices: Walmart (ZIP 63026), rechecked 2026-12-29 via Walmart's catalog (Home Depot items: product-page prices). Nothing bought. See ../BOM.csv (root). Full step-by-step manual with figures: [MANUAL.md](MANUAL.md) / [Thermo_Build_Manual.pdf](Thermo_Build_Manual.pdf).

| | Total |
|---|---:|
| Device | $49.71 |
| Test rig | $52.13 |
| **Required total** | **$101.84** (before tax/shipping; kitchen scale owned) |
| + optional 2nd bulb brand | $117.61 |

Tools owned (confirmed 2026-12-29): craft knife, steel ruler, tape measure, cutting mat, scissors, clear + painter's tape, printer (templates), plastic card, gloves, string + nut, books, calculator.

## Build (~5-6 h hands-on + overnight paint, estimate; detail in MANUAL.md)
1. Print `cpc-v2.1-templates-letter.pdf` at **Actual size**. Measure the 10 cm bar. Tape pages together, cut out 5 paper patterns.
2. Stick mirror film onto poster board FLAT first (peel backing gradually, squeegee from the centre with a card). Then trace patterns on the board side and cut. Mirror = concave/inside face.
3. Roll each band, overlap the tab, foil-tape the seam on the OUTSIDE. Bands 2 and 3: tape the two halves together first.
4. Stack bands: bottom edge of each band butts the top edge of the one below; foil tape around the outside joint. Add an extra poster-board hoop over each joint for stiffness.
5. Check: top OD <= 29.5 cm, height <= 29.5 cm, round (measure 2 diameters 90° apart; within 3 mm).
6. Base: two Ø19 cm poster-board discs, mirror film on top with a Ø6 cm hole for the black pad. Funnel bottom edge sits on it, foil-taped.
7. Sleeve: cut a soda can, form it snug on a TEST cup (no spacer, lower 4.5 cm), pre-curl tight, leave the 2 cm overlap free (untaped) so it springs onto the cup, paint the outside flat black only (also a ~6 cm black disc where the cup sits). A 0.5 mm gap would cost ~2.5 °C (docs/COMPETITIVE-REVIEW.md). Sleeve has ~1 cm fold-out tabs at its bottom, foil-taped to the base, centred (no hot glue: the cup area runs hot). Cup must lift straight out.
8. Tape the top rim with foil tape (covers the cut board edge).
9. Rules check: no polystyrene anywhere, nothing touches the water, cup inserts/removes freely, fits 30 cm cube with cup.

## Home lamp setup
- Clamp the lamp to a fixed shelf/table edge, bulb facing down. Set separation by stacking books/boxes under the device: **bulb bottom to the surface the device stands on** = 40/45/50/55 cm. Measure to the bulb glass, not the reflector.
- Centre bulb over the funnel axis (plumb line or ruler).

## Calibration runs
- 100.0 g water (scale) at room temp, test cup into the sleeve, everything at room temp first.
- **Probe runs (12):** TP16W probe tip at the cup centre ~1 cm below the surface (where the supervisor measures; not touching the cup), display + cable outside the funnel, start its count-up timer with the lamp, 15 min. Write down the reading at minutes 10/11/12/13/14/15 (°F, convert later) -> 6 rows in the workbook's Runs tab. 3 runs at each of 40/45/50/55 cm.
- **No-probe runs (2-3):** 10 and 15 min at 50 cm, lift cup out, **no stirring** (supervisor reads the top layer unstirred), read at ~1 cm deep at centre within 1 min, then a ~2.5 cm "deep" reading in Notes. Difference vs probe runs = probe offset.
- Cool down between runs: fresh water, device back to room temp (~10 min; check by hand/probe).
- One 15-min run at 40 cm: check rim/film for scorching or warping, and the sleeve paint (no smell/blistering).
- Optional: repeat 2-3 cells with the 2nd bulb brand to see the bulb shift.

## Event kit
Device + spares (mirror film scrap, foil tape, spare sleeve), printed Table + Prediction worksheet, calculator (Class III), pencil. No phone. Device must be at room temp at impound.
