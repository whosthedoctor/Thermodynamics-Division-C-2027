#!/usr/bin/env python3
"""Thermal model v3 (2026-12-23): adds what thermal.py left out.

New vs thermal.py:
  1. Sleeve as its own node. The black sleeve absorbs the side share of the
     light (~59%, ray trace sim v2.1) and must pass it through an air gap +
     the cup wall into the water. While it is hotter than the water it also
     loses heat from its black outside (convection + radiation).
  2. Evaporation from the open water surface (Lewis analogy from the same
     h = 5 W/m^2K used for surface convection, room RH 40%).
  3. Conduction through the cup bottom into the base (R = 20 K/W nominal).
  4. Optional clear lid resting on the cup rim (placed at water setup; legal per
     the national FAQ "teams may place something on or around the cup").

Shares from the v2.1 ray trace (sim/hits_v21.py, 200k rays): mouth share of the
absorbed light 0.40/0.42/0.43/0.37 at 40/50/55/65 cm. Everything else lands on
the sleeve. Absorbed fraction eta 41.1/35.2/30.1/20.5%.
P_RAD_DOWN = 100 W is still an unmeasured assumption: compare designs with
this model, do not trust its absolute numbers.
"""
import numpy as np
from raytrace import HW, RW, CUP_R0, CUP_R1

SIG = 5.67e-8
ETA = {40: 0.411, 45: 0.38, 50: 0.352, 55: 0.301, 65: 0.205}
MOUTH = {40: 0.40, 45: 0.41, 50: 0.42, 55: 0.43, 65: 0.37}
A_WS = np.pi * RW ** 2 / 1e4
A_SL = np.pi * (CUP_R0 + RW) * np.sqrt((RW - CUP_R0) ** 2 + HW ** 2) / 1e4   # wetted side
A_SLO = A_SL * 1.1                                                           # sleeve outside incl. 4 cm height
A_UP = np.pi * (RW + CUP_R1) * np.sqrt((CUP_R1 - RW) ** 2 + (10 - HW) ** 2) / 1e4
C_W = 100 * 4.186 + 9 * 1.9


def rho_v(Tc, rh=1.0):
    p = 610.94 * np.exp(17.625 * Tc / (Tc + 243.04)) * rh
    return p * 0.018015 / (8.314 * (Tc + 273.15))


def g_contact(gap_mm, t_cup_mm=0.25):
    g_air = 0.027 * A_SL / (gap_mm / 1000) + 8.0 * A_SL if gap_mm > 0 else 1e9
    g_pp = 0.22 * A_SL / (t_cup_mm / 1000)
    g_film = 400 * A_SL
    return 1 / (1 / g_air + 1 / g_pp + 1 / g_film)


def run(Hb=50, minutes=10, P=100.0, gap_mm=0.5, lid=False, tau_lid=0.85, evap=True,
        Ta=21.0, rh=0.4, R_base=20.0, c_sleeve=1.5):
    Pabs = ETA[Hb] * P
    Pm = Pabs * MOUTH[Hb] * (tau_lid if lid else 1.0)
    Ps = Pabs * (1 - MOUTH[Hb])
    G = g_contact(gap_mm)
    Tw = Ts = Ta
    h_ws, e_ws, f_ev = (1.5, 0.0, 0.25) if lid else (5.0, 0.95, 1.0)
    hm = 5.0 / (1.2 * 1005 * 0.85 ** (2 / 3))
    lost = dict(sleeve=0.0, evap=0.0, other=0.0)
    for _ in range(int(minutes * 60)):
        k = lambda T: T + 273.15
        q_sl_out = 5.0 * A_SLO * (Ts - Ta) + 0.95 * SIG * A_SLO * (k(Ts) ** 4 - k(Ta) ** 4)
        q_c = G * (Ts - Tw)
        q_ev = f_ev * hm * max(rho_v(Tw) - rho_v(Ta, rh), 0) * 2.4e6 * A_WS if evap else 0.0
        q_o = (h_ws * A_WS * (Tw - Ta) + e_ws * SIG * A_WS * (k(Tw) ** 4 - k(Ta) ** 4)
               + 3.0 * A_UP * (Tw - Ta) + 0.85 * SIG * A_UP * (k(Tw) ** 4 - k(Ta) ** 4)
               + (Tw - Ta) / R_base)
        Ts += (Ps - q_sl_out - q_c) / c_sleeve
        Tw += (Pm + q_c - q_ev - q_o) / C_W
        lost['sleeve'] += q_sl_out; lost['evap'] += q_ev; lost['other'] += q_o
    tot = Pabs * minutes * 60
    return Tw - Ta, Ts - Ta, {k2: v / tot for k2, v in lost.items()}


if __name__ == '__main__':
    print('contact conductance W/K: gap 0.5 mm %.2f, 0.25 mm %.2f, 0.1 mm %.2f, 0.05 mm %.2f'
          % tuple(g_contact(g) for g in (0.5, 0.25, 0.1, 0.05)))
    print('\nwater gain (C), P_rad_down 100 W, 10 min | sleeve-above-ambient at end | loss shares')
    for gap in (0.5, 0.25, 0.1, 0.05):
        for Hb in (40, 50, 55):
            dT, dS, L = run(Hb, gap_mm=gap)
            print(f'gap {gap:4.2f} mm  Hb {Hb}: water +{dT:5.1f}  sleeve +{dS:5.1f}  '
                  f'lost: sleeve {L["sleeve"]*100:4.1f}%  evap {L["evap"]*100:4.1f}%  other {L["other"]*100:4.1f}%')
    print('\nlid test (gap 0.1 mm, Hb 50, 10 min): tau_lid 0.90/0.85/0.75 vs none')
    base = run(50, gap_mm=0.1)[0]
    print(f'  no lid {base:.1f}', *[f'tau {t}: {run(50, gap_mm=0.1, lid=True, tau_lid=t)[0]:.1f}' for t in (0.9, 0.85, 0.75)])
    print('  no evaporation (old model) no lid: %.1f' % run(50, gap_mm=0.1, evap=False)[0])
    print('\n15 min, gap 0.5 vs 0.1, Hb 40/50/55:')
    for gap in (0.5, 0.1):
        print(f'  gap {gap}:', [round(run(H, 15, gap_mm=gap)[0], 1) for H in (40, 50, 55)])
    print('\nP_rad 80 W, gap 0.5 vs 0.1, Hb 50 10 min:', [round(run(50, P=80, gap_mm=g)[0], 1) for g in (0.5, 0.1)])
