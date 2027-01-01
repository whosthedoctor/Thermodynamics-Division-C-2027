# Decision log

Big design decisions, newest at the bottom. Each entry: date, decision, why, alternatives rejected.

## 2026-12-09 — Project set up
- Repo created for the 2027 Thermodynamics C build event.
- Constraint: total budget under $200, ideally much less.
- Rule basis: 2027 Div C manual pp. C57–C59 + Missouri polystyrene ban (see docs/RULES.md).

## 2026-12-09 — Concept v0 proposed: reflective funnel + black cup sleeve (PROPOSED, not yet approved)
- Why: a bare cup only intercepts ~1–2% of the lamp's downward output in the sim; a 30 × 30 cm reflective funnel raises that to ~7–12% (6–10×) across all allowed bulb heights (40–65 cm).
- Uses the full 30 cm cube height and width because the opening area is what collects light.
- Alternatives not chosen yet: raising the cup on a stand (only helps 2–4× and fights the 30 cm height limit), parabolic/compound-parabolic reflector (better in theory, harder to build — worth simulating next).
- No polystyrene anywhere (banned in Missouri).

## 2026-12-09 — Concept v1 picked: 5-panel faceted reflector funnel (replaces v0 straight funnel)
- Why: ray trace with the wall profile optimised as flat panels. 5 panels absorb 19.9% / 16.7% / 9.8% of the lamp's downward output at bulb 40 / 50 / 65 cm, vs 13.0% / 10.0% / 7.0% for the straight funnel. Best at Regionals heights; stays best under lower reflectance, wider lamp beam and a 2 cm off-centre lamp.
- Flat panels (not a curved parabola) so it can be built from scored cardboard strips + mylar.
- Rejected: 3-panel (better only at 55+ cm), straight funnel, cup on stand, clear film over the opening (loses ~9% light for a smaller convection saving), insulation (gain changes only ~10% when losses double).
- Prediction: home calibration table of gain vs bulb height and time with the same bulb type.
- Status: design pick; not built, nothing bought. Lamp model still a guess — first real test calibrates it.

## 2026-12-09 — Concept v2 picked: 3-band faceted CPC (replaces v1 5-panel square)
- Correction: v1 only compared square shapes. Axisymmetric sim (docs/SIM-V1.md) shows round funnels beat square ones because a flat square wall only redirects light in one direction.
- Pick: compound parabolic concentrator approximated by 3 stacked cone frusta (radii 8.00 / 11.98 / 13.99 / 14.86 cm at 0 / 10 / 20 / 30 cm). Each band unrolls flat → no mold.
- Sim: 42.2 / 36.7 / 21.5% absorbed at bulb 40 / 50 / 65 cm vs v1 19.9 / 16.7 / 9.8% and straight cone 29.6 / 23.8 / 16.5%. Wins under wider lamp beam and lower reflectance too.
- Rejected: paraboloid (worse than a cone and needs a mold), true curved CPC (only ~1 point better than 3 bands, needs a mold), 4+ bands (<1 point), clear lid (loses ~1 K), insulation.
- BOM draft in docs/SIM-V1.md: device ~$47, test rig ~$48, ~$95 total (some prices unverified). Nothing bought.
- Status: design pick; not built. Lamp model unmeasured — first test calibrates.

## 2026-12-09 — 3D comparison diagram added (no design change)
- viz/design-comparison-3d.html (Three.js) + docs/design-comparison.png: v1 square, paraboloid, straight cone and the 3-band CPC side by side with real ray paths from the sims (bulb 50 cm, sim/record_paths.py).
- Sampled entering rays reaching the cup: square 35%, paraboloid 42%, cone 43%, 3-band CPC 67%. The rest bounce back out the top. Confirms the v2 pick.

## 2026-12-09 — Prediction method settled: calibration workbook (not a new design)
- Prediction (20 pts) gets its own workbook, not just a table in CONCEPT.md: tabs Prediction / Runs / Table / Sim prior / How to use.
- Method: 3 runs per bulb-height x heating-time cell (40/45/50/55 cm x 10-15 min = 72 runs; do the Regionals cells first: 40/45/50 cm, 10 min). Table takes the mean gain per cell; Prediction bilinearly interpolates between the nearest heights and times.
- Each run logs bulb brand/model, height, time, start water temp, room temp, final temp; gain = final - start.
- Until a cell has measured runs, Prediction falls back to the sim estimate (true-CPC thermal model, 100 W downward assumed, interpolated between 40/50/65 cm x 10/15 min) and says so in the Source row. Sim numbers must never be brought as the prediction.
- Biggest prediction risk is a different bulb brand than the calibration bulb: test two brands at home if possible.
- Workbook: prediction/Thermo-C-2027-Calibration-Prediction.xlsx. Rules allow notes on PAPER only (no phone), so the filled Table is printed and the lookup is done by calculator at the event. Announced bulb wattage (100–125 W allowed) scales the gain proportionally — approximate; calibrate a 100 W bulb too if possible. Nothing built or bought.

## 2026-12-09 — Feasibility review (proposals, pending John)
- docs/FEASIBILITY.md. v2 as drawn is too tight for the 30 cm cube once board + tape + base are added.
- Proposed v2.1: radii x0.98, height 29.5 cm (7.84/11.74/13.71/14.52 cm at 0/10/20/29.5). Sim 41.4/35.3/20.5% vs 42.2/36.7/21.5% at 40/50/65 cm. Small cost, guaranteed fit.
- Panels: bottom band whole, middle + top bands split in halves (5 pieces) to fit 22x28 in board; full-size tiled templates instead of compass arcs.
- Reflector: thick metallised PET or adhesive mirror film instead of emergency blanket (wrinkles).
- Sleeve fixed to base, ~0.5 mm oversize.
- Calibration: probe-in-water home runs logged every minute -> 12 runs instead of 72, plus a few no-probe runs for offset.

## 2026-12-09 — Everything-needed plan (build/BUILD.md, proposals pending John)
- Reflector: self-adhesive PET mirror sheet (TSV 19.7x39.4 in, Walmart $10) instead of mylar + spray glue — no glue step, flatter.
- Sleeve: soda-can aluminium formed on a real test cup with a 0.5 mm spacer (cup sizes vary; no fixed template).
- Home lamp height set by stacking the device on books, not a stand.
- Calibration logging: DS18B20 probe on John's ESP32 (build/probe_logger/, compiles), home only.
- BOM (Walmart, 2026-12-09): device $45.86 + rig $59.11 = $104.97 before tax; +$15.99 optional 2nd bulb. Not bought.
- Templates: build/cpc-v2.1-templates-letter.pdf (17 Letter pages, 1:1).

## 2026-12-10 — Root BOM.csv
- Added BOM.csv at repo root (same content as build/BOM.csv). Walmart prices rechecked 2026-12-10, all in stock: device $45.86 + rig $59.15 = $105.01 before tax; +$15.77 optional 2nd bulb ($120.78). Changes vs 12-09: clamp light $23.00->$23.69, Feit bulb $12.95->$12.30, Satco $15.99->$15.77. Not bought.

## 2026-12-10 — No ESP32: manual probe thermometer
- John has no ESP32 right now. DS18B20 + ESP32 logger replaced by ThermoPro TP-16 wired probe thermometer (Walmart $18.99, 1° resolution, ±1 °C, 40 in cable): read by hand at minutes 10–15 of each 15-min run. Same 12-run plan. build/probe_logger/ kept for later but not required.
- BOM now $116.01 required before tax (rig $70.15); $131.78 with optional bulb.

## 2026-12-10 — Workbook rebuilt for TP-16 manual readings
- Runs tab is now one row per 15-min run (12 probe + 3 no-probe), readings entered in °F at minutes 10–15; the sheet converts to °C gains. TP-16 reads whole °F, 1 °F = 0.56 °C.
- New Gains tab expands each run into (height, time, gain, method) rows; Table means/counts average probe runs only, so no-probe runs can't pollute calibration.
- Runs col N shows the probe offset for no-probe runs vs the probe Table mean.
- Prediction tab: each bracketing corner now uses the measured value if present, else the sim prior for that corner (was all-or-nothing fallback to sim). Source row now reads Measured / Mixed / SIM ESTIMATE. Verified in LibreOffice with synthetic 50 cm data: Table 44.44/47.22/50.00/52.22/54.44/56.67 °C, 52 cm interpolates to 42.71 °C.
- How to use rewritten for the TP-16 procedure.

## 2026-12-23 — Building v2.1 + build manual
- Building **v2.1** (radii x0.98, 29.5 cm tall: 7.84/11.74/13.71/14.52 cm at 0/10/20/29.5) because v2 as drawn breaks the 30 cm cube once board, tape and base are added.
- BOM rechecked (Walmart, ZIP 63026, 2026-12-23): device $41.59 + rig $70.84 = **$112.43 required** before tax/shipping; **$128.20** with optional Satco bulb. Not bought.
  - ThermoPro TP-16 black (606363294) OUT OF STOCK -> TempPro TP16W red (456438921, $19.99, in stock).
  - Clamp light $23.69->$23.73, Feit bulb $12.30->$12.95, scale $9.99->$8.99; rest unchanged.
- Dropped the low-temp mini glue gun ($4.27): the cup area is the most irradiated spot and water can approach ~60 °C, so low-temp glue may soften. Sleeve now has ~1 cm fold-out tabs at its bottom, foil-taped to the base (also easy to disassemble for a materials check).
- Base: two Ø19 cm poster-board discs (was ~17 cm) for a wider taping lip; mirror disc has a Ø6 cm hole where the black pad is painted (spray paint sticks poorly to PET film).
- Added build/MANUAL.md + build/manual/ figures (rendered from the v2.1 numbers by figs.py) and build/Thermo_Build_Manual.pdf (10 pages).


## 2026-12-23 — Kitchen scale owned
John already has a kitchen scale, so R4 is $0. Required total $103.44 before tax/shipping ($119.21 with optional bulb).

## 2026-12-23 — Cheaper flat black paint
Swapped Rust-Oleum 2X Ultra Cover ($6.98) for Rust-Oleum Quick Color flat black ($2.94, oil-based, rated for metal). Only ~0.1 sq ft gets painted, so the cheaper can does the same job. Required total $99.40 before tax ($115.17 with optional bulb).

## 2026-12-23 — Competitive review: snug sleeve + event-matched calibration
Asked to make it a winnable design without spending money for no benefit. Full write-up: docs/COMPETITIVE-REVIEW.md. New model: sim/thermal_v3.py (sleeve node, evaporation, base conduction); light split: sim/hits_v21.py.
- **Sleeve now snug** (no 0.5 mm paper spacer): formed on the cup with one tight paper turn, pre-curled tight, 2 cm overlap left free (3 tabs by it untaped), inside unpainted, 4.5 cm tall. Model: +2.6 °C at 50 cm/10 min (+3.2 at 40 cm; +3.2–3.9 at 15 min). $0.
- **Calibration matches the supervisor** (national FAQ: top layer near centre, no stirring): probe ~1 cm deep at centre; no-probe runs unstirred, read at ~1 cm plus a ~2.5 cm "deep" reading in Notes. Protects the prediction score. $0.
- **No lid confirmed** with evaporation modelled: −1.9 to +0.6 °C depending on fogging.
- **Paint kept** (Quick Color, not high-heat): snug sleeve runs ~73 °C at 50 cm/10 min, ~94 °C worst case; added a paint check to the 40 cm/15 min run. Repaint with high-heat black only if it fails.
- Proposals left for John: better film (unverified), lid A/B, mirror vs black pad. BOM unchanged: $99.40 required before tax/shipping.

## 2026-12-23 — Repo brought up to date + new device diagram (no design change)
- New overall diagram `Images/device-diagram.png` (script `build/manual/device_diagram.py`): v2.1 funnel to scale, snug sleeve, Ø19 base with Ø6 pad, cup, lamp with the 40–65 cm height range, 30 cm cube; sample rays are real 2D traces off the drawn walls. Embedded at the top of README.
- README rewritten around the current design, status, totals ($99.40 / $115.17) and file links.
- CONCEPT / FEASIBILITY / SIM-V1: current-state banners added; v2 geometry, 0.5 mm oversize sleeve, glue/mylar, old BOM and old gain numbers marked superseded (history kept). RULES: national polystyrene change + FAQ clarifications (top-layer unstirred reading, nothing taped/clipped to the cup).
- Workbook "Sim prior" refreshed to thermal_v3, snug sleeve (e.g. 41.6 / 38.6 / 35.9 / 30.9 °C at 40 / 45 / 50 / 55 cm, 10 min; was 53.0 / 49.7 / 46.4 / 40.1 from the old true-CPC model). Lamp output still unmeasured; measured runs replace it. Formulas rechecked in LibreOffice. How-to tab now names the TP16W.
- BOM tool rows: dropped "spacer" and "spoon/stirring" (no longer used). Manual changelog line fixed (scale owned, paint swap, step ref). How-it-works viz text: sleeve 4.5 cm, snug. Lid test / better film / pad A/B remain proposals, not adopted.


## 2026-12-23 evening — Home Depot swaps + high-heat paint (John's choice)
- R1 clamp light: Bayco SL-300 $23.73 (Walmart) -> HDX 8.5 in 150 W HDX85W150 $15.98 (Home Depot), same spec.
- R2 bulb: same Feit 125R40/1 clear 120 V, $12.95 Walmart -> $9.98 Home Depot.
- D4 paint: Quick Color $2.94 -> Rust-Oleum Specialty High Heat flat Bar-B-Que Black $6.98 (Home Depot), removes the paint-failure risk at ~94 °C worst case.
- Totals: device $41.59, rig $51.13, required **$92.72**, with optional bulb $108.49. Amazon not checked (blocks AI agents). Home Depot has no PET mirror sheet or 22x28 poster board; those stay Walmart.

## 2026-12-29 — Readiness recheck: sandpaper added, tools confirmed (John's choice)
- Full recheck of BOM, geometry, cutting layouts, cube fit and rules: no design change.
- Added **D6 Gator 180/220 sandpaper combo $6.82** (Walmart 229381914). The can's coating is glossy and Rust-Oleum says to scuff glossy metal with 180–220 grit before High Heat paint; manual sleeve step 6 now says to sand with 220 first. John had none.
- Price moves (Home Depot product pages; store stock not rechecked): clamp light $15.98 -> $16.98, High Heat paint $6.98 -> $8.28. Walmart items unchanged and in stock.
- John confirmed all tools T1–T8 owned, has AAA batteries for the TP16W, and has a lamp mount for 40–55 cm.
- Totals: device $49.71, rig $52.13, required **$101.84**, with optional bulb $117.61. Nothing bought.
- Still to do after parts arrive: measure a cup against the rule size; calibration runs before trusting the prediction table.

## 2026-12-29 (later) — Home Depot items priced at the nearest store (John's choice)
- Nearest Home Depot to Fenton: Sunset Hills #3007 (10890 Sunset Hills Plaza). In stock there ~10:38 PM: clamp light $15.98 (7), Feit bulb $9.98 (5), High Heat paint $6.98 (17), 3M Pro Grade 220-grit 6-pack $6.98 (37).
- D6 sandpaper switched from Walmart-shipped Gator ($6.82) to the in-store 3M pack so it's picked up with the lamp, bulb and paint.
- Totals: device $48.57, rig $51.13, required **$99.70**, with optional bulb $115.47. Poster board and cups also stocked at the local Walmart store; mirror, foil tape and TP16W ship (Jan 2–4). Nothing bought.

## 2027-01-01 — Probe thermometer owned, 2nd bulb dropped (John's choice)
- John already has a probe thermometer, so the TP16W (R3, $19.99) is $0. It must read to 0.1° and sit at the cup centre ~1 cm below the surface.
- John doesn't want the optional Satco 2nd bulb (O1, $15.77); removed. The home Feit bulb is the only calibration bulb, so a different supervisor bulb stays the biggest prediction risk.
- Totals: device $48.57, rig $31.14, required **$79.71** before tax/shipping. Nothing bought.
