#!/usr/bin/env python3
"""Ray trace v2: square reflector with a piecewise-linear wall profile.

Builds as 4 walls x N flat trapezoid panels (cardboard + mylar), so any
profile this file can describe is buildable with flat sheets.

Units cm, z up from the Testing Surface. Lamp model is an ASSUMPTION
(emitting disk at the bulb's bottommost point, cos^n downward); calibrate
with the real lamp. See raytrace.py for the cup/water geometry.

Options:
  nodes   list of (z, half_width) from the cup floor Zf up to the aperture,
          z increasing, half_width non-decreasing.
  glaze   None, or (T, Rback): clear film across the aperture. Entering rays
          keep fraction T; rays leaving upward are sent back down with
          fraction Rback (specular), the rest is lost.
  lid     True: a clear film disk over the cup mouth (transmission T_lid
          for rays crossing the cup mouth plane). Only matters for heat loss
          (convection/evaporation), optical cost applied as T_lid.
"""
import numpy as np
from raytrace import hit_cup, lamp_rays, HW, RW, CUP_H


def trace2(Hb, nodes, n_rays=40_000, R_WALL=0.88, ALPHA=0.9, seed=1,
           n_exp=4.8, glaze=None, max_bounce=40, lamp_r=6.3, return_parts=False):
    rng = np.random.default_rng(seed)
    p, d = lamp_rays(n_rays, Hb, rng, lamp_r=lamp_r, n_exp=n_exp)
    Zf = nodes[0][0]
    Ht, A = nodes[-1]
    t = (Ht - p[:, 2]) / d[:, 2]
    p = p + t[:, None] * d
    inside = (np.abs(p[:, 0]) <= A) & (np.abs(p[:, 1]) <= A)
    entered = inside.mean()
    p, d = p[inside], d[inside]
    energy = np.ones(len(p)) * (glaze[0] if glaze else 1.0)
    segs = []
    for (z0, w0), (z1, w1) in zip(nodes[:-1], nodes[1:]):
        segs.append((z0, z1, w0, (w1 - w0) / (z1 - z0)))
    absorbed = 0.0
    for _ in range(max_bounce):
        if len(p) == 0:
            break
        n = len(p)
        tmin = hit_cup(p, d, Zf)
        kind = np.where(np.isfinite(tmin), 1, 0)
        normal = np.zeros((n, 3))
        with np.errstate(divide="ignore", invalid="ignore"):
            tf = (Zf - p[:, 2]) / d[:, 2]
            ok = (tf > 1e-6) & (d[:, 2] < 0) & (tf < tmin)
            tmin = np.where(ok, tf, tmin); kind = np.where(ok, 2, kind); normal[ok] = [0, 0, 1]
            ta = (Ht - p[:, 2]) / d[:, 2]
            ok = (ta > 1e-6) & (d[:, 2] > 0) & (ta < tmin)
            tmin = np.where(ok, ta, tmin); kind = np.where(ok, 3, kind)
            for axis in (0, 1):
                for sgn in (1, -1):
                    pa, da = sgn * p[:, axis], sgn * d[:, axis]
                    for (z0, z1, w0, k) in segs:
                        den = da - k * d[:, 2]
                        tp = (w0 + k * (p[:, 2] - z0) - pa) / den
                        zp = p[:, 2] + tp * d[:, 2]
                        ok = (tp > 1e-6) & (den > 0) & (zp >= z0 - 1e-9) & (zp <= z1 + 1e-9) & (tp < tmin)
                        nv = np.zeros(3); nv[axis] = -sgn; nv[2] = k
                        nv /= np.linalg.norm(nv)
                        tmin = np.where(ok, tp, tmin); kind = np.where(ok, 5, kind)
                        normal[ok] = nv
        cup = kind == 1
        absorbed += ALPHA * energy[cup].sum()
        refl = (kind == 2) | (kind == 5)
        back = kind == 3
        newp = [p[refl] + tmin[refl, None] * d[refl]]
        dd = d[refl]; nrm = normal[refl]
        newd = [dd - 2 * (dd * nrm).sum(1)[:, None] * nrm]
        newe = [energy[refl] * R_WALL]
        if glaze and back.any():
            newp.append(p[back] + tmin[back, None] * d[back])
            db = d[back].copy(); db[:, 2] *= -1
            newd.append(db); newe.append(energy[back] * glaze[1])
        p = np.concatenate(newp); d = np.concatenate(newd); energy = np.concatenate(newe)
        keep = energy > 1e-3
        p, d, energy = p[keep], d[keep], energy[keep]
    frac = absorbed / n_rays
    if return_parts:
        return frac, entered
    return frac


def straight(Zf, wellh, B, Ht=30.0, A=15.0):
    return [(Zf, B), (Zf + wellh, B), (Ht, A)]
