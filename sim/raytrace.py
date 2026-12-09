#!/usr/bin/env python3
"""Monte Carlo ray trace: heat lamp -> square reflective funnel -> cup of water.

Units: cm. Origin at the Testing Surface (table), z up, lamp centred on axis.

Lamp model (ASSUMPTION, to be calibrated with the real lamp):
  - emitting disk of radius LAMP_R at the bulb's bottommost point (height Hb),
  - downward cos^n intensity distribution (n=4.8 -> ~60 deg full beam angle),
  - P_RAD watts of radiant power leaving the disk downward.

Device:
  - cup sits on the device floor at height Zf; 9 oz cup = frustum,
    bottom radius 2.75, top radius 3.75, height 10 (rule 4.g: ~3.9-4.0 in tall,
    ~2.9-3.0 in mouth). Only the 100 mL of water (plus a black sleeve on the
    cup's outside up to the water line) counts as the absorber.
  - square well of half-width B from the floor up to Zb (vertical foil walls),
  - square pyramid frustum from half-width B at Zb up to half-width A at Ht
    (foil walls), open top (the aperture).
  - floor around the cup is foil.
Specular reflections with reflectance R_WALL; absorber absorptance ALPHA.
"""
import numpy as np

CUP_R0, CUP_R1, CUP_H = 2.75, 3.75, 10.0
SLOPE = (CUP_R1 - CUP_R0) / CUP_H


def water_height(vol=100.0):
    # solve pi * integral_0^h (r0 + s z)^2 dz = vol
    lo, hi = 0.0, CUP_H
    for _ in range(60):
        h = (lo + hi) / 2
        v = np.pi * (((CUP_R0 + SLOPE * h) ** 3 - CUP_R0 ** 3) / (3 * SLOPE))
        lo, hi = (h, hi) if v < vol else (lo, h)
    return h


HW = water_height()
RW = CUP_R0 + SLOPE * HW


def lamp_rays(n_rays, Hb, rng, lamp_r=6.3, n_exp=4.8):
    rr = lamp_r * np.sqrt(rng.random(n_rays))
    ph = 2 * np.pi * rng.random(n_rays)
    p = np.stack([rr * np.cos(ph), rr * np.sin(ph), np.full(n_rays, Hb)], 1)
    # cos^n distribution about -z: cos(theta) = u^(1/(n+1))
    ct = rng.random(n_rays) ** (1.0 / (n_exp + 1))
    st = np.sqrt(1 - ct ** 2)
    ph2 = 2 * np.pi * rng.random(n_rays)
    d = np.stack([st * np.cos(ph2), st * np.sin(ph2), -ct], 1)
    return p, d


def hit_cup(p, d, Zf):
    """Distance to the water body (frustum solid Zf..Zf+HW), inf if missed."""
    t_best = np.full(len(p), np.inf)
    # top disk (water surface) at z = Zf+HW, coming from above
    zt = Zf + HW
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (zt - p[:, 2]) / d[:, 2]
    q = p + t[:, None] * d
    ok = (t > 1e-6) & (q[:, 0] ** 2 + q[:, 1] ** 2 <= RW ** 2) & (d[:, 2] < 0)
    t_best = np.where(ok, np.minimum(t_best, t), t_best)
    # cone side: x^2+y^2 = (a + s z)^2, with a = CUP_R0 - s*Zf
    a = CUP_R0 - SLOPE * Zf
    s = SLOPE
    A = d[:, 0] ** 2 + d[:, 1] ** 2 - (s * d[:, 2]) ** 2
    Bq = 2 * (p[:, 0] * d[:, 0] + p[:, 1] * d[:, 1] - (a + s * p[:, 2]) * s * d[:, 2])
    C = p[:, 0] ** 2 + p[:, 1] ** 2 - (a + s * p[:, 2]) ** 2
    disc = Bq ** 2 - 4 * A * C
    good = disc >= 0
    sq = np.sqrt(np.where(good, disc, 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        for sgn in (-1, 1):
            t = (-Bq + sgn * sq) / (2 * A)
            z = p[:, 2] + t * d[:, 2]
            ok = good & (t > 1e-6) & (z >= Zf) & (z <= Zf + HW)
            t_best = np.where(ok, np.minimum(t_best, t), t_best)
    return t_best


def trace(Hb, Ht, B, Zb, Zf, n_rays=200_000, R_WALL=0.88, ALPHA=0.9,
          concentrator=True, seed=1, n_exp=4.8, max_bounce=30):
    rng = np.random.default_rng(seed)
    p, d = lamp_rays(n_rays, Hb, rng, n_exp=n_exp)
    A = 15.0
    energy = np.ones(n_rays)
    absorbed = 0.0
    if not concentrator:
        t = hit_cup(p, d, Zf)
        return ALPHA * np.isfinite(t).sum() / n_rays
    # propagate to aperture plane
    t = (Ht - p[:, 2]) / d[:, 2]
    p = p + t[:, None] * d
    inside = (np.abs(p[:, 0]) <= A) & (np.abs(p[:, 1]) <= A)
    p, d, energy = p[inside], d[inside], energy[inside]
    k = (A - B) / (Ht - Zb)
    for _ in range(max_bounce):
        if len(p) == 0:
            break
        n = len(p)
        tc = hit_cup(p, d, Zf)
        tmin = tc.copy()
        normal = np.zeros((n, 3))
        kind = np.where(np.isfinite(tc), 1, 0)  # 1 = cup
        with np.errstate(divide="ignore", invalid="ignore"):
            # floor
            tf = (Zf - p[:, 2]) / d[:, 2]
            ok = (tf > 1e-6) & (d[:, 2] < 0) & (tf < tmin)
            tmin = np.where(ok, tf, tmin); kind = np.where(ok, 2, kind)
            normal[ok] = [0, 0, 1]
            # aperture exit
            ta = (Ht - p[:, 2]) / d[:, 2]
            ok = (ta > 1e-6) & (d[:, 2] > 0) & (ta < tmin)
            tmin = np.where(ok, ta, tmin); kind = np.where(ok, 3, kind)
            for axis in (0, 1):
                for sgn in (1, -1):
                    pa, da = sgn * p[:, axis], sgn * d[:, axis]
                    # vertical well wall: pa + t da = B, z in [Zf, Zb]
                    tw = (B - pa) / da
                    zw = p[:, 2] + tw * d[:, 2]
                    ok = (tw > 1e-6) & (da > 0) & (zw >= Zf - 1e-9) & (zw <= Zb) & (tw < tmin)
                    nv = np.zeros(3); nv[axis] = -sgn
                    tmin = np.where(ok, tw, tmin); kind = np.where(ok, 4, kind)
                    normal[ok] = nv
                    # pyramid wall: pa + t da = B + k (z - Zb), z in [Zb, Ht]
                    tp = (B + k * (p[:, 2] - Zb) - pa) / (da - k * d[:, 2])
                    zp = p[:, 2] + tp * d[:, 2]
                    ok = (tp > 1e-6) & (zp >= Zb) & (zp <= Ht + 1e-9) & (tp < tmin) & ((da - k * d[:, 2]) > 0)
                    nv = np.zeros(3); nv[axis] = -sgn; nv[2] = k
                    nv /= np.linalg.norm(nv)
                    tmin = np.where(ok, tp, tmin); kind = np.where(ok, 5, kind)
                    normal[ok] = nv
        cup = kind == 1
        absorbed += ALPHA * energy[cup].sum()
        refl = (kind == 2) | (kind == 4) | (kind == 5)
        # floor directly under the cup is impossible (cup is a solid), so all floor hits are foil
        p = p[refl] + tmin[refl, None] * d[refl]
        nrm = normal[refl]
        dd = d[refl]
        d = dd - 2 * (dd * nrm).sum(1)[:, None] * nrm
        energy = energy[refl] * R_WALL
    return absorbed / n_rays  # fraction of lamp downward radiant power absorbed


if __name__ == "__main__":
    print(f"water height {HW:.2f} cm, water-surface radius {RW:.2f} cm")
