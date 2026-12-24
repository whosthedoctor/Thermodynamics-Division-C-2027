# Build feasibility review — Concept v2 (2026-12-09)

Status (2026-12-09): review + proposed changes. Nothing built or bought.

> **Outcome (updated 2026-12-23):** adopted — v2.1 geometry (§1), 5-piece split + printed templates (§2), self-adhesive PET mirror sheet (§3), poster-board hoops at the joints (§4 option A), sleeve fixed to the base (§5), probe-in-water calibration, 12 + 3 runs (§7). **Superseded:** the ~0.5 mm oversize sleeve in §5 — the sleeve is now snug with an untaped spring overlap (a 0.5 mm gap costs ~2.6 °C at 50 cm in `sim/thermal_v3.py`; see COMPETITIVE-REVIEW.md). Calibration now reads ~1 cm deep at centre, unstirred, like the supervisor.

## 1. 30 cm cube margin — TOO TIGHT as drawn
v2 top diameter 29.72 cm is the *reflector* surface. Board (~0.5 mm) + seam tape on the outside push the OD to ~29.9–30.0 cm, and any base/floor sheet under the funnel adds height over 30.0 cm. One bad measurement at impound = construction violation (TS/PS x0.7).

Proposal v2.1: scale radii x0.98 and cut height to 29.5 cm (leaves room for a ~3 mm base). Sim (sim/feasibility_trim.py, same lamp model, R=0.88):

| Version | radii (0/10/20/top cm) | 40 cm | 50 cm | 65 cm |
|---|---|---:|---:|---:|
| v2 (30.0 tall) | 8.00/11.98/13.99/14.86 | 42.2% | 36.7% | 21.5% |
| v2.1 (x0.98, 29.5 tall) | 7.84/11.74/13.71/14.52 | 41.4% | 35.3% | 20.5% |

Cost ~1.4 points of absorbed share at 50 cm (~4% relative). Worth it for a guaranteed pass. Target measured OD <= 29.5 cm.

## 2. Flat patterns vs sheet size (v2.1)
| Band | Pattern Ri/Ro (cm) | Sector | Whole piece | Split |
|---|---|---:|---|---|
| Bottom 0–10 | 21.6 / 32.3 | 130.8° | 58.8 x 23.3 cm — fits a 22x28 in (56x71 cm) poster board lengthwise | none |
| Middle 10–20 | 60.7 / 70.9 | 69.6° | 80.9 x 21.1 cm — too long | 2 halves, 42.4 x 13.0 cm each |
| Top 20–29.5 | 161.4 / 170.9 | 30.6° | 90.2 x 15.2 cm — too long | 2 halves, 45.5 x 11.0 cm each |

5 pieces, 5 vertical seams, ~2 poster boards. Arcs of radius 60–171 cm can't be drawn with a compass: print full-size tiled templates instead.

## 3. Reflector quality — biggest performance risk
Sim assumes 0.88 *specular*. Emergency-blanket mylar (~12 µm) wrinkles when glued to board; at R=0.80 the 50 cm result drops 36.7% -> 32.4%. Use thicker metallised PET (2 mil "grow-room" mylar) or self-adhesive mirror/chrome film, laminated flat BEFORE rolling. Prices unverified.

## 4. Rigidity / repeatability (matters for prediction)
Poster-board frusta joined only by tape can oval and sag. Options:
- A (cheapest): stiffer board (chipboard / box cardboard) + foil tape seams + outside paper hoops at the 10 and 20 cm joints.
- B: 3D-printed base disc with cup locator + two printed joint hoops (diameters ~23.5 and ~27.4 cm; the larger one prints as 2 halves on a 256 mm bed). PETG preferred over PLA near the lamp.
- Full printed shell: ~2,320 cm² lateral area, ~350 g at 1.2 mm wall, but ~10 segments (bed limit 256 mm) and many hours. Not recommended.

## 5. Cup handling
At the cup rim height (z=10) the funnel radius is 11.7 cm vs cup rim radius 3.75 cm -> ~8 cm finger gap. Cup can be lowered/lifted by its rim in the 1-min windows. Sleeve should be FIXED to the base (cup lifts out clean; a slip-on sleeve would have to be pulled off the cup before measurement). Cup size varies (2.9–3.0 in mouth), so make sleeve ~0.5 mm oversize. Contact loss vs a tight fit is unmeasured — test once. *(Superseded 2026-12-23: snug spring-fit sleeve, untaped overlap absorbs cup variation; 3-cup fit check in the manual.)*

## 6. Heat / scorch — low risk
Rim at bulb 40 cm is ~10.5 cm below and ~14.5 cm off-axis (~54° off the beam axis); modeled irradiance there is small (order 0.02–0.1 W/cm²). Still do one 15-min run at 40 cm and check the rim.

## 7. Calibration workload — the real feasibility problem
Workbook plan = 72 runs x (10–15 min heat + cooldown) ≈ 30 h. Proposal: at HOME only, put a thermometer probe in the water and log every minute 10–15 during one 15-min run -> one run fills all six time columns. 4 heights x 3 repeats = 12 runs (~5–6 h). Do 2–3 no-probe runs (read after lifting the cup, like the event) to measure the probe offset. Probes are banned in the competition device, not in home testing.

## Build effort estimate
Board version: ~3–4 h (templates, laminate film, cut, roll, seam, base + sleeve, paint cure overnight). Estimate, not measured.
