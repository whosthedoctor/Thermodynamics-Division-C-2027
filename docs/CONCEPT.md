# Concept v0 — reflective funnel + black cup sleeve

## Idea
The lamp shines down. A bare cup only catches the light that happens to land on a ~6–7 cm circle. Instead, make the whole 30 × 30 cm top of the allowed cube an opening, and line a funnel with a reflector so light landing anywhere in that 30 × 30 cm square gets bounced down onto the cup. The cup sits in a black sleeve so light hitting its sides turns into heat right against the water.

## Geometry (from the sim's best case)
- Square opening 30 × 30 cm at the top (device height 30 cm, the max).
- Straight square pyramid funnel, foil/mylar lined, narrowing to a 16 × 16 cm well.
- Well: 2 cm tall vertical reflective walls; cup sits on the floor at the bottom.
- Floor around the cup: reflective.
- Cup holder: thin black sleeve matching the cup's taper (cup is a frustum, ~5.5 cm bottom, ~7.5 cm top, 10 cm tall), touching the cup's outside only. Water is only ~3.7 cm deep, so the sleeve only needs to be dark up to ~4 cm.

## Simulated result (sim/raytrace.py, assumptions inside)
Fraction of the lamp's downward radiant power absorbed by the water/cup:

| Bulb height (cm) | 40 | 45 | 50 | 55 | 60 | 65 |
|---|---|---|---|---|---|---|
| Bare cup on table | 1.8% | 1.4% | 1.1% | 0.9% | 0.8% | 0.7% |
| Funnel (R = 0.88) | 11.9% | 10.7% | 9.6% | 8.6% | 7.7% | 7.0% |

Roughly **6–10× a bare cup**. The ratio holds when the reflectance (0.80–0.95) and the lamp's beam width are changed; the absolute numbers depend on the lamp model, which is a guess until measured.

## Not modelled yet (next steps)
- Heat loss from the cup (convection, re-radiation) — a clear film lid over the well should cut convection.
- Thermal mass of the sleeve (thin metal = fast; thick = steals heat).
- Real lamp beam pattern — measure with the actual clamp lamp.
- Prediction: build a calibration curve (temp gain vs bulb height and heating time) from test runs; this is 20 of the 100 points.

## Materials thinking (prices are rough estimates, not checked)
- Cardboard or thin plywood body (no foam board — polystyrene core).
- Mylar emergency blanket or aluminium foil tape as reflector.
- Thin aluminium sheet, painted high-temp matte black, for the sleeve.
- Testing gear (not part of the device, but needed for calibration): a clamp lamp with metal reflector, a 125 W clear heat lamp bulb, a 0.1 °C digital thermometer, a 100 mL measuring cup, 9 oz party cups.
