#!/usr/bin/env python3
"""Where the absorbed light lands on the cup, v2.1 funnel (2026-12-23): mouth (water
surface) vs sleeve, and the sleeve share by height. Same tracer/geometry as
feasibility_trim.py and record_paths_v21.py. Run from sim/."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, inspect, textwrap, parabolic as P
from raytrace import HW
zn0=np.linspace(P._Z_CPC_T[0],30.0,4); rn0=np.interp(zn0,P._Z_CPC_T,P._R_CPC_T)
ZTOP=29.5; zc=np.array([zn0[0],zn0[1],zn0[2],ZTOP]); rc=np.interp(zc,zn0,rn0)*0.98; sl=np.diff(zc)/np.diff(rc)
src=textwrap.dedent(inspect.getsource(P.trace_axisym)).replace("30.0","ZTOP")
a="        absorbed += ALPHA * energy[cup].sum()\n"; assert a in src
src=src.replace(a,a+"        _q=p[cup]+tmin[cup,None]*d[cup]; HITS.append(np.c_[_q[:,2], energy[cup]*ALPHA])\n")
def run(H,R=0.88,n=200000,nexp=4.8):
    g=dict(vars(P)); HITS=[]
    g.update(ZTOP=ZTOP,_R_CPC_TOP=rc[-1],HITS=HITS,cpc_z=lambda r:np.interp(r,rc,zc),cpc_dz=lambda r:sl[np.clip(np.searchsorted(rc,r)-1,0,2)])
    exec(src,g); f,e=g['trace_axisym'](float(H),'cpc',n_rays=n,R_WALL=R,seed=3,n_exp=nexp)
    h=np.vstack(HITS); top=h[:,0]>HW-1e-4
    return f, h[top,1].sum()/n, h[~top], n
if __name__=='__main__':
    for H in (40,50,55,65):
        f,ftop,side,n=run(H)
        hist,_=np.histogram(side[:,0],bins=[0,1,2,3,HW+1e-6],weights=side[:,1]/n)
        print(H, 'abs %.1f%%'%(f*100),'mouth share %.2f'%(ftop/f),'side by z(0-1,1-2,2-3,3-3.7) of side:',np.round(hist/hist.sum(),2))
