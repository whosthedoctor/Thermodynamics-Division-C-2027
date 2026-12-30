# Thermodynamics C 2027 — Build Manual (v2.1 CPC funnel)

Written 2026-12-23 for a first-time builder. Prices checked 2026-12-29 (Walmart, ZIP 63026; Home Depot Sunset Hills store). Nothing has been bought.

**What you are building:** a mirror-lined funnel (a 3-band, faceted compound parabolic concentrator) that catches the heat lamp's light over a ~29 cm opening and funnels it onto a snug black sleeve around the bottom of the supervisor's cup. No lid, no insulation, no foam, no energy source.

**Updated 2026-12-23 (evening) to score more:** the sleeve now hugs the cup instead of leaving a 0.5 mm air gap (step 8; model: about +2.6 °C at 50 cm, 10 min, $0), and calibration now reads the water the way the supervisor will: top layer, centre, no stirring (step 13; protects the prediction score). Details: `docs/COMPETITIVE-REVIEW.md`.

**Why v2.1, not v2:** v2 as drawn (top Ø ~29.6 cm, 30 cm tall) breaks the 30.0 cm cube rule once poster board, tape and base are added. v2.1 shrinks every radius ×0.98 and the height to 29.5 cm. The ray-trace sim gives it 41.4 / 35.3 / 20.5 % absorbed at bulb heights 40 / 50 / 65 cm, vs 42.2 / 36.7 / 21.5 % for v2: a small loss for a guaranteed fit.

**Time (estimate):** about 5–6 h of hands-on building plus overnight paint drying, then about 8 h of calibration spread over 2–3 days (15 runs of ~30–35 min each, including cool-down).

![Cross-section of the finished device, v2.1 numbers](manual/fig1_section.png)

<!-- pagebreak -->

## 1. Parts and tools

Prices from Walmart (ZIP 63026) and the Home Depot Sunset Hills store, 10890 Sunset Hills Plaza (D4, D6, R1, R2), checked 2026-12-29. Links are in `BOM.csv`.

| Ref | Part | Qty | Price | Stock 12-29 |
|---|---|---|---|---|
| D1 | Pen+Gear heavyweight poster board 22×28 in, 6-ct | 1 | $5.62 | In stock |
| D2 | TSV self-adhesive PET mirror sheet 19.7×39.4 in | 2 | $20.00 | In stock, by Jan 2 |
| D3 | LuckArrives aluminium foil tape 2 in × 66 ft | 1 | $8.99 | In stock, by Jan 4 |
| D4 | Rust-Oleum High Heat flat black spray 12 oz (Home Depot) | 1 | $6.98 | Sunset Hills: 17, aisle 3 |
| D5 | Empty soda cans (aluminium) | 2 | $0 | From home |
| D6 | 3M Pro Grade 220-grit sandpaper, 6-pack (Home Depot) | 1 | $6.98 | Sunset Hills: 37, aisle 2 |
| | **Device subtotal** | | **$48.57** | |
| R1 | HDX 8.5 in clamp light, 150 W max (Home Depot) | 1 | $15.98 | Sunset Hills: 7, aisle BW |
| R2 | Feit 125R40/1 125 W clear R40 heat bulb (Home Depot) | 1 | $9.98 | Sunset Hills: 5, aisle 46 |
| R3 | ThermoPro TempPro TP16W probe thermometer (red, needs a AAA) | 1 | $19.99 | In stock, by Jan 4 |
| R4 | Kitchen scale (owned) | 1 | $0.00 | Owned |
| R5 | Great Value clear 9 oz cups, 100-ct | 1 | $5.18 | In stock |
| | **Test rig subtotal** | | **$51.13** | |
| | **Required total (before tax/shipping)** | | **$99.70** | |
| O1 | Optional: Satco 125 W clear R40 (2nd bulb brand) | 1 | $15.77 | In stock |
| | **Total with optional bulb** | | **$115.47** | |

Changes since the 2026-12-10 check: black TP-16 is out of stock, replaced by the red TP16W listing (same probe and timer); clamp light +$0.04; Feit bulb +$0.65; kitchen scale now owned ($0); mini glue gun removed (see step 8); clamp light and bulb moved to Home Depot (−$10.72); paint is Rust-Oleum High Heat flat black from Home Depot. 12-29: sandpaper added (D6) for scuffing the can before painting; Home Depot items priced at the Sunset Hills store.

**Tools (owned, confirmed 2026-12-29, $0):** craft knife with fresh blades, steel ruler (30 cm or longer), tape measure, cutting mat or scrap cardboard, scissors, clear tape, painter's tape, pencil and marker, printer with ~25 sheets of Letter paper, an old plastic card (squeegee), soft cloth, work gloves, string and a nut (plumb line), books or boxes, a Class III calculator.

## 2. Print the templates

1. Open `build/cpc-v2.1-templates-letter.pdf` (17 Letter pages: a cover and 16 tiles).
2. In the print dialog choose **Actual size / 100 %**. Turn off "Fit", "Shrink oversized pages" and "Scale to fit".
3. On every page, measure the **10 cm check bar** with the steel ruler. It must read 10.0 cm (±1 mm). If it doesn't, fix the print setting and reprint. Do not cut anything until it's right.
4. Lay the tiles out by their labels (band, row, col; row 1 = bottom of the piece). Line up the crosses and tape the pages edge to edge with clear tape.
5. Cut out the 5 paper patterns on their outlines, **including the shaded 1.5 cm tab**. You now have: Band 1 (one piece), Band 2 halves 1/2 and 2/2, Band 3 halves 1/2 and 2/2.

![Flat patterns with the real radii and angles](manual/fig2_patterns.png)

The small arc is always the **bottom** edge of the band. Write "BOTTOM" and the band name on each paper pattern now.

## 3. Cut the poster-board blanks

Cut rectangles ("blanks") first, then put mirror on them, then cut the exact shapes. That way the mirror is laid on flat board, which is the only way to avoid bubbles.

- **Board 1:** Band 1 blank 60.5 × 25 cm; two Band 2 blanks 45 × 14.5 cm.
- **Board 2:** two Band 3 blanks 48 × 12.5 cm; two Ø19 cm base discs; four hoop strips 2.5 cm × full board length (71 cm).

How to cut poster board cleanly: lay the steel ruler on the line and hold it down hard. Make 2–3 light passes with a fresh blade instead of one hard cut. Keep your fingers behind the ruler edge. For the discs, cut a series of short straight cuts, then trim the corners.

![Where each blank comes from (two 22 × 28 in boards)](manual/fig3_boards.png)

## 4. Apply the mirror film (no bubbles)

![Cutting plan for mirror sheet 1](manual/fig3b_mirror.png)

1. Cut mirror sheet 1 into the five rectangles above with scissors (Band 1 60.5 × 25; Band 2 14.5 × 45 ×2; Band 3 48 × 12.5 ×2). Keep the protective film on the shiny side.
2. Wipe the board blank with a dry cloth. Dust under the film is what makes bumps.
3. Peel back only **3–4 cm** of the backing at one short end and fold it back. Line the film up with the blank and press that strip down.
4. Hold the card at about 45°. Pull the backing off a few cm at a time with one hand while you squeegee from the **middle outward** with the other, pushing air to the edges. Overlap your strokes.
5. If a bubble appears, lift the film back to it straight away and re-lay. A small leftover bubble can be pricked with the knife tip and pressed flat.
6. Do all five blanks. From mirror sheet 2, cut a Ø19 cm disc and cut a **Ø6 cm hole in its centre** (that spot becomes the black pad). Stick it onto one base disc the same way.
7. Leave the protective film on the shiny side until step 9. It protects the mirror while you handle the pieces.

## 5. Cut the exact band shapes

1. Turn a blank mirror-side **down** on the cutting mat. Lay the matching paper pattern on the board side and trace around it, tab included.
2. Cut along the line with the ruler for the straight ends. For the arcs, make many short cuts and follow the line slowly. Keep the knife upright.
3. **Pre-curve** each piece (it makes rolling even): with the mirror on the inside, gently pull the piece over the edge of the table a few times, curving it along its arc. Don't crease it.
4. **No scoring** on the band pieces: they must curve smoothly, and a score line turns into a crease that kinks the mirror. If the board kinks while pre-curving, you curved it too hard; go slower. (Scoring is only useful for the sleeve tabs, see step 8.)

## 6. Assemble the three bands

![Seam and joint details](manual/fig4_seams.png)

1. **Band 1:** roll the piece into a cone frustum with the mirror **inside**. Slide the tab end behind the plain end so the tab overlaps 1.5 cm. Check that the bottom edge sits flat on the table all the way round. Hold it with painter's tape, then put a strip of foil tape along the whole seam on the **outside**. Remove the painter's tape.
2. **Bands 2 and 3:** each is two halves. Join half 1's tab behind half 2's plain end with foil tape on the outside, then roll and join the other seam the same way. Each band ends up with 2 seams.
3. Check each band: its bottom edge should sit flat on the table without rocking, and its top edge should be round (no flat spots). Target diameters, inside, at the mirror:

| Band | Bottom edge inside Ø | Top edge inside Ø |
|---|---|---|
| 1 | 15.68 cm | 23.48 cm |
| 2 | 23.48 cm | 27.42 cm |
| 3 | 27.42 cm | 29.04 cm |

## 7. Join the bands

1. Set Band 1 on the table, small end down. Set Band 2 on top, small end down. Band 2's bottom edge should match Band 1's top edge: **butted edge to edge, not overlapped**. Turn Band 2 so its seams don't line up with Band 1's seam.
2. Hold the joint with 4 small pieces of painter's tape, then run foil tape all the way round the outside of the joint (half on each band).
3. **Stiffening hoop:** wrap two hoop strips end to end around the joint (they overlap a bit) and foil-tape them on. The hoop at the Band 1/2 joint is ~74 cm round; the one at Band 2/3 is ~86 cm round.
4. Repeat for Band 3 on top of Band 2.
5. Fold foil tape over the top rim (inside and out) to cover the cut board edge.
6. Check roundness at the top: measure two diameters 90° apart. They should agree within 3 mm. If the rim is oval, squeeze it gently or add tape on the long side.

## 8. Base, black pad and sleeve

![Sleeve: pattern on the test cup, flat shape, and mounting](manual/fig5_sleeve.png)

**Base.** Stack the two Ø19 discs (mirrored one on top). Fold short pieces of foil tape over the rim all round to hold them together. Mark the centre. Draw a Ø15.7 cm circle around it (where the funnel will sit).

**Black pad.** Mask all the mirror around the Ø6 cm hole with painter's tape and paper. Spray 2–3 light coats of flat black onto the exposed board circle, 20 cm away, a few minutes apart.

**Sleeve (formed on a real cup, snug fit).** The sleeve catches about 60 % of the absorbed light, and that heat has to cross into the water. Every 0.1 mm of air between sleeve and cup holds the sleeve hotter, so it loses more heat to the air from its black outside. The model: a 0.5 mm gap costs about 2.6 °C at 50 cm, 10 min (about 3–4 °C at 40 cm or 15 min) compared with a snug sleeve. So the sleeve is formed **with no spacer**, and its overlap is left **free** so it springs closed around the cup.

1. Take one of your 9 oz test cups. Make a mark **4.5 cm** up from the bottom. (100 mL of water stands about 3.7 cm deep. The extra 0.8 cm still covers the water if a bigger cup sits a few mm higher.)
2. Wrap **one** turn of printer paper tightly around the bottom of the cup (no spacer) and trace the lower 4.5 cm onto it. Unroll it: that's your sleeve pattern, a gentle arc ~20 cm long (cup sizes vary, so don't use a fixed template). Add **2 cm** at one end for the overlap. Draw 1 cm deep tabs along the **bottom** edge, but **not** along the last 2 cm (the overlap flap has no tabs).
3. Cut the top and bottom off a soda can with scissors (gloves on, the edges are sharp) and flatten the wall. Trace the pattern and cut it out. Snip between the tabs.
4. **Pre-curl it tighter than the cup:** roll the strip around something about 4–5 cm across (a pill bottle or a broom handle), then let it spring open. It should want to close smaller than the cup.
5. Wrap it around a test cup: the plain end inside, the 2 cm flap outside. **Do not tape the overlap.** Score each tab's fold line lightly with the back of the knife, then fold the tabs **outward** 90° so they lie flat.
6. **Scuff, then paint the outside only:** the can's printed coating is glossy, and Rust-Oleum says glossy metal should be sanded first or the paint can flake when hot. Lightly sand the whole outside with the **220** sheet until it looks dull everywhere (a minute or two, don't sand through), wipe off the dust with a dry cloth, and don't touch the sanded face with bare fingers. Then leave the sleeve on a spare cup (the cup masks the inside) and spray the outside flat black, 2–3 light coats, 20 cm away. A bare inside fits closer to the cup; paint there would only add thickness. Make a spare sleeve the same way.
7. Let paint dry overnight (follow the can's recoat/cure times; high-heat paint fully cures with heat, the first hot test run does that).

**Why no glue gun:** the cup area is the most irradiated spot and the water can approach 60 °C. Low-temperature hot glue can soften there. Fold-out tabs under foil tape can't melt and come apart easily if a judge asks you to disassemble.

**Why no lid:** rechecked 2026-12-23 with evaporation added to the model. A clear disc resting on the cup cuts evaporation but also blocks some of the light entering the cup mouth (about 40 % of what the water absorbs comes in that way). Net: between −1.9 and +0.6 °C depending on how clear the disc stays when it fogs. Not worth a part. (It would be legal: the national FAQ lets you place something on or around the cup, but no tape or clips on it.)

**Mount.** Centre the sleeve over the black pad. Foil-tape the tabs to the base **except the 3 tabs next to the overlap**: leave those free so the overlap can slide open for a bigger cup.

**Fit check (do it with 3 different fresh cups):**

- Press a fresh cup gently straight down. It should go down to the pad, or stop no more than ~5 mm above it on the taper. Both are fine.
- The sleeve should touch the cup all the way round. Slide a strip of printer paper between them at a few spots: it should be pinched, not loose.
- The cup lifts out with one hand and the sleeve stays put. The cup must not dent or change shape (the rules don't allow altering the cup). If it dents, the curl is too tight: open it slightly by hand.

## 9. Attach the funnel to the base

1. Remove the protective film from all the mirror surfaces.
2. Set the funnel (small end down) on the Ø15.7 cm circle on the base, centred on the sleeve.
3. Cut 8 pieces of foil tape ~5 cm long. Stick each one half on the funnel and half on the base, spaced around the outside.
4. Reach in through the top and test: insert and remove a cup of water 5 times without spilling or catching. The finger gap at the cup rim is about 8 cm.

<!-- pagebreak -->

## 10. Cube-fit check (every dimension under 30.0 cm)

![Cube check](manual/fig7_cube.png)

Measure the whole device as set up for testing, with a cup in it, base and tape included:

- **Height:** from the table to the top of the rim, ≈ 29.6 cm. Must be **under 30.0 cm**.
- **Top diameter:** outside the rim, including foil tape, two directions 90° apart. Must be **≤ 29.5 cm** (cube allows 30.0; keep the margin).
- Hoops (Ø~24 and ~28) and the base (Ø19) are inside the rim, so the rim decides the width.
- Nothing may stick up above the rim, including the cup (it's ~10 cm tall, so it's well inside).

If anything measures 30.0 or more, trim it now. A construction violation multiplies TS and PS by 0.7.

## 11. Rules checklist (2027 rules pp. C57–C59 + Missouri)

- [ ] **No polystyrene anywhere:** no Styrofoam, no "6"/PS plastic, **no foam board** (it has a polystyrene core). Missouri bans it. Poster board is paper: OK.
- [ ] No asbestos, mineral wool or fiberglass (hazardous → no device testing at all).
- [ ] No thermometers or probes in the device. The TP16W is home-only and stays out of the impound box.
- [ ] No commercial thermos, cooler or vacuum container.
- [ ] **No energy sources:** no batteries, electronics, heaters or chemical reactions. Violation → TS and PS = 0.
- [ ] The supervisor's 9 oz cup inserts and removes freely, and nothing touches the water. Nothing is added to the water.
- [ ] Device + cup fit a 30.0 cm cube as set up.
- [ ] Device and spares are at room temperature at impound and at the start.
- [ ] You can explain the design (why a CPC, why a snug black sleeve, why no lid) and how you built it.
- [ ] National FAQ (soinc.org, Thermodynamics C, read 2026-12-23): you may place something on or around the cup, but **no tape, glue, rubber bands or clips on the cup**, the cup can't be altered (no painting it), and **nothing wet** (no water in the device). The snug sleeve is part of the device, not attached to the cup, and it doesn't dent the cup.
- [ ] The supervisor reads the **top layer of water near the centre** of the cup, probe only as deep as needed, **no stirring or swirling** (national FAQ). Your calibration is done the same way (step 13).
- [ ] Polystyrene: the national FAQ allowed it again on 11/23/26, but Missouri's page (read 2026-12-23) still bans it. The build has none, so either way it's fine.
- [ ] Be able to take it apart if the supervisor asks (it's tape, so it comes apart).
- [ ] Bring to the event: device + spares (mirror scrap, foil tape, spare sleeve), printed Table and worksheet, pencil, up to 2 Class III calculators. Notes on paper only: **no phone or laptop.**
- [ ] During the 10–15 min of heating: **don't touch the device or the lamp** (TS and PS = 0).
- [ ] Recheck soinc.org and missouriso.org for new clarifications before each tournament.

## 12. Home lamp setup

1. Clamp the lamp to a fixed shelf or table edge, bulb facing **down**, in its metal reflector. Use the clear 125 W bulb.
2. **Bulb height** = from the bottom of the bulb glass to the surface the device stands on. Measure to the glass, not the reflector. Set 40 / 45 / 50 / 55 cm by stacking books or boxes under the device.
3. Centre the bulb over the funnel: hang a nut on a string from the bulb tip; it should land on the cup's centre.
4. Safety: the bulb and reflector get very hot. Keep paper and curtains away, never leave it on unattended, let it cool before touching.

![Lamp height setup](manual/fig6_lamp.png)

## 13. Calibration runs (12 probe + 3 no-probe)

**Every run:**

1. Start everything at room temperature (device, cup, water). Wait ~10 min between runs and use fresh water each time.
2. Put a dry test cup on the scale, tare, and pour exactly **100.0 g** of room-temperature water.
3. Put the cup in the sleeve. Note the start temperature (TP16W, **°F**) and room temperature.
4. **Probe runs:** hang the TP16W probe tip at the **centre of the cup, about 1 cm below the water surface** (where the supervisor will measure), not touching the cup; run the cable out over the rim. Tape the cable to the lamp stand or a book outside the funnel so the depth doesn't change. Start the TP16W **count-up timer** when you switch on the lamp. Don't touch anything.
5. Write down the reading at minutes **10, 11, 12, 13, 14 and 15**, then switch off the lamp.

**Run plan:**

| Bulb height | Probe runs | No-probe runs |
|---|---|---|
| 40 cm | 3 | — |
| 45 cm | 3 | — |
| 50 cm | 3 | 3 (two at 10 min, one at 15 min) |
| 55 cm | 3 | — |

- **No-probe runs:** no probe in the water during heating, like the event. At 10 (or 15) min switch off, lift the cup out and set it beside the device. **Don't stir or swirl** (the supervisor won't). Put the probe tip at the centre, ~1 cm deep, and read when it settles, within 1 minute. Write that in the minute column. Then push the tip to ~2.5 cm deep and write that reading in **Notes** as "deep". These measure how much the probe changes the result, and how much warmer the top is than the middle.
- One of the 40 cm runs: look for scorched board, lifting film or soft tape after 15 min. Also check the **sleeve paint**: no smell, blistering, stickiness or shiny spots. (The model puts the snug sleeve at ~85–95 °C in that worst case; the high-heat paint is rated for it. A little smell on the first hot run is the paint curing.)
- Optional: repeat 2–3 cells with the Satco bulb to see how much a different bulb shifts the gain.

## 14. Use the prediction workbook

File: `prediction/Thermo-C-2027-Calibration-Prediction.xlsx`.

1. **Runs tab:** one row per run. Fill date, bulb, height, method (Probe / No-probe), start temp (°F), room temp (°F), minutes 10–15 (°F). The sheet converts to °C gains.
2. **Table tab:** fills itself with the average probe-run gain (°C) for each height × minute. A blank cell means no run covers it yet.
3. **Column N (Runs tab)** shows the probe offset for each no-probe run. If it's more than about 1 °C, add that offset to your predictions. Also compare the "deep" readings in Notes: that's how much a supervisor who pushes the probe deeper would read lower. If it's more than ~1 °C and the supervisor's thermometer clearly needs deep immersion (e.g. a long glass thermometer), take part of it off.
4. **Prediction tab:** enter the announced start temp (°C), bulb height, heating time, room temp and wattage. The answer is in **B11**. The Source row says Measured, Mixed or SIM ESTIMATE; until it says Measured, don't trust it.

**At the event (no phone):** print the Table tab and a blank worksheet before the tournament.

- Regionals (10 min, 40–50 cm in 5 cm steps) and States (10–15 min, 40–55 cm in 5 cm steps) land **exactly on a table cell**. Prediction = start temp + cell value (+ offset).
- If the announced bulb wattage differs from yours: multiply the gain by announced W ÷ 125 (approximate).
- Nationals (1 cm steps): interpolate between the 4 nearest cells on the calculator.
- Write the prediction in **°C** before heating ends.

Example: start 21.4 °C, 50 cm, 10 min, Table cell 40.0 °C, offset +0.5 → predict 21.4 + 40.0 + 0.5 = **61.9 °C** (illustration only — use your measured table).

## 15. Spares and repair

Keep one spare sleeve, a mirror scrap, foil tape and a few strips of poster board. A lifted film edge or loose seam can be re-taped during the 3-minute setup time.
