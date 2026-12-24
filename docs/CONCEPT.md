# Concept — 3-band faceted CPC (v2 picked 2026-12-09; building v2.1)

> **Current build (2026-12-23): v2.1** — radii ×0.98, 29.5 cm tall: 7.84 / 11.74 / 13.71 / 14.52 cm at 0 / 10 / 20 / 29.5 cm (sim 41.4 / 35.3 / 20.5 % at 40 / 50 / 65 cm). Snug soda-can sleeve on the lower 4.5 cm (no spacer), Ø19 base with Ø6 black pad, self-adhesive PET mirror film (no glue). Model gain ~42 / 36 / 31 °C at 40 / 50 / 55 cm, 10 min (`sim/thermal_v3.py`, 100 W lamp output assumed, unmeasured). See [FEASIBILITY.md](FEASIBILITY.md), [COMPETITIVE-REVIEW.md](COMPETITIVE-REVIEW.md) and the [build manual](../build/MANUAL.md). The v2 geometry, sleeve and gain numbers below are kept as history.

## Why v1 was replaced
v1 (5-panel square funnel) was compared only against other square shapes. A follow-up axisymmetric sim (docs/SIM-V1.md, sim/parabolic.py) showed round shapes funnel light in both directions at once, while each flat square wall only redirects one direction. Square shapes lose.

## Comparison (absorbed fraction of lamp's downward output, bulb 40 / 50 / 65 cm, R = 0.88)

| Design | 40 cm | 50 cm | 65 cm | Build |
|---|---:|---:|---:|---|
| Bare cup | 1.8% | 1.2% | 0.7% | — |
| v1 5-panel square | 19.9% | 16.7% | 9.8% | flat panels |
| Straight round cone | 29.6% | 23.8% | 16.5% | 1 flat-cut band |
| Paraboloid | 24.7% | 22.1% | 16.5% | needs a mold — rejected |
| True truncated CPC | 43.3% | 37.8% | 22.3% | curved, needs a mold |
| **3-band faceted CPC** | **42.2%** | **36.7%** | **21.5%** | **3 flat-cut bands** |

The 3-band version keeps ~97% of the true CPC's performance with no curved forming. 4 or 6 bands add <1 point — not worth it.

Robustness, 3-band vs cone (40/50/65 cm): wider lamp beam (cos²) 28.6/23.7/12.7% vs 18.6/14.1/9.7%; reflectance 0.80 37.1/32.4/19.0% vs 25.8/20.8/14.6%. Wins in every case.

## Geometry (v2 — superseded by v2.1 above)
Round funnel, 30 cm tall. Cup sits on the floor in the centre; bottom opening radius 8.0 cm. Node radii (height above floor → radius): 0 → 8.00, 10 → 11.98, 20 → 13.99, 30 → 14.86 cm. Top opening Ø29.7 cm, fits the 30 cm cube.

Each band is a cone frustum that unrolls to a flat annular sector (cut from poster board, line with mylar, close the seam with foil tape):

| Band | Height | Radius bottom → top (cm) | Flat pattern: inner R / outer R (cm) | Sector angle |
|---|---|---|---|---|
| 1 (bottom) | 0–10 cm | 8.00 → 11.98 | 21.7 / 32.4 | 133.0° |
| 2 | 10–20 cm | 11.98 → 13.99 | 60.7 / 70.9 | 71.1° |
| 3 (top) | 20–30 cm | 13.99 → 14.86 | 161.1 / 171.1 | 31.3° |

Band 3 is nearly a cylinder; its flat pattern is a gently curved strip 93.4 cm long (top edge) — easier to mark from the arc formula or by rolling than with a 171 cm string compass. Add ~1.5 cm overlap tab to each seam.

- Floor inside the bottom opening: mylar, except a matte black pad under the cup.
- Cup sleeve: thinnest aluminium sheet that holds shape, high-temp matte black, lower ~4 cm of the cup (water is 3.7 cm deep). Touches the cup only. Sleeve thickness 0.1–0.5 mm changes ΔT by <0.5 K. *(Now: soda-can aluminium, 4.5 cm, snug spring fit; the air gap matters far more than thickness — see COMPETITIVE-REVIEW.md.)*
- Cup drops straight in and lifts out (cup top Ø7.5 cm vs 16 cm opening).
- No lid (costs more light than it saves), no insulation (weak lever).

## Expected result (estimate, 2026-12-09 — superseded)
*Current model (thermal_v3, v2.1, snug sleeve): ~42 / 36 / 31 °C at 40 / 50 / 55 cm, 10 min.*

Scaling the thermal model in docs/SIM-V1.md: roughly **35–45 °C gain at 50 cm, 10 min**, assuming 80–100 W of the bulb radiates downward. Unmeasured — real losses rise as the water gets hot, so expect lower. Calibrate on the real lamp first.

## Prediction plan (20 pts)
Home calibration table, same bulb type: gain vs bulb height 40/45/50/55 cm × 10–15 min. Current method: 12 probe runs read every minute 10–15 (probe ~1 cm deep at centre, unstirred, like the supervisor) + 3 no-probe runs for the offset. At the event: predicted = announced start temp + table gain.

## Practical notes
- No polystyrene (Missouri). Poster board + self-adhesive mirror film + foil tape + soda-can aluminium + flat black paint.
- At 40 cm the top rim is 10 cm under the bulb — run a full 15 min test, check for scorching.
- Mylar wrinkles hurt reflectance: ~~glue it flat (spray adhesive or thin glue)~~ superseded — self-adhesive PET mirror sheet laid on flat board before cutting/rolling, no glue.
