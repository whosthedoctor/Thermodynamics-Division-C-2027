# Competitive review — v2.1 (2026-12-23)

Goal: raise the expected score (30 gain + 20 prediction) without spending money that doesn't buy points.

## What's known about the competition
- The 2027 device event is new (old Thermodynamics was keeping hot water hot). No public results or published gains for the new format turned up. The scioly.org wiki and forums returned an "Access Denied" bot page to the text reader, so they were **not read**; the public guides found (e.g. a Division B field guide on neocities) only give generic advice (reflector + black absorber + lid + insulation).
- Our optical design is near the practical limit for the 30 cm cube: at 50 cm about 68 % of the lamp's downward light even enters a 29 cm opening, and v2.1 absorbs 35 % (sim). A simple foil cone absorbs ~24 %, a square foil box ~10 %. Most teams will build something closer to the box/cone. Where strong teams can still beat us: reflector quality, sleeve contact, and calibration.
- Honest status: competitive on paper, unproven. Nothing is built or measured, and the absolute gains rest on an assumed 100 W of downward lamp power.

## Official clarifications that matter (soinc.org Thermodynamics C FAQ, read 2026-12-23)
- The supervisor should measure **the top layer of water near the centre**, probe only as deep as needed. **No stirring, swirling or shaking** before the reading.
- Teams may place something on or around the cup at insertion; **no tape, glue, rubber bands or clips on the cup**, the cup's shape can't be altered, no painting the cup, no water used as thermal paste.
- A lid over the cup may be lifted to insert the cup.
- Polystyrene allowed again nationally (11/23/26), but Missouri's clarifications page (read 2026-12-23) still bans it. We use none.
- Missing impound = one extra construction violation (Virginia posts it; national FAQ answer says the same).

## Weaknesses found and what was done

| # | Finding | Action | Effect (model) | Cost |
|---|---|---|---|---|
| 1 | The sleeve was formed over a 0.5 mm paper spacer. The sleeve catches ~59 % of the absorbed light, and a 0.5 mm air gap (0.35 W/K) holds it ~70 °C above room at 50 cm, so its black outside dumps ~16 % of the absorbed power into the air. | **Changed:** sleeve formed with no spacer, pre-curled tight, overlap left free so it springs onto the cup, inside left bare, 4.5 cm tall. | +2.6 °C at 50 cm/10 min, +3.2 at 40 cm, +3.2–3.9 at 15 min. About +2 TS points if the best team gains ~40 °C. | $0 |
| 2 | Calibration read mid-depth (probe runs) and stirred before reading (no-probe runs). The supervisor reads the top layer unstirred. Light entering the mouth is ~40 % of absorbed and ~65 % of it is absorbed in the top 5 mm, and sleeve-warmed water rises, so the top is warmer than the average. The old protocol would have under-predicted by that difference. | **Changed:** probe at centre ~1 cm deep; no-probe runs unstirred, read at ~1 cm, plus a "deep" ~2.5 cm reading. | Removes a systematic error of unknown size (estimate 1–4 °C ≈ 0.3–1.3 PS points). | $0 |
| 3 | Old model had no evaporation. Added: ~5 % of absorbed power. | Model updated (sim/thermal_v3.py). | Lowers absolute estimates ~2 °C; ranking unchanged. | — |
| 4 | Lid rechecked with evaporation: clear disc on the cup, transmittance 0.90/0.85/0.75 → +0.6 / −0.2 / −1.9 °C. | **Kept no lid.** | Not worth a part. | — |
| 5 | Quick Color paint isn't a high-heat paint. Snug sleeve: ~73 °C at 50 cm/10 min, ~94 °C worst case (40 cm, 15 min); the old loose sleeve would have hit ~115 °C. | **Kept** (single high-heat cans on Walmart online are $18–29 from third-party sellers). Added a paint check to the 40 cm/15 min run; repaint with high-heat black only if it fails. | — | $0 unless it fails |
| 6 | Rim scorch at 40 cm: modelled irradiance at the rim ~0.02 W/cm², PET film absorbs ~12 % of that. | No change; the 40 cm/15 min check stays. | — | — |
| 7 | Bulb variance (100–125 W allowed). | Already handled: scale by announced W ÷ 125; optional 2nd bulb brand. | — | — |

New model numbers (sim/thermal_v3.py, P_rad_down 100 W assumed, still unmeasured), snug sleeve, 10 min: **~42 / 36 / 31 °C at 40 / 50 / 55 cm** (loose sleeve: 38 / 33 / 29). Calibrate before trusting any absolute number.

## Proposals not implemented (need John or data)
- **Higher-reflectance film** (first-surface aluminised film instead of self-adhesive PET mirror): the sim says R 0.88 → 0.95 adds ~+3–4 °C, but no reflectance data for the cheap options and it means laminating loose film flat. Not recommended without a measured sample.
- **Lid A/B test**: a free clear disc from packaging, one 50 cm run each way. Adopt only if ≥1 °C better on the unstirred top-layer reading.
- **Mirror instead of black pad under the cup**: about 20 % of the mouth light passes through the water to the pad; black keeps that energy but heats from the bottom (mixes the water); mirror sends it back out. Net sign unknown; only worth an A/B if calibration shows a large top/deep difference.
