#!/usr/bin/env python3
"""Overall device diagram (2026-12-23): v2.1 3-band funnel + snug sleeve + base,
supervisor's cup, lamp and the 30 cm cube, drawn to scale (base thickness exaggerated).
Rays are real 2D meridional traces off the drawn walls (mirror reflection), just a few
picked for illustration. Output: Images/device-diagram.png (run from repo root)."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch

Z = np.array([0, 10, 20, 29.5]); R = np.array([7.84, 11.74, 13.71, 14.52])   # v2.1 (cm)
CUP_R0, CUP_R1, CUP_H, WATER_H, SLEEVE_H = 2.75, 3.75, 10.0, 3.69, 4.5
BASE_T = 0.35      # drawn thickness (real ~1 mm)
HB = 50.0          # bulb bottom drawn at 50 cm
cupr = lambda z: CUP_R0 + (CUP_R1 - CUP_R0) * z / CUP_H
TEXT, DIM, MIR, BLK = '#222', '#555', '#2f6fb0', '#111'

fig, ax = plt.subplots(figsize=(9.2, 11.2), dpi=150)
ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-41, 40); ax.set_ylim(-9, 75)
y0 = BASE_T   # funnel floor (top of base) in drawing coordinates; table at 0

# table
ax.plot([-40, 38], [0, 0], color=TEXT, lw=1.5)
ax.text(-39.5, -1.6, 'table', fontsize=9, color=DIM)

# 30 cm cube
ax.add_patch(Rectangle((-15, 0), 30, 30, fill=False, ls=(0, (5, 4)), lw=1.2, ec='#c0392b'))
ax.text(15.6, 34.0, '30.0 cm cube\n(device + cup must fit)', fontsize=9, color='#c0392b', va='bottom')

# base
ax.add_patch(Rectangle((-9.5, 0), 19, BASE_T, fc='#efe3c8', ec=TEXT, lw=1))
ax.plot([-9.5, -3], [BASE_T, BASE_T], color=MIR, lw=2.2); ax.plot([3, 9.5], [BASE_T, BASE_T], color=MIR, lw=2.2)
ax.plot([-3, 3], [BASE_T, BASE_T], color=BLK, lw=3.2)

# funnel walls (mirror inside)
for s in (-1, 1):
    xs, ys = s * R, Z + y0
    ax.plot(xs, ys, color='#444', lw=3.6, solid_capstyle='butt')
    ax.plot(xs - s * 0.25, ys, color=MIR, lw=1.8)
    for zj, rj in zip(Z[1:3], R[1:3]):     # stiffening hoops
        ax.add_patch(Rectangle((s * rj + (0.15 if s > 0 else -0.85), zj + y0 - 1.2), 0.7, 2.4, fc='#999', ec='#444', lw=0.6))

# cup, water, sleeve
cz = np.array([0, CUP_H]) + y0
ax.add_patch(Polygon([[-CUP_R0, y0], [CUP_R0, y0], [CUP_R1, CUP_H + y0], [-CUP_R1, CUP_H + y0]],
                     closed=True, fill=False, ec='#666', ls=(0, (3, 2)), lw=1.2))
ax.add_patch(Polygon([[-CUP_R0, y0], [CUP_R0, y0], [cupr(WATER_H), WATER_H + y0], [-cupr(WATER_H), WATER_H + y0]],
                     closed=True, fc='#cfe6ff', ec='none'))
for s in (-1, 1):
    ax.plot([s * (CUP_R0 + 0.12), s * (cupr(SLEEVE_H) + 0.12)], [y0, SLEEVE_H + y0], color=BLK, lw=3.4, solid_capstyle='butt')

# lamp: clamp reflector + R40 bulb, bulb bottom at HB
bulb = plt.Circle((0, HB + 6.35), 6.35, fc='#fff6d6', ec='#b38f00', lw=1.2); ax.add_patch(bulb)
ax.add_patch(Polygon([[-10.8, HB + 7.2], [10.8, HB + 7.2], [4.2, HB + 17.5], [-4.2, HB + 17.5]], closed=True,
                     fc='#d9d9d9', ec='#555', lw=1.2))
ax.add_patch(bulb)   # bulb in front of reflector
ax.add_patch(Rectangle((-1.4, HB + 17.5), 2.8, 3.2, fc='#888', ec='#444'))
ax.text(12, HB + 13.5, "Supervisor's clamp lamp\nmetal reflector, clear\n100–125 W heat bulb", fontsize=9, color=TEXT, va='center')

# axis
ax.plot([0, 0], [-1, HB], color='#999', lw=0.8, ls='-.')

# rays: 2D meridional trace from bulb bottom area, reflect off the right wall
segs = [((R[i], Z[i] + y0), (R[i + 1], Z[i + 1] + y0)) for i in range(3)]
def trace(p, d, maxb=6):
    pts = [p]
    for _ in range(maxb):
        best = None
        for (a, b) in segs:
            a, b = np.array(a), np.array(b); e = b - a
            M = np.array([d, -e]).T
            if abs(np.linalg.det(M)) < 1e-9: continue
            t, u = np.linalg.solve(M, a - p)
            if t > 1e-6 and 0 <= u <= 1 and (best is None or t < best[0]): best = (t, e)
        # target: cup side (sleeve) or water surface or floor
        tc = []
        if d[1] < 0:
            tw = (WATER_H + y0 - p[1]) / d[1]
            if tw > 1e-6 and abs(p[0] + tw * d[0]) <= cupr(WATER_H): tc.append(tw)
            # sleeve outer line x = cupr(z)+0.12 for z<SLEEVE_H
        if best is not None and (not tc or best[0] < min(tc)):
            t, e = best; p = p + t * d; pts.append(p)
            n = np.array([e[1], -e[0]]); n /= np.linalg.norm(n); d = d - 2 * np.dot(d, n) * n
            continue
        if tc:
            pts.append(p + min(tc) * d); return np.array(pts), 'water'
        # check sleeve hit numerically
        for t in np.linspace(0, 60, 6000):
            q = p + t * d
            if q[1] <= SLEEVE_H + y0 and abs(q[0]) <= cupr(q[1] - y0) + 0.12:
                pts.append(q); return np.array(pts), 'sleeve'
            if q[1] < y0: break
        pts.append(p + 10 * d); return np.array(pts), 'miss'
    return np.array(pts), 'miss'

src = np.array([0.0, HB])
for ang, side in [(-71, 1), (-68, -1), (-62, 1), (-79, -1), (-88.5, 1)]:
    a = np.radians(ang); d = np.array([np.cos(a), np.sin(a)])
    pts, hit = trace(src.copy(), d)
    if side < 0: pts = pts * np.array([-1, 1])
    if hit != 'miss':
        ax.plot(pts[:, 0], pts[:, 1], color='#e08a00', lw=0.9, alpha=0.9)
        ax.annotate('', xy=pts[-1], xytext=pts[-1] - (pts[-1] - pts[-2]) / np.linalg.norm(pts[-1] - pts[-2]) * 1.2,
                    arrowprops=dict(arrowstyle='->', color='#e08a00', lw=0.9))
    print(ang, side, hit, np.round(pts[-1], 2))

# dimensions
def vdim(x, z1, z2, txt, off=0.6, rot=90):
    ax.annotate('', xy=(x, z1), xytext=(x, z2), arrowprops=dict(arrowstyle='<->', color=DIM, lw=0.9))
    ax.text(x + off, (z1 + z2) / 2, txt, fontsize=9, color=DIM, rotation=rot, va='center', ha='left')
vdim(-39, 0, HB, 'bulb bottom above table:\n40–50 Regionals · 40–55 States · 40–65 Nationals', off=0.7)
ax.annotate('', xy=(-14.52, 31.8), xytext=(14.52, 31.8), arrowprops=dict(arrowstyle='<->', color=DIM, lw=0.9))
ax.text(0, 32.3, 'top opening Ø29.0 inside (≤ 29.5 outside, with tape)', fontsize=9, color=DIM, ha='center')

# radius labels (left)
for zj, rj in zip(Z, R):
    ax.text(-rj - 1.2, zj + y0 + (1.3 if zj == 0 else 0), f'r {rj:.2f}', fontsize=8.5, color=MIR, ha='right', va='center')

# callouts
def call(txt, xy, xyt, ha='left'):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=8.8, color=TEXT, ha=ha, va='center',
                arrowprops=dict(arrowstyle='-', color='#777', lw=0.8))
call('funnel: 3 flat-cut poster-board bands,\nself-adhesive mirror film inside,\n29.5 cm tall (0–10 / 10–20 / 20–29.5)', (12.9, 16.5), (22.3, 19.0))
call('poster-board hoop +\nfoil tape at each joint', (14.4, 20.35), (22.3, 26.5))
call("supervisor's 9 oz cup\n(lifts straight out)", (-3.4, 8.0), (-19.5, 5.5), ha='right')
call('snug black soda-can sleeve\nlower 4.5 cm, overlap untaped\n(springs onto the cup)', (3.25, 3.0), (22.3, 6.3))
call('100 mL water ≈ 3.7 cm deep', (0.8, 1.8), (-16.6, -3.6), ha='right')
call('base: 2 poster-board discs Ø19\nmirror on top, black pad Ø6 under cup', (6.5, 0.3), (22.3, -3.8))

ax.text(-40.5, 73.5, 'Thermodynamics C 2027 — device as built (v2.1 3-band CPC funnel)', fontsize=12.5, color=TEXT, weight='bold')
ax.text(-40.5, 71.2, 'Cross-section, to scale in cm (base thickness exaggerated). No lid, no insulation, no foam, no power.',
        fontsize=9, color=DIM)
ax.text(-40.5, -7.6, 'Model (not measured; 100 W lamp output assumed): absorbs ~41 / 35 / 30 % of the light, gain ~42 / 36 / 31 °C '
        'in 10 min at 40 / 50 / 55 cm.\nOrange lines: sample light paths traced off the drawn mirror walls.',
        fontsize=8.3, color=DIM, va='center')

fig.savefig('Images/device-diagram.png', bbox_inches='tight', facecolor='white')
print('saved')
