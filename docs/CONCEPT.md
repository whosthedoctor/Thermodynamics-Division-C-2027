# Concept v1 — 5-panel faceted reflector funnel (current pick)

## Planning summary
1. **What scores:** device = 50 of 100 points. 30 = temperature gain vs best team, 20 = prediction accuracy.
2. **Where the energy goes:** the lamp is fixed. The only lever is how much of its light lands on the cup. A bare cup catches ~1–2%. Everything else is secondary.
3. **Heat loss check:** lumped model (100 g water + ~20 J/K cup). Going from loss UA 0.15 → 0.30 W/K only drops gain ~10% over 10–15 min. So insulation is a weak lever; optics is the strong one. Don't spend money/mass on insulation.
4. **Ideas compared (ray trace, sim/):**

| Option | Absorbed fraction, bulb 40 / 50 / 65 cm | Notes |
|---|---|---|
| Bare cup on table | 1.8% / 1.1% / 0.7% | baseline |
| Bare cup on 20 cm stand | 7.1% / 3.2% / 1.4% | free but weak |
| Straight pyramid funnel | 13.0% / 10.0% / 7.0% | 4 flat panels |
| 3-panel faceted funnel | 14.3% / 15.8% / 10.7% | best at States heights 50–55 |
| **5-panel faceted funnel** | **19.9% / 16.7% / 9.8%** | **best at Regionals heights 40–50** |
| Clear film over the top | costs ~9% of the light | convection saving is smaller than that → rejected |

5. **Robustness (5-panel):** still the best of the three under reflectance 0.80, a wider lamp beam, a smaller lamp source, and the lamp 2 cm off-centre (≤2% change).

## Pick: 5-panel faceted funnel
Square, 30 × 30 cm opening at the top, device 30 cm tall. Each of the 4 walls is one strip scored into 5 flat panels (cardboard + mylar). Measured from the cup floor:

| Panel (bottom → top) | Bottom width (cm) | Top width (cm) | Slant height (cm) |
|---|---|---|---|
| 1 | 8.4 | 15.6 | 6.9 |
| 2 | 15.6 | 19.4 | 6.2 |
| 3 | 19.4 | 21.0 | 6.0 |
| 4 | 21.0 | 29.4 | 7.2 |
| 5 | 29.4 | 30.0 | 5.9 |

Profile nodes (height above table, half-width): (0.6, 4.2) (6.5, 7.8) (12.4, 9.7) (18.3, 10.5) (24.1, 14.7) (30.0, 15.0).

- Cup sits on a 0.6 cm floor in an 8.4 × 8.4 cm well; cup bottom is Ø5.5 cm, so it drops in and lifts out easily.
- Black sleeve: thin aluminium (~0.3 mm, ~13 J/K — small vs ~440 J/K of water + cup), painted high-temp matte black, covering the cup's lower ~4 cm (water depth is 3.7 cm). Touches the cup only.
- Floor around the cup: mylar.

## Expected result (estimate)
Assuming ~80–100 W of the lamp's output goes downward as radiation (unmeasured): **~15–22 °C gain at Regionals (10 min, 40–50 cm)**. Real number comes from testing.

## Prediction plan (20 pts)
Build a calibration table at home with the same bulb type: gain vs bulb height (40/45/50/55 cm) × time (10–15 min), 3 runs each. At the event: predicted final = announced start temp + table gain (interpolate). Bring the table (allowed: prepared graphs/tables).

## Practical notes
- No polystyrene anywhere (Missouri). Cardboard body, mylar emergency blanket, aluminium sheet, high-temp paint, glue.
- At 40 cm the top rim is 10 cm under the bulb: keep mylar facing up there; check the rim doesn't scorch in a 15 min test.
- Must be at room temp at impound: cardboard/mylar is low thermal mass, fine.
