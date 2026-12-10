"""Check: approximate the truncated CPC with N stacked cone frusta (each
unrolls from a flat sheet). Nodes taken on the true CPC profile."""
import numpy as np, parabolic as P
R, Z = P._R_CPC_T, P._Z_CPC_T
def run(N, H=(40,50,65), n=60000):
    zn = np.linspace(Z[0], 30.0, N+1); rn = np.interp(zn, Z, R)
    slopes = np.diff(zn)/np.diff(rn)
    P.cpc_z = lambda r: np.interp(r, rn, zn)
    P.cpc_dz = lambda r: slopes[np.clip(np.searchsorted(rn, r)-1, 0, N-1)]
    out = [round(P.trace_axisym(h, 'cpc', n_rays=n, seed=3)[0], 3) for h in H]
    return out, list(zip(np.round(zn,1), np.round(rn,2)))
if __name__ == '__main__':
    print('true CPC', [round(P.trace_axisym(h,'cpc',n_rays=60000,seed=3)[0],3) for h in (40,50,65)])
    print('cone', [round(P.trace_axisym(h,'cone',n_rays=60000,seed=3)[0],3) for h in (40,50,65)])
    for N in (2,3,4,6):
        f, nodes = run(N); print(N, f, nodes)
