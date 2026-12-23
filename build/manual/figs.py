"""Figures for the v2.1 build manual (all numbers from the v2.1 design)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Circle
from matplotlib.path import Path
plt.rcParams['font.family']='DejaVu Sans'
Z=[0,10,20,29.5]; R=[7.84,11.74,13.71,14.52]; TAB=1.5
MIR='#bcd4e6'; BRD='#f3ead7'
def dim(ax,a,b,t,off=(0,0),c='0.25',fs=8,rot=0):
    ax.annotate('',a,b,arrowprops=dict(arrowstyle='<->',color=c,lw=.8))
    ax.text((a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1],t,fontsize=fs,color=c,ha='center',va='center',rotation=rot)
def pieces():
    out=[]
    for i,split in [(0,1),(1,2),(2,2)]:
        r1,r2,h=R[i],R[i+1],Z[i+1]-Z[i]; s=np.hypot(h,r2-r1); Ri=r1*s/(r2-r1); Ro=Ri+s
        th=2*np.pi*r2/Ro/split
        for k in range(split): out.append(dict(band=i+1,half=(k+1 if split>1 else 0),Ri=Ri,Ro=Ro,th=th,tab=TAB/((Ri+Ro)/2)))
    return out
def outline(p,n=300):
    a=np.linspace(-p['th']/2,p['th']/2+p['tab'],n)
    x=np.r_[p['Ro']*np.sin(a),p['Ri']*np.sin(a[::-1])]; y=np.r_[p['Ro']*np.cos(a),p['Ri']*np.cos(a[::-1])]
    return x,y
def tabpoly(p):
    a=np.linspace(p['th']/2,p['th']/2+p['tab'],30)
    return np.r_[p['Ro']*np.sin(a),p['Ri']*np.sin(a[::-1])],np.r_[p['Ro']*np.cos(a),p['Ri']*np.cos(a[::-1])]

# ---------- F1 cross-section
def f1():
    f,ax=plt.subplots(figsize=(8.2,6.6)); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((-10.5,-1.1),21,1.1,fc=BRD,ec='0.3')); ax.text(0,-2.3,'Base: 2 discs of poster board, Ø19 cm, mirror on top',ha='center',fontsize=8)
    for s in (-1,1):
        ax.plot([s*r for r in R],Z,color='0.2',lw=2.4); ax.plot([s*r for r in R],Z,color='#5b9bd5',lw=1)
        for z,r in zip(Z[1:3],R[1:3]): ax.add_patch(Rectangle((s*r-(0.35 if s>0 else -0.35)-0.35*(s<0),z-1.2),0.35,2.4,fc='0.65',ec='0.3'))
    # cup
    cb,ct,ch=2.75,3.78,10.0
    ax.add_patch(Polygon([(-cb,0),(cb,0),(ct,ch),(-ct,ch)],fill=False,ec='0.4',lw=1,ls='--'))
    wz=3.7; wr=cb+(ct-cb)*wz/ch
    ax.add_patch(Polygon([(-cb,0),(cb,0),(wr,wz),(-wr,wz)],fc='#cfe8ff',ec='none'))
    sr=cb+(ct-cb)*4/ch
    for s in (-1,1): ax.add_patch(Polygon([(s*cb,0),(s*sr,4),(s*(sr+.25),4),(s*(cb+.25),0)],fc='k'))
    ax.add_patch(Rectangle((-3,0),6,.18,fc='k'))
    # dims
    for z,r in zip(Z,R): ax.plot([r,17.5],[z,z],color='0.75',lw=.5,ls=':')
    dim(ax,(17.5,0),(17.5,10),'10',off=(.8,0)); dim(ax,(17.5,10),(17.5,20),'10',off=(.8,0)); dim(ax,(17.5,20),(17.5,29.5),'9.5',off=(.9,0))
    dim(ax,(20.5,0),(20.5,29.5),'29.5 funnel',off=(1.3,0),rot=90)
    for z,r,lab in zip(Z,R,['r 7.84','r 11.74','r 13.71','r 14.52']): ax.text(-r-0.4,z,lab,ha='right',va='center',fontsize=8,color='#1f5f99')
    dim(ax,(-14.52,31.3),(14.52,31.3),'top Ø 29.04 inside (measure ≤ 29.5 outside, with tape)',off=(0,.9))
    ax.text(0,11.0,'9 oz cup (supervisor\'s): ~10 cm tall, mouth Ø7.5',fontsize=7.5,color='0.35',ha='center')
    ax.annotate('Black can-aluminium sleeve,\nsnug on lower 4.5 cm of cup, on base',(-sr-.1,2),(-15,4.5),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.7))
    ax.annotate('Black pad Ø6 under cup',(-1.5,.15),(-17,-4.6),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.7))
    ax.annotate('Water 100 mL ≈ 3.7 cm deep',(0.8,2.5),(3,-4.6),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.7))
    ax.annotate('Poster-board stiffening hoop\nat each band joint (outside)',(-R[2]-.4,20),(-15.5,25.5),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.7),ha='center')
    ax.annotate('Mirror film\non the inside',(-12.7,15),(-20.5,8),fontsize=7.5,color='#1f5f99',arrowprops=dict(arrowstyle='->',lw=.7,color='#1f5f99'))
    ax.text(0,35.5,'Lamp: bulb bottom 40–55 cm above the table, centred on this axis',ha='center',fontsize=8)
    ax.plot([0,0],[-1,34.5],color='0.6',lw=.6,ls='-.')
    ax.set_xlim(-21,25); ax.set_ylim(-6,37)
    f.savefig('fig1_section.png',dpi=170,bbox_inches='tight'); plt.close(f)

# ---------- F2 flat patterns
def f2():
    ps=pieces()
    f,axs=plt.subplots(1,3,figsize=(11,4.4),gridspec_kw=dict(width_ratios=[1.3,1,1]))
    titles=['Band 1 (0–10 cm): 1 piece','Band 2 (10–20 cm): 2 identical halves','Band 3 (20–29.5 cm): 2 identical halves']
    for ax,b,t in zip(axs,[1,2,3],titles):
        p=[q for q in ps if q['band']==b][0]
        x,y=outline(p); ax.fill(x,y,fc=MIR,ec='0.2',lw=1); tx,ty=tabpoly(p); ax.fill(tx,ty,fc='0.6',ec='0.2',lw=.8)
        ax.set_aspect('equal'); ax.axis('off'); ax.set_title(t,fontsize=9)
        lo=y.min(); hi=y.max(); span=x.max()-x.min()
        ax.text(0,lo-0.08*span,f"inner radius Ri {p['Ri']:.1f} cm (small arc = BOTTOM edge)\nouter radius Ro {p['Ro']:.1f} cm (big arc = top edge)\nangle {np.degrees(p['th']):.1f}° + tab, strip width {p['Ro']-p['Ri']:.2f} cm",ha='center',va='top',fontsize=7.5)
        mx=p['Ro']*np.sin(p['th']/2+p['tab']/2); my=p['Ro']*np.cos(p['th']/2+p['tab']/2)
        ax.annotate('1.5 cm tab (grey)',(mx,my),(mx,hi+0.12*span),fontsize=7.5,ha='center',arrowprops=dict(arrowstyle='->',lw=.6))
        ax.set_xlim(x.min()-0.05*span,x.max()+0.1*span); ax.set_ylim(lo-0.32*span,hi+0.2*span)
    f.text(.5,.02,'Each shape is to scale within its own panel (not between panels). Cut from the printed 1:1 templates, not from this page.',ha='center',fontsize=8,color='0.3')
    f.savefig('fig2_patterns.png',dpi=170,bbox_inches='tight'); plt.close(f)

# ---------- F3 poster board + mirror layouts (checked for overlap)
def place(p,ang,dx,dy):
    x,y=outline(p,200); c,s=np.cos(ang),np.sin(ang)
    return c*x-s*y+dx, s*x+c*y+dy
def norm(p):  # center pieces so bbox starts at 0
    x,y=outline(p,400); return x,y
def layouts():
    ps=pieces(); b1=ps[0]; b2=ps[1]; b3=ps[3]
    def put(p,rot,x0,y0):
        x,y=outline(p,400)
        c,s=np.cos(rot),np.sin(rot); X=c*x-s*y; Y=s*x+c*y
        return X-X.min()+x0, Y-Y.min()+y0
    # board 1: 71.1 x 55.9 (landscape)
    B1=[('Band 1',put(b1,0,5.8,1.0)),('Band 2a',put(b2,0,1.0,26.5)),('Band 2b',put(b2,0,1.0,41.0))]
    B2=[('Band 3a',put(b3,0,1.0,1.0)),('Band 3b',put(b3,0,1.0,13.5))]
    return B1,B2
def overlap(shapes,W,H):
    paths=[Path(np.c_[x,y]) for _,(x,y) in shapes]
    gx,gy=np.meshgrid(np.arange(0,W,0.2),np.arange(0,H,0.2)); pts=np.c_[gx.ravel(),gy.ravel()]
    cnt=sum(p.contains_points(pts).astype(int) for p in paths)
    inside=all((x.min()>=0.5 and y.min()>=0.5 and x.max()<=W-.5 and y.max()<=H-.5) for _,(x,y) in shapes)
    return cnt.max(), inside
def f3():
    W,H=71.1,55.9
    B1,B2=layouts()
    f,axs=plt.subplots(1,2,figsize=(11,4.6))
    res=[]
    for ax,sh,name in [(axs[0],B1,'Poster board 1 (22 × 28 in)'),(axs[1],B2,'Poster board 2 (22 × 28 in)')]:
        ax.add_patch(Rectangle((0,0),W,H,fc=BRD,ec='0.3')); 
        for lab,(x,y) in sh: ax.fill(x,y,fc='white',ec='0.2',lw=.9); ax.text(x.mean(),y.mean() if 'Band 1'!=lab else y.min()+5,lab,ha='center',va='center',fontsize=8)
        mo,ins=overlap(sh,W,H); res.append((name,mo,ins))
        ax.set_aspect('equal'); ax.set_xlim(-2,W+2); ax.set_ylim(-6,H+2); ax.axis('off'); ax.set_title(name,fontsize=9)
        ax.text(W/2,-2.5,'71.1 cm',ha='center',fontsize=7.5); ax.text(-1.5,H/2,'55.9 cm',rotation=90,va='center',fontsize=7.5)
    # board 2 extras
    ax=axs[1]
    for cx in (12,33): ax.add_patch(Circle((cx,35.6),9.5,fc='white',ec='0.2')); ax.text(cx,35.6,'Base\nØ19',ha='center',va='center',fontsize=7.5)
    for i in range(4): ax.add_patch(Rectangle((0.5,45.6+i*2.5),70.1,2.5,fc='white',ec='0.2'))
    ax.text(W/2,-4.6,'Top: 4 hoop strips, 2.5 cm × full length',ha='center',fontsize=7.5)
    f.savefig('fig3_boards.png',dpi=170,bbox_inches='tight'); plt.close(f)
    return res
def f3b():
    # mirror sheet 100 x 50 cm, rough rectangles (bbox + 0.5 cm)
    f,ax=plt.subplots(figsize=(10,5.4)); W,H=100,50
    ax.add_patch(Rectangle((0,0),W,H,fc=MIR,ec='0.3'))
    rects=[('Band 1\n60.5 × 25',0,0,60.5,25),('Band 3a\n48 × 12.5',0,25,48,12.5),('Band 3b\n48 × 12.5',0,37.5,48,12.5),
           ('Band 2a\n14.5 × 45',61,0,14.5,45),('Band 2b\n14.5 × 45',76,0,14.5,45)]
    for lab,x,y,w,h in rects: ax.add_patch(Rectangle((x,y),w,h,fc='white',ec='0.2',alpha=.9)); ax.text(x+w/2,y+h/2,lab,ha='center',va='center',fontsize=8)
    ax.text(95.5,25,'spare',rotation=90,ha='center',va='center',fontsize=8,color='0.3'); ax.text(54,43,'spare',fontsize=8,color='0.3',ha='center')
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2,W+2); ax.set_ylim(-5,H+2)
    ax.text(W/2,-3,'Mirror sheet 1: 100 × 50 cm (39.4 × 19.7 in). Sheet 2: base disc Ø19 + redo spares.',ha='center',fontsize=8.5)
    f.savefig('fig3b_mirror.png',dpi=170,bbox_inches='tight'); plt.close(f)
    # check overlap & bounds against piece bbox
    ps=pieces(); bb={}
    for p in ps:
        x,y=outline(p); bb[p['band']]=(x.max()-x.min(),y.max()-y.min())
    return bb

# ---------- F4 seam & joint detail
def f4():
    f,axs=plt.subplots(1,2,figsize=(10.5,4.2))
    ax=axs[0]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('Seam, seen from above (one band)',fontsize=9)
    # inside is UP in this view
    ax.add_patch(Rectangle((0,0),9,.5,fc=BRD,ec='0.3')); ax.add_patch(Rectangle((0,.5),9,.18,fc=MIR,ec='0.3'))      # end B
    ax.add_patch(Rectangle((5.5,-.5),9,.5,fc=BRD,ec='0.3')); ax.add_patch(Rectangle((5.5,-.68),9,.18,fc=MIR,ec='0.3')) # end A? no
    ax.cla(); ax.set_aspect('equal'); ax.axis('off'); ax.set_title('Seam, seen from above (one band)',fontsize=9)
    # end B (no tab): mirror on top face (inside)
    ax.add_patch(Rectangle((0,0),9,.18,fc=MIR,ec='0.3')); ax.add_patch(Rectangle((0,-.5),9,.5,fc=BRD,ec='0.3'))
    # end A tab: sits under end B (outside), its mirror also faces up/inside
    ax.add_patch(Rectangle((7.5,-.68),7,.18,fc=MIR,ec='0.3')); ax.add_patch(Rectangle((7.5,-1.18),7,.5,fc=BRD,ec='0.3'))
    ax.add_patch(Rectangle((3,-1.48),5.5,.3,fc='#b0b0b0',ec='0.4'))
    dim(ax,(7.5,1.2),(9,1.2),'1.5 cm',off=(0,.55),fs=7.5)
    ax.text(3.2,.9,'INSIDE (mirror side, cup side)',ha='center',fontsize=7.5,color='#1f5f99')
    ax.text(1,-2.7,'End B (plain end)',fontsize=7.5); ax.text(10.5,-2.7,'End A (tab end)',fontsize=7.5)
    ax.annotate('',(2.5,-0.4),(2.5,-2.2),arrowprops=dict(arrowstyle='->',lw=.6)); ax.annotate('',(12,-1.0),(12,-2.2),arrowprops=dict(arrowstyle='->',lw=.6))
    ax.text(5.75,-4.0,'Tab tucks BEHIND end B. Foil tape on the outside\nover end B\'s edge. Mirror never covered by tape.',ha='center',fontsize=7.5)
    ax.text(5.75,-1.95,'foil tape',ha='center',fontsize=7,color='0.3')
    ax.set_xlim(-1,15.5); ax.set_ylim(-5,2.5)
    ax=axs[1]; ax.axis('off'); ax.set_title('Band joint, cut through the wall (side view)',fontsize=9); ax.set_aspect('equal')
    ax.plot([0,1.95],[0,10],color='0.2',lw=3); ax.plot([1.95,2.92],[10,19.9],color='0.2',lw=3)
    ax.add_patch(Rectangle((2.25,8.75),.3,2.5,fc='0.6',ec='0.3'))
    ax.add_patch(Rectangle((2.1,7.8),.12,4.4,fc='#b0b0b0',ec='0.4'))
    ax.annotate('foil tape across the joint\n(outside, ~2 cm each side, all round)',(2.2,11.9),(4,15),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.6))
    ax.annotate('2.5 cm poster-board hoop\nwrapped round the joint',(2.55,9.3),(4,6),fontsize=7.5,arrowprops=dict(arrowstyle='->',lw=.6))
    ax.text(-0.8,3,'INSIDE\n(mirror)',fontsize=7.5,ha='right',color='#1f5f99')
    ax.text(-0.8,15.5,'upper band\'s bottom edge\nbutts onto lower band\'s\ntop edge (no overlap)',fontsize=7.5,ha='right')
    ax.text(3.3,1,'lower band',fontsize=7.5); ax.text(3.6,19,'upper band',fontsize=7.5)
    ax.set_xlim(-8,12); ax.set_ylim(-1,21)
    f.savefig('fig4_seams.png',dpi=170,bbox_inches='tight'); plt.close(f)

# ---------- F5 sleeve
def f5():
    f,axs=plt.subplots(1,3,figsize=(11,3.9),gridspec_kw=dict(width_ratios=[1,1,1.15]))
    rb,rt=2.75,3.78  # drawing only
    def cup(ax,dash=True):
        ax.add_patch(Polygon([(-rb,0),(rb,0),(rt,10),(-rt,10)],fill=False,ls='--' if dash else '-',ec='0.4'))
    ax=axs[0]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('1. Paper pattern on the test cup',fontsize=9)
    cup(ax,False)
    r4=rb+(rt-rb)*.45
    for sg in (-1,1): ax.add_patch(Polygon([(sg*rb,0),(sg*r4,4.5),(sg*(r4+.12),4.5),(sg*(rb+.12),0)],fc='#999'))
    ax.add_patch(Polygon([(-rb-.08,0),(rb+.08,0),(r4+.08,4.5),(-r4-.08,4.5)],fill=False,ec='#c00',lw=1.2))
    ax.plot([-r4-1,r4+1],[4.5,4.5],color='#c00',lw=.8,ls=':'); ax.text(r4+1.2,4.5,'4.5 cm mark',fontsize=7.5,va='center',color='#c00')
    ax.text(0,11,'ONE turn of paper, tight\n(no spacer): trace the\nlower 4.5 cm',ha='center',fontsize=7.5)
    ax.set_xlim(-6,8); ax.set_ylim(-1,14.5)
    ax=axs[1]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('2. Trace onto can sheet, add tabs',fontsize=9)
    Ri,Ro=26.8,31.3; th=np.radians(37); ov=2.0/29.3
    a=np.linspace(-th/2,th/2+ov,100)
    X=np.r_[Ro*np.sin(a),Ri*np.sin(a[::-1])]; Y=np.r_[Ro*np.cos(a),Ri*np.cos(a[::-1])]-Ri
    ax.fill(X,Y,fc='0.85',ec='0.2')
    for k in range(10):
        a0=-th/2+(k+.1)*th/10; a1=-th/2+(k+.9)*th/10; aa=np.linspace(a0,a1,8)
        ax.fill(np.r_[Ri*np.sin(aa),(Ri-1)*np.sin(aa[::-1])],np.r_[Ri*np.cos(aa),(Ri-1)*np.cos(aa[::-1])]-Ri,fc='0.65',ec='0.2')
    ax.text(0,2,'4.5 cm',ha='center',va='center',fontsize=7.5)
    ax.text(0,-3.6,'~10 tabs, 1 cm deep (snip between);\nno tabs on the 2 cm overlap flap',ha='center',va='top',fontsize=7.5)
    ax.text(Ro*np.sin(th/2)+2.2,-0.5,'+2 cm overlap\n(left FREE,\nnot taped)',fontsize=7.5)
    ax.text(0,6,'gentle arc, ~20 cm + 2 cm (cup-specific)',ha='center',fontsize=7.5)
    ax.set_xlim(-11,15.5); ax.set_ylim(-6,8)
    ax=axs[2]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('3. On the base (side view)',fontsize=9)
    ax.add_patch(Rectangle((-9.5,-1),19,1,fc=BRD,ec='0.3')); ax.add_patch(Rectangle((-9.5,0),19,.15,fc=MIR,ec='none'))
    ax.add_patch(Rectangle((-3,0),6,.18,fc='k'))
    for sg in (-1,1):
        ax.add_patch(Polygon([(sg*(rb+.05),0.2),(sg*(r4+.05),4.7),(sg*(r4+.17),4.7),(sg*(rb+.17),0.2)],fc='k'))
        x0=rb+.05 if sg>0 else -rb-1.15; ax.add_patch(Rectangle((x0,0.18),1.1,.12,fc='k'))
        x1=rb if sg>0 else -rb-1.8; ax.add_patch(Rectangle((x1,0.3),1.8,.14,fc='#b0b0b0',ec='0.4'))
    cup(ax)
    ax.text(4.3,6.5,'snug: touches\nthe cup all round;\ncup lifts out',fontsize=7.5); ax.text(4.6,1.2,'tabs under foil tape\n(3 by the overlap\nleft free)',fontsize=7.5)
    ax.text(-11.5,2.2,'outside flat black,\ninside bare;\npre-curled tight',fontsize=7.5); ax.text(0,-2.4,'black pad Ø6 on base',ha='center',fontsize=7.5)
    ax.set_xlim(-12,10); ax.set_ylim(-3,11)
    f.savefig('fig5_sleeve.png',dpi=170,bbox_inches='tight'); plt.close(f)

# ---------- F6 lamp setup
def f6():
    f,ax=plt.subplots(figsize=(7.5,5.6)); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((-40,-3),80,3,fc='0.85',ec='0.3')); ax.text(-38,-6,'Table / testing surface',fontsize=8)
    ax.add_patch(Rectangle((-14,0),28,3,fc='#e6d3b3',ec='0.3')); ax.text(-38,6,'books / box only if\nneeded to set height',fontsize=7.5)
    base=3
    for s in (-1,1): ax.plot([s*r for r in R],[base+z for z in Z],color='0.2',lw=2)
    ax.add_patch(Rectangle((-9.5,base-0.5),19,.5,fc=BRD,ec='0.3'))
    top=base+50
    ax.add_patch(Polygon([(-10.8,top+12),(10.8,top+12),(6,top+3),(-6,top+3)],fc='#d9d9d9',ec='0.3'))
    ax.add_patch(Circle((0,top+6.3),6.3,fc='#fff3b0',ec='0.4'))
    ax.plot([0,0],[base,top],color='0.6',lw=.7,ls='-.')
    dim(ax,(20,base),(20,top),'',fs=8); ax.text(21,base+25,'40 / 45 / 50 / 55 cm\nbottom of bulb glass\nto the surface the\ndevice sits on',fontsize=8,va='center')
    ax.plot([0,20],[top,top],color='0.6',lw=.5,ls=':'); ax.plot([9.5,20],[base,base],color='0.6',lw=.5,ls=':')
    ax.plot([11,42],[top+12,top+12],color='0.3',lw=2); ax.plot([42,42],[top+12,-3],color='0.3',lw=2); ax.text(31,top+14,'clamp to a fixed\nshelf / stand',fontsize=7.5)
    ax.text(-38,top+3,'Bulb centred over the\nfunnel axis (plumb line:\nstring + nut from bulb tip)',fontsize=7.5)
    ax.set_xlim(-42,50); ax.set_ylim(-8,top+18)
    f.savefig('fig6_lamp.png',dpi=170,bbox_inches='tight'); plt.close(f)

if __name__=='__main__':
    f1(); f2(); r=f3(); bb=f3b(); f4(); f5(); f6()
    print('board overlap check (max pieces on a point, all inside board):',r)
    print('piece bboxes (incl tab):',{k:tuple(round(v,1) for v in vv) for k,vv in bb.items()})

# ---------- F7 cube check
def f7():
    f,axs=plt.subplots(1,2,figsize=(10,4.3))
    ax=axs[0]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('Side: height incl. base and any tape',fontsize=9)
    ax.add_patch(Rectangle((-15,-0.06),30,30,fill=False,ec='#c00',ls='--')); ax.text(15.3,29.5,'30.0 cm cube',color='#c00',fontsize=8)
    ax.add_patch(Rectangle((-9.5,0),19,.25,fc=BRD,ec='0.3'))
    for s in (-1,1): ax.plot([s*r for r in R],[.1+z for z in Z],color='0.2',lw=2)
    dim(ax,(-17.5,0),(-17.5,29.6),'≈ 29.6 measured, must be < 30.0',off=(-1.2,0),rot=90,fs=8)
    ax.text(0,-2.2,'Base ≈ 1 mm (2 poster boards + film) + funnel 29.5 cm (thickness exaggerated)',ha='center',fontsize=7.5)
    ax.set_xlim(-21,22); ax.set_ylim(-4,32)
    ax=axs[1]; ax.set_aspect('equal'); ax.axis('off'); ax.set_title('Top: widest point, two diameters 90° apart',fontsize=9)
    ax.add_patch(Rectangle((-15,-15),30,30,fill=False,ec='#c00',ls='--'))
    ax.add_patch(Circle((0,0),14.52+.15,fill=False,ec='0.2',lw=2)); ax.add_patch(Circle((0,0),13.71+.4,fill=False,ec='0.5',lw=1,ls=':'))
    ax.add_patch(Circle((0,0),9.5,fill=False,ec='0.5'))
    dim(ax,(-14.67,0),(14.67,0),'A ≤ 29.5',off=(0,.9),fs=8); dim(ax,(0,-14.67),(0,14.67),'B ≤ 29.5',off=(1.6,4),fs=8,rot=0)
    ax.text(0,-17,'Hoops (~Ø24 and ~Ø28.2) and base (Ø19) are smaller than the rim, so the rim decides.',ha='center',fontsize=7.5)
    ax.set_xlim(-18,18); ax.set_ylim(-19,17)
    f.savefig('fig7_cube.png',dpi=170,bbox_inches='tight'); plt.close(f)
f7()
