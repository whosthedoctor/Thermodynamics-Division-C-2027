#!/usr/bin/env python3
"""Record sample ray paths from the same tracers used for the scores, for the
3D diagram. Patches the tracer source to carry ray ids and log hit points, so
the drawn rays follow exactly the physics that produced the numbers.
Output: ../viz/rays.json"""
import inspect, json, textwrap
import numpy as np
import parabolic as P, raytrace2 as R2

HB = 50.0


def patched(fn, mod, extra):
    src = textwrap.dedent(inspect.getsource(fn))
    for a, b in extra:
        assert a in src, a
        src = src.replace(a, b, 1)
    ns = dict(vars(mod))
    exec(src, ns)
    return ns[fn.__name__]


REC = [
    ("p, d = lamp_rays(", "_P0 = None\n    p, d = lamp_rays("),
    ("    p, d = p[inside], d[inside]\n",
     "    _P0 = (p - t[:, None] * d)[inside]\n    p, d = p[inside], d[inside]\n"
     "    ids = np.arange(len(p)); paths = [[_P0[i].tolist(), p[i].tolist()] for i in range(len(p))]\n"
     "    fate = ['lost'] * len(p)\n"),
    ("        cup = kind == 1\n",
     "        for i in range(n):\n"
     "            if kind[i] in (1, 2, 3, 4, 5):\n"
     "                q = p[i] + tmin[i] * d[i]\n"
     "                if kind[i] == 3: q = q + 8 * d[i]\n"
     "                paths[ids[i]].append(q.tolist())\n"
     "                if kind[i] == 1: fate[ids[i]] = 'cup'\n"
     "                if kind[i] == 3: fate[ids[i]] = 'out'\n"
     "            else:\n"
     "                paths[ids[i]].append((p[i] + 12 * d[i]).tolist()); fate[ids[i]] = 'out'\n"
     "        cup = kind == 1\n"),
]
axis = patched(P.trace_axisym, P, REC + [
    ("        energy = energy[refl] * R_WALL\n", "        energy = energy[refl] * R_WALL\n        ids = ids[refl]\n"),
    ("    return absorbed / n_rays, entering", "    return paths, fate"),
])
sq = patched(R2.trace2, R2, REC + [
    ("        p = np.concatenate(newp)", "        ids = ids[refl]\n        p = np.concatenate(newp)"),
    ("        p, d, energy = p[keep], d[keep], energy[keep]", "        p, d, energy, ids = p[keep], d[keep], energy[keep], ids[keep]"),
    ("    frac = absorbed / n_rays", "    return paths, fate"),
])

zn = np.array([0, 10, 20, 30.])
rn = np.interp(zn, P._Z_CPC_T, P._R_CPC_T)
sl = np.diff(zn) / np.diff(rn)
P5 = [(0.6, 4.2), (6.5, 7.8), (12.4, 9.7), (18.3, 10.5), (24.1, 14.7), (30.0, 15.0)]


def set_faceted():
    P.cpc_z = lambda r: np.interp(r, rn, zn)
    P.cpc_dz = lambda r: sl[np.clip(np.searchsorted(rn, r) - 1, 0, 2)]
    axis.__globals__['cpc_z'] = P.cpc_z
    axis.__globals__['cpc_dz'] = P.cpc_dz


def sample(paths, fate, k=260, seed=0):
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(paths), size=min(k, len(paths)), replace=False)
    return [{"f": fate[i], "p": [[round(c, 2) for c in pt] for pt in paths[i]]} for i in idx]


out = {"Hb": HB, "designs": {}}
pp, ff = sq(HB, P5, n_rays=3000, seed=11)
out["designs"]["square5"] = sample(pp, ff)
for key, prof in [("cone", "cone"), ("parab", "parab")]:
    pp, ff = axis(HB, prof, n_rays=3000, seed=11)
    out["designs"][key] = sample(pp, ff)
set_faceted()
pp, ff = axis(HB, "cpc", n_rays=3000, seed=11)
out["designs"]["cpc3"] = sample(pp, ff)
for k, v in out["designs"].items():
    c = sum(r["f"] == "cup" for r in v) / len(v)
    print(k, len(v), "cup share of entering sample", round(c, 3))
out["profiles"] = {
    "square5": P5,
    "cone": [(P.cone_z(8.0), 8.0), (30.0, 15.0)],
    "parab": [(float(P.parab_z(r)), float(r)) for r in np.linspace(8, 15, 20)],
    "cpc3": [(float(z), float(r)) for z, r in zip(zn, rn)],
}
json.dump(out, open("../viz/rays.json", "w"))
