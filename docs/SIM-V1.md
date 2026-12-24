# Simulation v1 — curved concentrators, thermal model, real BOM

> **Historical (2026-12-09).** Shape conclusions still hold and led to the 3-band CPC. Superseded since: geometry is now v2.1 (`sim/feasibility_trim.py`); the thermal model is now `sim/thermal_v3.py` (sleeve node, evaporation, base conduction: ~42 / 36 / 31 °C at 40 / 50 / 55 cm, 10 min, snug sleeve); the BOM below is replaced by `BOM.csv` ($99.40 required, 2026-12-23) — the hot glue gun, mylar + spray glue and 0.5 mm aluminium sheet are no longer used; the lid result was rechecked with evaporation (−1.9 to +0.6 °C, still no lid).

Date: 2026-12-09. Code: `sim/parabolic.py` (new), `sim/thermal.py` (new).
`sim/raytrace.py` untouched. Nothing built, bought, or pushed.

## Headline

1. **The v0 square funnel is not the right shape.** A round straight cone with the
   same 30 cm height and the same 30 cm opening collects **2.4–2.5× more** light
   than the square pyramid (29.5% vs 12.0% of lamp output at 40 cm; 23.5% vs 9.5%
   at 50 cm). Reason: a flat pyramid wall funnels light in only one transverse
   direction — a ray bouncing off the +x wall keeps its y-motion and usually
   misses the cup sideways. A cone's curvature funnels in both directions at once.
   A cone is also barely harder to build: a truncated cone unrolls to a flat
   annular sector, so it cuts from one flat sheet of mylar/foil like the square
   funnel does.
2. **The paraboloid loses to the straight cone** at every height (24.7% vs 29.5%
   at 40 cm; 22.1% vs 23.5% at 50 cm; 16.5% vs 16.7% at 65 cm). Not worth
   building: harder (not developable from a flat sheet, needs a form) and worse.
   Reason: the lamp is a close, extended, divergent source, not a distant
   parallel beam, so the paraboloid's tight focus (f ≈ 2 cm) smears rays around
   the focus instead of landing them on the cup, and its deep dish + 9.8 cm tall
   well make rays bounce extra times at 12% loss per bounce.
3. **The truncated CPC wins outright** (43.1% / 37.7% / 22.3% at 40/50/65 cm —
   1.5× the cone at 40–50 cm, 1.3× at 65 cm), but it is the hardest to build
   accurately (curved, non-developable profile; a full CPC at this ratio would be
   36.5 cm tall, over the 30 cm limit, so this is a truncated one). Whether the
   gain is worth it is a build question, not a sim question — see the draft
   decision at the bottom.
4. **Predicted temperature gain** (thermal model, 100 W downward radiant power
   assumed, no lid): cone 29 °C in 10 min at 50 cm (37 °C at 40 cm, 21 °C at
   65 cm); CPC 46 °C at 50 cm; v0 square 12 °C at 50 cm. Bare cup: 1–2 °C.
5. **A clear-film lid over the cup mouth LOSES ~1 K** for every design: it saves
   ~0.2 W of surface loss but costs ~1.2 W of light. Don't build it (see the
   legality check — it would be legal, just not helpful).
6. **BOM: device $47.38, test rig $47.97, combined $95.35** before tax/shipping —
   well under the $200 budget. Prices checked 2026-12-09 (see §4 for what is
   verified vs stale/secondary).

## 1. Parabolic vs straight funnel (ray trace)

### Method
New file `sim/parabolic.py`: axisymmetric Monte Carlo ray tracer reusing the
lamp model, cup geometry, reflectance and conventions of `sim/raytrace.py`
(same code imported, not copied). Lamp: emitting disk radius 6.3 cm at the
bulb's bottom, downward cos^4.8 distribution, 200,000 rays, seed 1 (seed 7
re-run at 50 cm agrees within ±0.12 points). Reflectance R = 0.88, water/cup
absorptance 0.90. All designs 30 cm tall, circular aperture radius 15 cm
except v0 (square 30×30, from `raytrace.py`).

- **(a) v0 straight square funnel** — `raytrace.py`, B = 8, Zb = 2, Ht = 30.
- **(b) Straight cone of revolution** — same slope as v0 (z = 2 at r = 8,
  z = 30 at r = 15), round aperture. Isolates shape from aperture area.
- **(c) Paraboloid of revolution** — focus at the water surface (z = 3.69 cm),
  surface through the aperture rim (r = 15, z = 30): focal length f = 1.99 cm,
  vertex z = 1.70 cm, profile meets r = 8 at z = 9.75 cm (tall well).
- **(d) Truncated compound parabolic concentrator** — revolved 2D CPC, exit
  radius 8 cm, acceptance angle asin(8/15) = 32.2°. A full CPC at this ratio
  is 36.48 cm tall, over the 30 cm limit, so it is truncated at z = 30 cm
  (aperture radius shrinks to 14.86 cm). Profile derived from the parabola
  definition (focus at the opposite exit edge, axis tilted 32.2°) and verified
  against the standard endpoints (exit edge (8, 0), rim (15, 36.48)) and the
  edge-ray properties (a 45° ray is rejected; the 32.2° acceptance ray lands
  on the cup).

Profile intersections are a vectorised coarse scan + bisection on
g(t) = z_ray − Z(r_ray); cone/paraboloid/CPC all use it (CPC via an interpolated
sampled profile). The well wall is a vertical cylinder with both roots
considered (a ray may enter the well above the wall top and exit through the
wall below it).

### Results — absorbed fraction of the lamp's downward radiant power

| Design | Hb = 40 cm | Hb = 50 cm | Hb = 65 cm | Entering* |
|---|---:|---:|---:|---:|
| Bare cup | 1.80% | 1.15% | 0.66% | — |
| (a) v0 square funnel | 12.03% | 9.49% | 6.87% | 96.6% / 75.3% / 43.5% |
| (b) Straight cone (round) | **29.53%** | **23.53%** | **16.74%** | 94.8% / 69.1% / 37.3% |
| (c) Paraboloid, focus at water | 24.69% | 22.11% | 16.53% | 94.8% / 69.1% / 37.3% |
| (d) Truncated CPC | **43.12%** | **37.67%** | **22.33%** | 94.6% / 68.5% / 36.8% |

\* "Entering" = fraction of lamp power that gets through the aperture at all.
It falls with height because the lamp's beam spreads wider than the 30 cm
opening — that is why every design drops at 65 cm, and it is a property of the
lamp model, not of the concentrator.

Monte Carlo noise: ±0.07 points (1σ) at 200k rays; seed 7 at 50 cm: cone
23.65% (vs 23.53%), paraboloid 22.11% (vs 22.11%), CPC 37.62% (vs 37.67%).

### Why the cone beats the square funnel 2.5×
Hand-traced ray, both codes: a vertical ray entering at (12, 6) hits the cone
wall and lands on the cup at (2.5, 1.2, 3.7); the same ray in the square funnel
bounces off the +x wall, keeps its y = 6 motion, and lands on the floor at
(2.5, 6) — missing the cup. The square funnel only funnels in one transverse
direction per wall; the cone funnels in both. Direct-hit-only (R = 0) and
one-bounce runs agree exactly between the two codes (1.145% / 1.15%), so the
gap is real multi-bounce behaviour, not a setup difference.

### Why the paraboloid loses
A paraboloid images a *parallel* beam to its focus. This lamp is a disk 6.3 cm
across sitting 40–65 cm above the device: its rays arrive over a ~±25° spread,
not parallel, so they land smeared around the focus (coma, offset ~f·tanθ with
f ≈ 2 cm). Worse, the focus-at-water paraboloid is a very deep dish (f = 1.99
cm) with a 9.75 cm tall well, so off-axis rays bounce extra times on dish and
well walls at 12% loss per bounce. Energy accounting confirms it: at 50 cm the
paraboloid loses 41.7% of entering power to wall absorption in the pre-fix run
(and still trails the cone after the fix below). It is also not developable —
it cannot be cut from a flat sheet without stretching, so it needs a mold or a
faceted approximation that would lose further performance.

### Why the CPC wins, and its limits
The CPC is built to do exactly this job: accept everything inside its 32.2°
acceptance angle and deliver it to the exit. The lamp's rays arrive at the
aperture mostly within ~23° of vertical, so most are accepted. Its output rays
arrive at the exit at steep angles, where the cup's side (66 cm²) is a large
target — measured split for the cone at 50 cm: 44% of absorbed energy arrives
via the water surface, 56% via the cup side. Caveats: the gain depends on the
lamp's real angular spread matching the model (if the real lamp is wider than
cos^4.8, the CPC rejects more); the CPC is non-developable, so it needs a form
or a faceted build; and its edge rays slide down the steep upper wall with many
bounces (a vertical ray at the rim takes 5 wall bounces to reach the exit).

### Verification done (and one bug found)
- Energy accounting closes for all three profiles (absorbed + exited + stuck +
  wall losses = entering, to <0.1%).
- Independent brute-force check of the cone (pure-Python per-ray tracer with an
  analytic quadratic cone intersection, `/tmp/brute_cone.py`, not saved in the
  repo): 23.75% ± 0.67% at 50 cm vs 23.53% vectorised — agrees.
- **Bug found and fixed during this work:** the well-wall cylinder intersection
  originally took only the nearest root, so rays entering the well above the
  wall top and exiting through the wall below it passed through the wall like a
  ghost. That made the paraboloid read 2.07% (absurd) before the fix and 22.11%
  after it; the cone moved 22.62% → 23.53%; the CPC was unaffected (its well
  height is 0). The fix is in `sim/parabolic.py` (both roots, nearest root whose
  z is on the wall). `sim/raytrace.py` (v0 square) does not have this bug — its
  four flat well walls are checked independently.

### Reflectance sensitivity (Hb = 50 cm)

| R | v0 square | Cone | CPC |
|---|---:|---:|---:|
| 0.80 | 7.99% | 20.54% | 33.43% |
| 0.88 | 9.49% | 23.53% | 37.67% |
| 0.95 | 11.01% | 26.32% | 41.54% |

Real mylar/foil is ~0.85–0.90, so 0.88 is the honest middle. Going from 0.88
to 0.95 buys ~+3 points for the cone, ~+4 for the CPC — worth clean foil and
tight seams, not worth exotic coatings.

## 2. Heat-loss thermal model

### Method
New file `sim/thermal.py`: lumped capacitance, 1 s Euler steps.
Heat capacity 439.0 J/K = water 100 g × 4.186 (418.6) + cup ~9 g PP × 1.9
(17.1) + aluminium sleeve 0.2 mm, ~66 cm², 3.7 g × 0.897 (3.3).
Absorbed power = η × P_rad_down, with η from §1.
Losses: water surface 30.6 cm² (h = 5 W/m²K, ε = 0.95) + cup wall above the
waterline 137 cm² (h = 3, ε = 0.85, sheltered in the well). At ΔT = 10 K the
total loss is only 1.45 W — small next to 10–40 W absorbed, so ΔT is set
mostly by η × P_rad_down × time / C.

**Biggest assumption: P_rad_down = 100 W** (125 W bulb × 0.80). A heat lamp
does not radiate its full 125 W downward; the 0.80 factor is a guess until the
real lamp is measured. Sensitivity covers 80/100/110 W; ΔT scales nearly
linearly with it. Do not trust the absolute ΔT numbers until calibration.

### Results — predicted temperature gain (°C), no lid

| Design | 10 min, 40 cm | 10 min, 50 cm | 10 min, 65 cm | 15 min, 40 cm | 15 min, 50 cm | 15 min, 65 cm |
|---|---:|---:|---:|---:|---:|---:|
| Bare cup | 2.2 | 1.4 | 0.8 | 3.2 | 2.0 | 1.2 |
| v0 square | 14.9 | 11.8 | 8.5 | 21.3 | 16.8 | 12.2 |
| Cone | 36.5 | 29.1 | 20.7 | 51.8 | 41.4 | 29.6 |
| Paraboloid | 30.5 | 27.3 | 20.5 | 43.4 | 38.9 | 29.2 |
| CPC | 53.0 | 46.4 | 27.6 | 74.9 | 65.7 | 39.3 |

### Clear-film lid over the cup mouth — loses, and legality
A loose clear film disc on the cup rim, above the water (water line is 3.69 cm,
rim is 10 cm), not touching the water. Modelled: film transmittance 0.88
applied only to the mouth share of the light (measured 44% for the cone at
50 cm — brute-force split: 10.51% of lamp power via the water surface, 13.24%
via the cup side), water-surface h 5 → 1.5 W/m²K, effective emissivity
0.95 → 0.40. Result at 50 cm, 10 min: v0 11.8 → 11.3 °C, cone 29.1 → 28.0 °C,
CPC 46.4 → 44.6 °C. The lid saves ~0.2 W of surface loss and costs ~1.2 W of
light. **Verdict: no lid.** (If the real losses turn out much larger than
modelled — e.g. a draughty room — re-run this; the lid only wins if the
water-surface loss exceeds ~1 W.)

Legality check (rules pp. C57–C59 + Missouri ban, see `docs/RULES.md`): a lid
would be legal — it touches no water, is not a thermometer/probe/thermos/
vacuum-sealed device, is not polystyrene (use LDPE cling film or PET, never PS
film), fits inside the 30 cm cube, and the cup stays removable if the lid is
loose and lifts off with/before the cup. Do NOT seal it airtight (an airtight
seal invites a "sealed container" argument). Moot, since it loses on
performance anyway.

### Sensitivity (Hb = 50 cm, 10 min, cone unless noted; base 29.1 °C)

| Change | ΔT |
|---|---:|
| Reflectance 0.80 (η 20.5%) | 25.4 °C |
| Reflectance 0.95 (η 26.3%) | 32.5 °C |
| CPC, reflectance 0.80 / 0.95 | 41.2 / 51.1 °C |
| Sleeve 0.1 mm / 0.5 mm | 29.2 / 28.8 °C |
| Ambient 18 °C / 25 °C | 29.1 / 29.0 °C |
| + conduction to table (R = 14 K/W) | 27.8 °C |
| P_rad_down 80 W / 110 W | 23.3 / 32.0 °C |
| 15 min: cone / CPC | 41.4 / 65.7 °C |

What matters: η (reflector quality/shape) and P_rad_down (the real lamp).
What doesn't: sleeve thickness (0.1 vs 0.5 mm changes ΔT by 0.4 K — use the
thinnest sheet that holds its shape), ambient temperature (±0.1 K),
conduction to the table (−1.3 K worst case).

## 3. Real BOM (prices checked 2026-12-09)

All prices in USD, before tax/shipping. "Verified" = read on the seller's own
page; "snippet" = read in a search result from that seller; "secondary" = read
on a roundup/price-tracker page. Amazon's own pages returned 403 to the page
reader, so Amazon prices below are from search snippets / roundups — re-check
them on amazon.com before ordering.

### Device materials

| Item | Pick | Price | Source |
|---|---|---|---|
| Mylar emergency blanket, 4-pack (one is plenty) | Emergency Blanket 4-Pack, ASIN B098KJMMGC, Amazon | $6.99 | snippet (Amazon data via campchap review); Amazon direct open blocked |
| Aluminium foil tape, 2 in × 50 yd, 3 mil | HFT 50 yd × 2 in Flame Retardant Aluminum Foil Tape, Harbor Freight (SKU 61378) | $7.99 | **verified** — harborfreight.com page, crawled 2026-12-03, in stock |
| Thin aluminium sheet, 5052 0.5 mm (0.02 in), 12×12 in, 6-pack | 5052 H32 Aluminium Sheet 12×12×1/64 in, Amazon | $19.99 | secondary (techbloat roundup, Amazon price; 6 sheets — spares for prototypes) |
| High-temp matte black paint, 12 oz | Rust-Oleum Specialty High Heat, Bar-B-Que Black (7778830), Walmart | $8.14 | snippet (Walmart listing); street price $7–9 per compositepaint |
| Body: corrugated cardboard | Reused boxes from home | $0.00 | — |
| Fasteners: mini hot glue gun + 10 sticks | AdTech Mini High Temp Glue Gun with Glue Sticks, Walmart | $4.27 | snippet (business.walmart.com, crawled ~2026-11-29) |
| **Device total** | | **$47.38** | |

Notes: the foil tape doubles as seam sealer/fastener. The M-D Building
Products 12×24 in × 0.020 in mill aluminium sheet (Home Depot) is the
alternative sleeve stock, but its shelf price was not confirmable (Walmart
lists the black 12×24 at $25.97, out of stock) — the Amazon 6-pack is cheaper
per sheet and confirmed. Plywood upgrade (optional, NOT in the total): a 2×4 ft
1/4 in birch panel is ~$25 at Lowe's (secondary, toolsradar) — the device
would still be ~$72. Cardboard is the base plan; it is not polystyrene, so it
is legal in Missouri (no foam board).

### Test rig (calibration; not part of the device)

| Item | Pick | Price | Source |
|---|---|---|---|
| Clamp lamp, metal reflector, 8.5 in, 125 W rated | HDX 8-1/2 in 125-Watt Incandescent Aluminum Heat Clamp Light (HD-320PDQ12), Home Depot | $13.34 | secondary (originalpricing, prices read from homedepot.com 2026-11-23) |
| Clear 125 W heat lamp bulb, BR40 | Halco 125 W BR40 IR clear (204035), 1000bulbs.com | $6.86 | snippet (1000bulbs search; crawls show $6.86–$7.48 — **stale, re-verify**; name-brand equivalent is Philips 125BR40 IR/1) |
| 0.1 °C digital thermometer | ThermoPro TP03B instant-read (reads 0.1°), Amazon | $8.99 | secondary (homeessentialslab, "Amazon price updated Dec 9, 2026 6:00 am"); accuracy ±0.9 °F (±0.5 °C) — calibrate in ice water, resolution is 0.1° but accuracy is not |
| 100 mL measuring cup | Pyrex 1-Cup Glass Measuring Cup (250 mL, mL marks), Walmart | $12.50 | snippet (walmart.com category page, crawled ~2026-11-17) |
| 9 oz clear party cups, 50 ct | Solo Party Disposable Plastic Cups, Clear, 9 oz, 50 Count, Walmart | $6.28 | snippet (walmart.com, multiple pages, crawled Nov–Dec 2026) |
| **Rig total** | | **$47.97** | |

### Totals vs budget

| | Cost |
|---|---:|
| Device | $47.38 |
| Test rig | $47.97 |
| **Combined** | **$95.35** |
| With ~8% sales tax | ~$103 |
| Budget | under $200 |

Both halves are under $200 on their own, and the combined total is under half
the budget even after tax. The main cost risks are shipping on small orders
(1000bulbs charges shipping; Amazon/Harbor Freight/Walmart pickup avoids it)
and the bulb price being stale.

## 4. What is still unmeasured (do not trust the sims past this point)

- **The real lamp.** Everything hinges on the lamp model (cos^4.8 beam, disk
  radius 6.3 cm, 100 W downward radiant). Measure with the rig: bulb height
  vs pool diameter on the table, and a calibration run (bare cup ΔT at
  40/50/65 cm, 10 min) to back out the true P_rad_down and beam width. If the
  real beam is wider than cos^4.8, the CPC loses relative share and the cone
  gains.
- **Real reflectance.** Mylar blanket / foil tape as actually applied (wrinkles
  kill specular reflectance). The 0.88 assumption and the 0.80–0.95 sensitivity
  band need a reality check — a dull or wrinkled surface behaves worse than the
  model.
- **Real heat loss.** h = 5 / 3 W/m²K and the cup-side loss are guesses; a
  draughty room or a warm device body changes them. The lid conclusion flips
  only if water-surface loss is ~5× modelled.
- **CPC build accuracy.** The sim assumes a perfect CPC profile. A faceted or
  hand-formed CPC will underperform the sim; the cone's shape is far more
  forgiving (a rolled sheet is exact by construction).
- **Prediction.** None of this is a prediction yet. The 20-point prediction
  score needs a calibration curve (ΔT vs bulb height and heating time) from
  real test runs with the built device, not from these tables.

## Draft DECISIONS.md entry (PROPOSED — not approved, do not copy to DECISIONS.md yet)

### 2026-12-09 — Concept v1: round cone replaces the square funnel; CPC and paraboloid judged (PROPOSED)
- **Proposed: build the round straight cone, not the v0 square funnel.** Sim
  (200k rays, R = 0.88): cone 29.5/23.5/16.7% absorbed at 40/50/65 cm vs
  square 12.0/9.5/6.9% — 2.4–2.5×. Same 30 cm height/opening, same materials
  (mylar/foil on cardboard), cone unrolls from a flat sheet. Predicted ΔT at
  50 cm, 10 min: 29 °C vs 12 °C (P_rad_down = 100 W assumed).
- **Paraboloid rejected:** 24.7/22.1/16.5% — loses to the straight cone at every
  height, and is harder to build (not developable). The lamp is a close
  divergent source, not a parallel beam, so the tight focus doesn't pay.
- **CPC held as the stretch option:** 43.1/37.7/22.3% — the best sim result,
  1.5× the cone at 40–50 cm — but it needs a curved form/mold, is sensitive to
  the real lamp's beam width, and its full profile is 36.5 cm tall (truncated
  to fit). Decide after the cone is built and calibrated: only attempt the CPC
  if the cone's measured ΔT is short of what the prediction score needs.
- **No lid:** clear-film lid over the cup mouth loses ~1 K in the thermal model
  (saves ~0.2 W, costs ~1.2 W of light). Legal but not helpful.
- **BOM:** device $47.38, rig $47.97, combined $95.35 (prices 2026-12-09) —
  well under the $200 budget.
- Next step: buy the rig, measure the real lamp (beam width + bare-cup
  calibration), then build the cone and calibrate ΔT vs height/time.
