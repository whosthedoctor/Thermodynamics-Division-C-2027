import numpy as np, inspect, parabolic as P
R, Z = P._R_CPC_T, P._Z_CPC_T
src = inspect.getsource(P.trace_axisym).replace("30.0","ZTOP")
def run(scale=1.0, ztop=30.0, H=(40,50,65), n=60000):
    zn = np.linspace(Z[0], 30.0, 4); rn = np.interp(zn, Z, R)
    # trim top: cut profile at ztop
    zc = np.array([zn[0], zn[1], zn[2], ztop]); rc = np.interp(zc, zn, rn)*scale
    sl = np.diff(zc)/np.diff(rc)
    g = dict(vars(P)); g['ZTOP']=ztop
    g['cpc_z']=lambda r: np.interp(r, rc, zc)
    g['cpc_dz']=lambda r: sl[np.clip(np.searchsorted(rc,r)-1,0,2)]
    g['_R_CPC_TOP']=rc[-1]
    exec(src, g)
    return [round(g['trace_axisym'](h,'cpc',n_rays=n,seed=3)[0]*100,1) for h in H], np.round(rc,2)
for s,zt in [(1,30),(0.98,30),(1,29.5),(0.98,29.5)]:
    print(s,zt,*run(s,zt))
