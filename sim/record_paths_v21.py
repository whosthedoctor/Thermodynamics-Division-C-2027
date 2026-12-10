#!/usr/bin/env python3
"""Record sample ray paths for the v2.1 funnel (radii x0.98, 29.5 cm tall) at
bulb heights 40/45/50/55 cm, using the same axisymmetric tracer as the scores
(record_paths.py patches + feasibility_trim.py geometry). Output: ../viz/rays_v21.json"""
import inspect, json, textwrap
import numpy as np
import parabolic as P
import record_paths as RP  # reuse REC patch list (module runs its own export on import)

zn0 = np.linspace(P._Z_CPC_T[0], 30.0, 4); rn0 = np.interp(zn0, P._Z_CPC_T, P._R_CPC_T)
ZTOP = 29.5
zc = np.array([zn0[0], zn0[1], zn0[2], ZTOP]); rc = np.interp(zc, zn0, rn0) * 0.98
sl = np.diff(zc) / np.diff(rc)
src = textwrap.dedent(inspect.getsource(P.trace_axisym)).replace("30.0", "ZTOP")
for a, b in RP.REC + [("        energy = energy[refl] * R_WALL\n", "        energy = energy[refl] * R_WALL\n        ids = ids[refl]\n"),
                      ("    return absorbed / n_rays, entering", "    return paths, fate, absorbed / n_rays")]:
    assert a in src, a
    src = src.replace(a, b, 1)
g = dict(vars(P)); g.update(ZTOP=ZTOP, _R_CPC_TOP=rc[-1],
    cpc_z=lambda r: np.interp(r, rc, zc), cpc_dz=lambda r: sl[np.clip(np.searchsorted(rc, r) - 1, 0, 2)])
exec(src, g)
out = {"nodes": [[round(float(z), 3), round(float(r), 3)] for z, r in zip(zc, rc)], "heights": {}}
for H in (40, 45, 50, 55):
    pp, ff, frac = g["trace_axisym"](float(H), "cpc", n_rays=4000, seed=11)
    rng = np.random.default_rng(H)
    cup = [i for i in range(len(pp)) if ff[i] == "cup"]; oth = [i for i in range(len(pp)) if ff[i] != "cup"]
    k = 220; nc = round(k * len(cup) / len(pp))
    idx = list(rng.choice(cup, nc, replace=False)) + list(rng.choice(oth, k - nc, replace=False))
    out["heights"][str(H)] = {"absorbed_pct": round(float(frac) * 100, 1),
        "cup_share_entering": round(len(cup) / len(pp), 3),
        "rays": [{"f": ff[i][0], "p": [[round(c, 2) for c in pt] for pt in pp[i]]} for i in idx]}
    print(H, len(pp), round(len(cup) / len(pp), 3), round(float(frac) * 100, 1))
json.dump(out, open("../viz/rays_v21.json", "w"), separators=(",", ":"))
