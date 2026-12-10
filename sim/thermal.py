#!/usr/bin/env python3
"""Lumped-capacitance thermal model: 100 mL water + cup + black sleeve.

dT/dt = (P_abs - Q_loss(T)) / C_total, integrated in 1 s steps.

Absorbed power: P_abs = eta(Hb, design) * P_RAD_DOWN, where eta is the
ray-trace absorbed fraction (sim/raytrace.py + sim/parabolic.py) and
P_RAD_DOWN is the lamp's downward radiant power. A 125 W heat lamp does
NOT radiate 125 W downward: some power leaves as visible light upward /
sideways, some heats the bulb/socket, and the reflector is imperfect.
P_RAD_DOWN = 100 W nominal (125 W x 0.80) is an ASSUMPTION to be replaced
by a calibration measurement with the real lamp; the sensitivity table
shows 80 / 100 / 110 W. Delta-T scales nearly linearly with P_RAD_DOWN.

Thermal mass (all at the water temperature, lumped):
  water   100 g  x 4.186 J/gK = 418.6 J/K
  cup      ~9 g polypropylene x 1.9 J/gK = 17 J/K (9 oz Solo-type cup)
  sleeve  aluminium, 0.2 mm, ~66 cm^2 around the cup to the water line
          = 3.6 g x 0.897 J/gK = 3.2 J/K   (sensitivity: 0.1 / 0.5 mm)
  total C ~ 439 J/K. The sleeve is <1% of C: its thickness barely matters
  for temperature, it matters for how fast the sleeve itself warms up.

Losses (water at T, ambient T_amb, all areas at T -- conservative):
  water surface: A = pi*RW^2 = 32.0 cm^2, h = 5 W/m^2K (natural
      convection, still air in the well), epsilon = 0.95 radiation.
  cup wall above the waterline: A = 137 cm^2 (frustum z=3.7..10),
      h = 3 W/m^2K (sheltered inside the well), epsilon = 0.85.
  The funnel / well structure itself is NOT in C: light it absorbs never
  reaches the water (already in eta), and its mass only warms the well
  air, which reduces the losses above -- ignored, conservative.
  Conduction to the table through the floor (sensitivity case only):
      R = 14 K/W (cup bottom -> cardboard floor -> table).

Clear-film lid over the cup mouth (see docs/SIM-V1.md for the legality
check): a loose clear film disc on the cup rim, above the water, not
touching it. Only the light entering through the mouth passes through it:
measured (brute-force split, cone, Hb=50) 44% of the absorbed energy
arrives via the water surface, 56% via the cup side. So the lid costs
12% of 44% of eta (factor 0.947 on P_abs) and suppresses the
water-surface losses: h 5 -> 1.5 W/m^2K (stagnant air under the film),
effective emissivity 0.95 -> 0.40 (film blocks long-wave IR).
MOUTH_SHARE = 0.44 is measured for the cone at Hb=50 and assumed for the
other designs (CPC rays arrive steeper, so its true mouth share is lower
and the lid costs it even less -- the conclusion does not flip).

Everything here is a pre-build estimate. The numbers that matter
(P_RAD_DOWN, the real lamp's beam, the real h) must be measured with the
test rig; the model is for ranking designs and sizing the prediction.
"""
import numpy as np
from raytrace import HW, RW, CUP_R0, CUP_R1, SLOPE

SIGMA = 5.67e-8          # W/m^2K^4
T_AMB = 21.0             # deg C
P_RAD_DOWN = 100.0       # W nominal (125 W bulb x 0.80); see docstring

# absorbed fractions eta (ray trace, R = 0.88, 200k rays, seed 1)
ETA = {
    "bare cup":      {40: 0.0180, 50: 0.0115, 65: 0.0066},
    "v0 square":     {40: 0.1203, 50: 0.0949, 65: 0.0687},
    "cone":          {40: 0.2953, 50: 0.2353, 65: 0.1674},
    "paraboloid":    {40: 0.2469, 50: 0.2211, 65: 0.1653},
    "CPC":           {40: 0.4312, 50: 0.3767, 65: 0.2233},
}
# reflectance sensitivity at Hb = 50 cm (ray trace, 200k rays)
ETA_R = {
    "v0 square": {0.80: 0.0799, 0.88: 0.0949, 0.95: 0.1101},
    "cone":      {0.80: 0.2054, 0.88: 0.2353, 0.95: 0.2632},
    "CPC":       {0.80: 0.3343, 0.88: 0.3767, 0.95: 0.4154},
}

A_WS = np.pi * RW ** 2 / 1e4            # water surface, m^2
A_SIDE = np.pi * (RW + CUP_R1) * np.sqrt((CUP_R1 - RW) ** 2 + (10.0 - HW) ** 2) / 1e4


def heat_capacity(sleeve_mm=0.2, cup_g=9.0):
    c_water = 100.0 * 4.186
    c_cup = cup_g * 1.9
    # sleeve: frustum lateral area z=0..HW, thickness sleeve_mm
    area_cm2 = np.pi * (CUP_R0 + RW) * np.sqrt((RW - CUP_R0) ** 2 + HW ** 2)
    m_sleeve = area_cm2 * (sleeve_mm / 10.0) * 2.70   # g, rho Al 2.70
    return c_water + c_cup + m_sleeve * 0.897, m_sleeve


def q_loss(T, T_amb=T_AMB, lid=False, conduction=False):
    Tk, Tak = T + 273.15, T_amb + 273.15
    if lid:
        h_ws, e_ws = 1.5, 0.40
    else:
        h_ws, e_ws = 5.0, 0.95
    q = (h_ws * A_WS * (T - T_amb)
         + e_ws * SIGMA * A_WS * (Tk ** 4 - Tak ** 4)
         + 3.0 * A_SIDE * (T - T_amb)
         + 0.85 * SIGMA * A_SIDE * (Tk ** 4 - Tak ** 4))
    if conduction:
        q += (T - T_amb) / 14.0
    return q


MOUTH_SHARE = 0.44   # fraction of absorbed energy arriving via the water
                     # surface (cone, Hb=50, brute-force split); see docstring
TAU_LID = 0.88       # clear film transmittance


def delta_T(eta, minutes=10, P_rad=P_RAD_DOWN, T_amb=T_AMB,
            sleeve_mm=0.2, lid=False, conduction=False, T0=None):
    C, _ = heat_capacity(sleeve_mm)
    T = T_amb if T0 is None else T0
    lid_factor = 1.0 - (1.0 - TAU_LID) * MOUTH_SHARE if lid else 1.0
    P_abs = eta * P_rad * lid_factor
    for _ in range(int(minutes * 60)):
        T += (P_abs - q_loss(T, T_amb, lid, conduction)) / C
    return T - (T_amb if T0 is None else T0)


def main():
    C, m_sl = heat_capacity()
    print(f"water height {HW:.2f} cm, water-surface area {A_WS*1e4:.1f} cm^2, "
          f"cup side above water {A_SIDE*1e4:.0f} cm^2")
    print(f"heat capacity {C:.1f} J/K (water 418.6 + cup 17.1 + sleeve {m_sl:.1f} g Al)")
    print(f"loss at dT=10 K, no lid: {q_loss(T_AMB+10):.2f} W "
          f"(water surface {5*A_WS*10 + 0.95*SIGMA*A_WS*((T_AMB+283.15)**4 - (T_AMB+273.15)**4):.2f} W, "
          f"cup side {q_loss(T_AMB+10) - (5*A_WS*10 + 0.95*SIGMA*A_WS*((T_AMB+283.15)**4 - (T_AMB+273.15)**4)):.2f} W); "
          f"with lid: {q_loss(T_AMB+10, lid=True):.2f} W")
    print()
    print("Predicted temperature gain (deg C), P_rad_down = 100 W, no lid")
    print(f"{'design':<12}{'Hb=40':>16}{'Hb=50':>16}{'Hb=65':>16}")
    for design, etas in ETA.items():
        for minutes in (10, 15):
            row = [delta_T(etas[Hb], minutes) for Hb in (40, 50, 65)]
            print(f"{design:<12}{minutes:>2d} min"
                  f"{row[0]:>13.1f}{row[1]:>13.1f}{row[2]:>13.1f}")
    print()
    print("With clear-film lid on the cup mouth (Hb=50 cm, 10 min)")
    for design in ("v0 square", "cone", "CPC"):
        print(f"  {design:<12} no lid {delta_T(ETA[design][50], 10):.1f} C  "
              f"lid {delta_T(ETA[design][50], 10, lid=True):.1f} C")
    print()
    print("Sensitivity (Hb=50 cm, 10 min, cone unless noted; base = 23.5% eta, no lid)")
    base = delta_T(ETA["cone"][50], 10)
    print(f"  base: {base:.1f} C")
    for R, eta in ETA_R["cone"].items():
        print(f"  reflectance {R:.2f} (eta {eta*100:.1f}%): {delta_T(eta, 10):.1f} C")
    for R, eta in ETA_R["CPC"].items():
        print(f"  CPC reflectance {R:.2f} (eta {eta*100:.1f}%): {delta_T(eta, 10):.1f} C")
    for mm in (0.1, 0.5):
        print(f"  sleeve {mm} mm: {delta_T(ETA['cone'][50], 10, sleeve_mm=mm):.1f} C")
    for amb in (18.0, 25.0):
        print(f"  ambient {amb:.0f} C: {delta_T(ETA['cone'][50], 10, T_amb=amb):.1f} C")
    print(f"  + conduction to table: {delta_T(ETA['cone'][50], 10, conduction=True):.1f} C")
    for prad in (80.0, 110.0):
        print(f"  P_rad_down {prad:.0f} W: {delta_T(ETA['cone'][50], 10, P_rad=prad):.1f} C")
    print(f"  15 min, cone, Hb=50: {delta_T(ETA['cone'][50], 15):.1f} C; "
          f"CPC, Hb=50: {delta_T(ETA['CPC'][50], 15):.1f} C")


if __name__ == "__main__":
    main()
