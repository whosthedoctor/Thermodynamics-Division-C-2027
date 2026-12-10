#!/usr/bin/env python3
"""Compare concentrator profiles for the Thermodynamics C 2027 device.

Axisymmetric ray trace (same lamp model, cup, reflectance and conventions as
raytrace.py, which is imported for lamp_rays / hit_cup / water height).
Units: cm. Origin at the table, z up, lamp centred on axis.

Profiles compared (all 30 cm tall, circular aperture radius 15 cm unless noted):
  (a) v0 straight SQUARE funnel -- from raytrace.py (not reproduced here).
  (b) straight CONE of revolution, aperture radius 15, well radius 8.
      Same profile slope as v0; isolates square-vs-round aperture area.
  (c) PARABOLOID of revolution, focus at the water surface (z = HW).
      Vertex and focal length fixed by: focus at (0, HW), surface passes
      through the aperture rim (r=15, z=30). Well is the vertical cylinder
      r=8 from the floor up to where the paraboloid reaches r=8.
  (d) truncated COMPOUND PARABOLIC CONCENTRATOR (3D, revolved 2D CPC),
      exit radius 8, acceptance angle asin(8/15). A full CPC at this ratio
      would be ~36.5 cm tall, over the 30 cm limit, so it is truncated at
      z=30 (aperture radius shrinks accordingly).

Why a curved profile may NOT win: the lamp is a close, extended, divergent
source (disk radius 6.3 cm at 40-65 cm), not a distant point source and not
a point at the focus. A paraboloid images a *parallel* beam to its focus;
rays from this lamp arrive over a wide range of angles, so they land
smeared around the focus (coma) and many hit the tall well walls instead
of the cup, paying an extra 12% per bounce. A CPC only accepts rays within
its acceptance angle; lamp rays arriving steeper than that escape out the
top. The straight funnel has no such angular selectivity.
"""
import numpy as np

from raytrace import lamp_rays, hit_cup, HW, RW

A_AP = 15.0   # aperture radius (cm)
B_WELL = 8.0  # well radius (cm)
ZF = 0.0      # floor height


# ---------------------------------------------------------------- profiles
def cone_z(r):
    """Straight cone: z=2 at r=8, z=30 at r=15 (same slope as v0)."""
    return 2.0 + (r - B_WELL) * (28.0 / 7.0)


def cone_dz(r):
    return np.full(np.shape(r), 4.0)


# Paraboloid: z = zv + r^2 / (4 f), focus at zf = zv + f = HW, z(15) = 30.
_ZF_PAR = HW
_F_PAR = (-(30.0 - _ZF_PAR) + np.sqrt((30.0 - _ZF_PAR) ** 2 + 225.0)) / 2.0
_ZV_PAR = _ZF_PAR - _F_PAR


def parab_z(r):
    return _ZV_PAR + np.asarray(r) ** 2 / (4.0 * _F_PAR)


def parab_dz(r):
    return np.asarray(r) / (2.0 * _F_PAR)


# --- CPC profile (revolved 2D CPC), derived from the parabola definition.
# Right branch: focus at the opposite exit edge F = (-a', 0); axis tilted
# theta_a to the left of vertical; focal length f = a' (1 + sin theta_a).
# Polar form about the focus: rho(psi) = 2 f / (1 - cos psi), psi measured
# from the axis direction. Verified numerically: the profile passes through
# the exit edge (a', 0) and the aperture rim (a'/sin theta_a,
# (a' + a'/sin theta_a) cot theta_a).
def _cpc_profile(a_prime=8.0, a_ap=15.0, n=4000):
    theta = np.arcsin(a_prime / a_ap)
    f = a_prime * (1.0 + np.sin(theta))
    phi_a = np.pi / 2.0 + theta          # axis direction angle
    psi0 = -phi_a                        # exit edge (a', 0)
    # aperture rim: direction of (a_ap + a', L) from F
    L_full = (a_ap + a_prime) / np.tan(theta)
    ang1 = np.arctan2(L_full, a_ap + a_prime)
    psi1 = ang1 - phi_a
    psi = np.linspace(psi0, psi1, n)
    rho = 2.0 * f / (1.0 - np.cos(psi))
    ang = phi_a + psi
    x = -a_prime + rho * np.cos(ang)
    y = rho * np.sin(ang)
    return x, y, theta, L_full


_R_CPC, _Z_CPC, _THETA_CPC, _L_CPC_FULL = _cpc_profile()
# Truncate at the 30 cm height limit: keep z <= 30, aperture = r at z = 30.
_keep = _Z_CPC <= 30.0
_R_CPC_T = _R_CPC[_keep]
_Z_CPC_T = _Z_CPC[_keep]
_R_CPC_TOP = float(_R_CPC_T[-1])
_DZ_CPC_T = np.gradient(_Z_CPC_T, _R_CPC_T)


def cpc_z(r):
    return np.interp(r, _R_CPC_T, _Z_CPC_T)


def cpc_dz(r):
    return np.interp(r, _R_CPC_T, _DZ_CPC_T)


# ---------------------------------------------------------------- tracer
def _hit_profile(p, d, zfun, dzfun, z_top):
    """First crossing of the surface of revolution z = zfun(r), r in [B, 15].

    Vectorised coarse scan + bisection on g(t) = z_ray(t) - zfun(r_ray(t)).
    Rays are inside the funnel (above the surface, g > 0) until they cross
    it; the crossing is where g changes sign. Returns t (inf if no hit).
    """
    n = len(p)
    t_out = np.full(n, np.inf)
    # upper bound on t: leave z in [-1, 31] or r > 17
    t_lim = np.full(n, 1e9)
    with np.errstate(divide="ignore", invalid="ignore"):
        tz = np.where(d[:, 2] > 1e-9, (31.0 - p[:, 2]) / d[:, 2],
                      np.where(d[:, 2] < -1e-9, (-1.0 - p[:, 2]) / d[:, 2], 1e9))
        t_lim = np.minimum(t_lim, np.where(tz > 0, tz, 1e9))
        # r(t)^2 = 17^2: solve quadratic
        aq = d[:, 0] ** 2 + d[:, 1] ** 2
        bq = 2 * (p[:, 0] * d[:, 0] + p[:, 1] * d[:, 1])
        cq = p[:, 0] ** 2 + p[:, 1] ** 2 - 17.0 ** 2
        disc = bq ** 2 - 4 * aq * cq
        good = (aq > 1e-12) & (disc >= 0)
        sq = np.sqrt(np.where(good, disc, 0.0))
        tr = np.where(good, (-bq + sq) / (2 * np.where(aq == 0, 1, aq)), 1e9)
        tr = np.where((tr > 0) & (tr < 1e9), tr, 1e9)
        t_lim = np.minimum(t_lim, tr)
    t_lim = np.where(np.isfinite(t_lim) & (t_lim > 0), t_lim, 0.0)
    live = t_lim > 1e-6
    if not live.any():
        return t_out
    idx = np.where(live)[0]
    p, d, tl = p[idx], d[idx], t_lim[idx]
    nsc = 40
    ts = tl[:, None] * (np.arange(nsc + 1)[None, :] / nsc)
    px = p[:, 0:1] + ts * d[:, 0:1]
    py = p[:, 1:2] + ts * d[:, 1:2]
    pz = p[:, 2:3] + ts * d[:, 2:3]
    rr = np.sqrt(px ** 2 + py ** 2)
    with np.errstate(invalid="ignore"):
        g = pz - zfun(np.clip(rr, B_WELL, 15.5))
    # mask points outside the profile's radial / vertical range: no crossing
    valid = (rr >= B_WELL) & (rr <= 15.5) & (pz >= zfun(B_WELL) - 1e-9) & (pz <= z_top + 1e-9)
    g = np.where(valid, g, np.inf)
    # first sign change + -> -
    sgn = np.where(g > 0, 1, np.where(g < 0, -1, 0))
    cross = (sgn[:, :-1] == 1) & (sgn[:, 1:] == -1)
    has = cross.any(axis=1)
    if not has.any():
        return t_out
    j = np.argmax(cross, axis=1)  # first crossing interval
    lo = ts[np.arange(len(p)), j]
    hi = ts[np.arange(len(p)), j + 1]
    lo = np.where(has, lo, 0.0)
    hi = np.where(has, hi, 0.0)
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        mx = p[:, 0] + mid * d[:, 0]
        my = p[:, 1] + mid * d[:, 1]
        mz = p[:, 2] + mid * d[:, 2]
        mr = np.sqrt(mx ** 2 + my ** 2)
        gm = mz - zfun(np.clip(mr, B_WELL, 15.5))
        go_up = gm > 0
        lo = np.where(has & go_up, mid, lo)
        hi = np.where(has & ~go_up, mid, hi)
    t_hit = 0.5 * (lo + hi)
    # accept only hits on the real profile (r >= B, z >= profile base)
    mx = p[:, 0] + t_hit * d[:, 0]
    my = p[:, 1] + t_hit * d[:, 1]
    mz = p[:, 2] + t_hit * d[:, 2]
    mr = np.sqrt(mx ** 2 + my ** 2)
    ok = has & (mr >= B_WELL - 1e-6) & (mz >= zfun(B_WELL) - 1e-6) & (t_hit > 1e-6)
    t_out[idx] = np.where(ok, t_hit, np.inf)
    return t_out


def trace_axisym(Hb, profile, n_rays=200_000, R_WALL=0.88, ALPHA=0.9,
                 seed=1, n_exp=4.8, max_bounce=20):
    """Trace one axisymmetric concentrator. profile in {'cone','parab','cpc'}.

    Returns (absorbed_fraction, entering_fraction): absorbed = fraction of
    the lamp's downward radiant power absorbed by water/cup; entering =
    fraction that gets through the aperture at all.
    """
    if profile == "cone":
        zfun, dzfun, z_base, z_top, r_top = cone_z, cone_dz, cone_z(B_WELL), 30.0, A_AP
    elif profile == "parab":
        zfun, dzfun, z_base, z_top, r_top = parab_z, parab_dz, parab_z(B_WELL), 30.0, A_AP
    elif profile == "cpc":
        zfun, dzfun, z_base, z_top, r_top = cpc_z, cpc_dz, 0.0, 30.0, _R_CPC_TOP
    else:
        raise ValueError(profile)
    rng = np.random.default_rng(seed)
    p, d = lamp_rays(n_rays, Hb, rng, n_exp=n_exp)
    # propagate to aperture plane z = 30, keep rays inside the aperture
    t = (30.0 - p[:, 2]) / d[:, 2]
    p = p + t[:, None] * d
    inside = (p[:, 0] ** 2 + p[:, 1] ** 2) <= r_top ** 2
    entering = inside.sum() / n_rays
    p, d = p[inside], d[inside]
    energy = np.ones(len(p))
    absorbed = 0.0
    for _ in range(max_bounce):
        if len(p) == 0:
            break
        n = len(p)
        tc = hit_cup(p, d, ZF)
        tmin = tc.copy()
        normal = np.zeros((n, 3))
        kind = np.where(np.isfinite(tc), 1, 0)  # 1 = cup
        with np.errstate(divide="ignore", invalid="ignore"):
            # floor (foil), r <= 15
            tf = (ZF - p[:, 2]) / d[:, 2]
            qf = p + tf[:, None] * d
            ok = (tf > 1e-6) & (d[:, 2] < 0) & (tf < tmin) & (qf[:, 0] ** 2 + qf[:, 1] ** 2 <= 15.0 ** 2)
            tmin = np.where(ok, tf, tmin); kind = np.where(ok, 2, kind)
            normal[ok] = [0, 0, 1]
            # aperture exit (up through z=30 inside the aperture)
            ta = (30.0 - p[:, 2]) / d[:, 2]
            qa = p + ta[:, None] * d
            ok = (ta > 1e-6) & (d[:, 2] > 0) & (ta < tmin) & (qa[:, 0] ** 2 + qa[:, 1] ** 2 <= r_top ** 2)
            tmin = np.where(ok, ta, tmin); kind = np.where(ok, 3, kind)
            # vertical well wall, r = B, z in [ZF, z_base]
            aq = d[:, 0] ** 2 + d[:, 1] ** 2
            bq = 2 * (p[:, 0] * d[:, 0] + p[:, 1] * d[:, 1])
            cq = p[:, 0] ** 2 + p[:, 1] ** 2 - B_WELL ** 2
            disc = bq ** 2 - 4 * aq * cq
            good = (aq > 1e-12) & (disc >= 0)
            sq = np.sqrt(np.where(good, disc, 0.0))
            aq_safe = np.where(aq == 0, 1, aq)
            t1 = (-bq - sq) / (2 * aq_safe)
            t2 = (-bq + sq) / (2 * aq_safe)
            # Both roots: a ray may ENTER the well cylinder above the wall
            # top (z > z_base, no hit) and EXIT through the wall below it
            # (a hit). Accept the nearest root whose z is on the wall.
            z1 = p[:, 2] + t1 * d[:, 2]
            z2 = p[:, 2] + t2 * d[:, 2]
            c1 = good & (t1 > 1e-6) & (z1 >= ZF - 1e-9) & (z1 <= z_base + 1e-9)
            c2 = good & (t2 > 1e-6) & (z2 >= ZF - 1e-9) & (z2 <= z_base + 1e-9)
            tw = np.where(c1, t1, np.where(c2, t2, np.inf))
            zw = p[:, 2] + tw * d[:, 2]
            ok = good & (tw > 1e-6) & (zw >= ZF - 1e-9) & (zw <= z_base + 1e-9) & (tw < tmin)
            tmin = np.where(ok, tw, tmin); kind = np.where(ok, 4, kind)
            # well-wall normal: points toward the axis
            qw = p + np.where(ok, tw, 0)[:, None] * d
            rw = np.sqrt(qw[:, 0] ** 2 + qw[:, 1] ** 2)
            nv = np.zeros((n, 3))
            nv[:, 0] = -qw[:, 0] / np.where(rw == 0, 1, rw)
            nv[:, 1] = -qw[:, 1] / np.where(rw == 0, 1, rw)
            normal[ok] = nv[ok]
        # reflector profile
        tp = _hit_profile(p, d, zfun, dzfun, z_top)
        ok = (tp > 1e-6) & (tp < tmin)
        if ok.any():
            qp = p + tp[:, None] * d
            rp = np.sqrt(qp[:, 0] ** 2 + qp[:, 1] ** 2)
            sl = dzfun(np.clip(rp, B_WELL, 15.5))
            nv = np.zeros((n, 3))
            nv[:, 0] = -sl * qp[:, 0] / np.where(rp == 0, 1, rp)
            nv[:, 1] = -sl * qp[:, 1] / np.where(rp == 0, 1, rp)
            nv[:, 2] = 1.0
            with np.errstate(invalid="ignore", divide="ignore"):
                nv = nv / np.linalg.norm(nv, axis=1, keepdims=True)
            nv = np.where(np.isfinite(nv), nv, 0.0)
            tmin = np.where(ok, tp, tmin); kind = np.where(ok, 5, kind)
            normal[ok] = nv[ok]
        cup = kind == 1
        absorbed += ALPHA * energy[cup].sum()
        refl = (kind == 2) | (kind == 4) | (kind == 5)
        p = p[refl] + tmin[refl, None] * d[refl]
        nrm = normal[refl]
        dd = d[refl]
        d = dd - 2 * (dd * nrm).sum(1)[:, None] * nrm
        energy = energy[refl] * R_WALL
    return absorbed / n_rays, entering


if __name__ == "__main__":
    print(f"water height {HW:.2f} cm, water-surface radius {RW:.2f} cm")
    print(f"paraboloid: f = {_F_PAR:.3f} cm, vertex z = {_ZV_PAR:.3f} cm, "
          f"profile base (r=8) z = {parab_z(B_WELL):.2f} cm")
    print(f"CPC: acceptance angle {np.degrees(_THETA_CPC):.2f} deg, "
          f"full length {_L_CPC_FULL:.2f} cm (over the 30 cm limit), "
          f"truncated aperture radius at z=30: {_R_CPC_TOP:.2f} cm")
    print()
    print("Design comparison, R = 0.88, 200k rays, seed 1")
    print(f"{'design':<28}{'Hb=40':>10}{'Hb=50':>10}{'Hb=65':>10}")
    for prof, label in [("cone", "straight cone (round)"),
                        ("parab", "paraboloid, focus@water"),
                        ("cpc", "truncated CPC")]:
        row = []
        for Hb in (40, 50, 65):
            a, e = trace_axisym(Hb, prof, n_rays=200_000, R_WALL=0.88, seed=1)
            row.append(a * 100)
        print(f"{label:<28}{row[0]:>9.2f}%{row[1]:>9.2f}%{row[2]:>9.2f}%")
