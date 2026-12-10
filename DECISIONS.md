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
