import numpy as np, raytrace2 as r2, raytrace as r1
from raytrace2 import trace2
P5=[(0.6,4.2),(6.5,7.8),(12.4,9.7),(18.3,10.5),(24.1,14.7),(30.0,15.0)]
P3=[(0.0,8.1),(10.0,12.9),(20.0,14.5),(30.0,15.0)]
P1=[(0.0,6.5),(30.0,15.0)]
H=[40,45,50,55,60,65]
def row(nodes,**k): return [round(trace2(h,nodes,n_rays=50000,seed=5,**k),3) for h in H]
for name,n in [('P1',P1),('P3',P3),('P5',P5)]:
    print(name,'base',row(n)); print(name,'R0.80',row(n,R_WALL=0.80)); print(name,'wide lamp',row(n,n_exp=2)); print(name,'small lamp r3',row(n,lamp_r=3))
orig=r1.lamp_rays
def shifted(*a,**k):
    p,d=orig(*a,**k); p[:,0]+=2.0; return p,d
r2.lamp_rays=shifted
for name,n in [('P3',P3),('P5',P5)]: print(name,'lamp 2cm off-centre',row(n))
r2.lamp_rays=orig
# panel dims (one wall; 4 identical)
for name,n in [('P3',P3),('P5',P5)]:
    print(name,'panels (bottom width, top width, slant height) cm:')
    for (z0,w0),(z1,w1) in zip(n[:-1],n[1:]): print('  ',round(2*w0,1),round(2*w1,1),round(np.hypot(z1-z0,w1-w0),1))
# energy balance: C=100g water*4.186+cup~20 J/K; loss UA W/K
for frac in [0.10,0.15,0.18]:
  for Pdown in [80,100]:
    Pabs=frac*Pdown; C=418.6+20
    for UA in [0.15,0.3]:
      for tmin in [10,15]:
        tau=C/UA; dT=Pabs/UA*(1-np.exp(-tmin*60/tau))
        print(f'frac {frac} Pdown {Pdown} UA {UA} {tmin}min -> dT {dT:.1f} C')
