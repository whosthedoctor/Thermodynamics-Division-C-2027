#!/usr/bin/env python3
"""Optimise the square reflector wall profile (piecewise linear, buildable
from flat panels). Objective: mean absorbed fraction over bulb heights
40/45/50/55 cm (Regionals + States range). Common random numbers so the
search sees a smooth objective; winners are re-scored with fresh rays."""
import json, sys
import numpy as np
from raytrace2 import trace2

HEIGHTS = [40, 45, 50, 55]
NSEG = int(sys.argv[1]) if len(sys.argv) > 1 else 4
ITERS = int(sys.argv[2]) if len(sys.argv) > 2 else 300
rng = np.random.default_rng(7)
CUP_CLEAR = 4.2  # min half-width at cup level (cup top radius 3.75)


def decode(x):
    zf = 18.0 * x[0]                      # cup floor height 0..18 (cup top <= 28)
    zs = np.linspace(zf, 30.0, NSEG + 1)
    ws = [CUP_CLEAR + (15 - CUP_CLEAR) * x[1]]
    for i in range(2, NSEG + 1):
        ws.append(ws[-1] + (15 - ws[-1]) * x[i])
    ws.append(15.0)
    return [(float(z), float(w)) for z, w in zip(zs, ws)]


def score(x, n=15000, seed=1):
    nodes = decode(x)
    return float(np.mean([trace2(h, nodes, n_rays=n, seed=seed) for h in HEIGHTS]))


best_x, best_s = None, -1
for _ in range(60):
    x = rng.random(NSEG + 1)
    s = score(x)
    if s > best_s:
        best_x, best_s = x, s
step = 0.15
for it in range(ITERS):
    x = np.clip(best_x + rng.normal(0, step, best_x.shape), 0, 1)
    s = score(x)
    if s > best_s:
        best_x, best_s = x, s
    if it % 100 == 99:
        step *= 0.6
nodes = decode(best_x)
fresh = {h: round(trace2(h, nodes, n_rays=100000, seed=99), 4) for h in [40, 45, 50, 55, 60, 65]}
print(json.dumps({"nseg": NSEG, "nodes": [(round(z, 1), round(w, 1)) for z, w in nodes],
                  "search_score": round(best_s, 4), "fresh": fresh}))
