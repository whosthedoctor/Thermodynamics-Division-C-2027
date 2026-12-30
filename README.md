# Thermodynamics Division C 2027

![Device cross-section: v2.1 3-band mirror funnel, snug black sleeve, base, cup, lamp and 30 cm cube](Images/device-diagram.png)

Device for the build portion of Science Olympiad **Thermodynamics C (2027)**: a passive collector that soaks up heat from the supervisor's heat lamp and warms 100 mL of room-temperature water in a 9 oz party cup.

**Status (2026-12-23):** design final for building, parts list final. Nothing bought, built or measured yet. All performance numbers are model estimates.

## Current design (v2.1)
- **Funnel:** 3-band faceted compound parabolic concentrator, three flat-cut poster-board cone bands lined with self-adhesive PET mirror film. Radii 7.84 / 11.74 / 13.71 / 14.52 cm at 0 / 10 / 20 / 29.5 cm; 29.5 cm tall so device + cup fit the 30.0 cm cube with tape and base.
- **Absorber:** snug soda-can aluminium sleeve on the lower 4.5 cm of the cup, flat black outside, overlap left untaped so it springs onto the cup (no spacer). Fixed to the base with foil-taped tabs (no glue).
- **Base:** two Ø19 cm poster-board discs, mirror on top, Ø6 cm black pad under the cup.
- No lid, no insulation, no foam (Missouri bans polystyrene), no energy source.
- **Model (not measured, 100 W lamp output assumed):** absorbs ~41 / 35 / 30 % of the lamp's downward light and gains ~42 / 36 / 31 °C in 10 min at bulb 40 / 50 / 55 cm (`sim/thermal_v3.py`).
- **Prediction:** home calibration with a probe thermometer read the way the supervisor reads (top layer, centre, no stirring), 12 probe + 3 no-probe runs, lookup table in the workbook, printed for the event.

## What changed on 2026-12-23 ("make it winnable" pass)
- **Snug sleeve:** formed directly on a cup with no spacer, 4.5 cm tall, painted outside only, overlap left untaped so it springs onto the supervisor's cup. The old 0.5 mm gap let the sleeve run hot and lose heat to air. Model: **+2.6 °C** at 50 cm / 10 min (~+2 gain points).
- **Calibration matches the supervisor:** probe tip at the centre ~1 cm deep, no stirring (FAQ: top layer, unstirred). The old stir-and-read method would have predicted ~1–4 °C low.
- **Paint:** Rust-Oleum High Heat flat black (Home Depot $6.98) so the sleeve paint is safe at the ~94 °C worst case.
- **Home Depot swaps (evening 12-23):** HDX 8.5 in 150 W clamp light $15.98 (was Bayco $23.73) and the same Feit 125R40 bulb $9.98 (was $12.95). Total now **$92.72**.
- Earlier the same day: red TP16W thermometer (black TP-16 out of stock), taped sleeve tabs instead of a glue gun, kitchen scale owned.

## What I already have vs. need to buy (2026-12-29)
| Item | Status | Cost | Link |
|---|---|---|---|
| Empty soda cans (2) | **Have** | $0 | — |
| Kitchen scale | **Have** | $0 | [Walmart](https://www.walmart.com/ip/17585319053) |
| Pen+Gear heavyweight poster board, 6-pack | Buy | $5.62 | [Walmart](https://www.walmart.com/ip/895808824) |
| TSV PET mirror sheet ×2 | Buy | $20.00 | [Walmart](https://www.walmart.com/ip/839386267) |
| LuckArrives aluminium foil tape 2 in | Buy | $8.99 | [Walmart](https://www.walmart.com/ip/20437622877) |
| Rust-Oleum High Heat flat black 12 oz | Buy | $6.98 | [Home Depot](https://www.homedepot.com/p/Rust-Oleum-Specialty-12-Ounce-High-Heat-Flat-Bar-B-Que-Black-Interior-Exterior-Spray-Paint-7778830/202315061) |
| HDX 8.5 in 150 W clamp light | Buy | $15.98 | [Home Depot](https://www.homedepot.com/p/HDX-8-1-2-in-150-Watt-Incandescent-Clamp-Light-HDX85W150/333983931) |
| Feit 125R40/1 125 W clear heat bulb | Buy | $9.98 | [Home Depot](https://www.homedepot.com/p/Feit-Electric-125-Watt-BR40-Clear-Reflector-E26-Heat-Lamp-Dimmable-120-Volt-Infrared-Incandescent-Light-Bulb-1-Pack-125R40-1-HDRP/312502108) |
| TempPro TP16W probe thermometer | Buy | $19.99 | [Walmart](https://www.walmart.com/ip/456438921) |
| Great Value 9 oz clear cups, 100 ct | Buy | $5.18 | [Walmart](https://www.walmart.com/ip/13097864793) |
| 3M Pro Grade 220-grit sandpaper 6-pack (scuff the can before painting) | Buy | $6.98 | [Home Depot](https://www.homedepot.com/p/3M-Pro-Grade-Precision-3-2-3-in-x-9-in-Fine-220-Grit-Sheet-Sandpaper-6-Pack-SHTR220-PGP-6T/313353716) |
| **Total to buy** | | **$99.70** before tax/shipping | |
| Optional: Satco 125 W R40 (2nd bulb brand) | Optional | +$15.77 | [Walmart](https://www.walmart.com/ip/50019107) |

Hand tools (craft knife, ruler, tape, printer, etc.) are owned (confirmed 2026-12-29); see the manual's tool list.

## Files
- Build manual (step by step, figures): [build/Thermo_Build_Manual.pdf](build/Thermo_Build_Manual.pdf) · source [build/MANUAL.md](build/MANUAL.md)
- Build + test plan summary: [build/BUILD.md](build/BUILD.md)
- Templates (print at Actual size): [build/cpc-v2.1-templates-letter.pdf](build/cpc-v2.1-templates-letter.pdf)
- Bill of materials: [BOM.csv](BOM.csv) — **$99.70 required** before tax/shipping ($115.47 with optional 2nd bulb). Walmart + Home Depot Sunset Hills store (lamp, bulb, paint, sandpaper), ZIP 63026, checked 2026-12-29; kitchen scale and tools owned.
- Calibration + prediction workbook: [prediction/Thermo-C-2027-Calibration-Prediction.xlsx](prediction/Thermo-C-2027-Calibration-Prediction.xlsx)
- Competitive review (what was changed to score more): [docs/COMPETITIVE-REVIEW.md](docs/COMPETITIVE-REVIEW.md)
- Concept + design comparison: [docs/CONCEPT.md](docs/CONCEPT.md) · feasibility review: [docs/FEASIBILITY.md](docs/FEASIBILITY.md) · sim write-up: [docs/SIM-V1.md](docs/SIM-V1.md)
- Rules summary + sources: [docs/RULES.md](docs/RULES.md)
- Design decisions (logged as they're made): [DECISIONS.md](DECISIONS.md)
- Sims: [sim/](sim/) (`feasibility_trim.py` v2.1 optics, `hits_v21.py` light split, `thermal_v3.py` current thermal model). Diagram script: [build/manual/device_diagram.py](build/manual/device_diagram.py)

## Next
Buy parts → build (~5–6 h + overnight paint) → 15 calibration runs (~8 h over 2–3 days) before the first tournament. Open tests, not adopted: free clear-lid A/B run, better mirror film sample, mirror vs black pad under the cup.

Budget: under $200 total.
