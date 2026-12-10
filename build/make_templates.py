"""Full-size tiled cutting templates for the v2.1 3-band faceted CPC (US Letter, 1:1)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
Z=[0,10,20,29.5]; R=[7.84,11.74,13.71,14.52]; TAB=1.5
pieces=[]
for i,split in [(0,1),(1,2),(2,2)]:
    r1,r2,h=R[i],R[i+1],Z[i+1]-Z[i]; s=np.hypot(h,r2-r1); Ri=r1*s/(r2-r1); Ro=Ri+s
    th=2*np.pi*r2/Ro/split
    for k in range(split):
        pieces.append((f"Band {i+1} ({Z[i]:g}-{Z[i+1]:g} cm)"+(f" half {k+1}/2" if split>1 else ""),Ri,Ro,th))
PW,PH=21.59,27.94; M=1.0; W,H=PW-2*M,PH-2*M
pdf=PdfPages("/home/hatch/workspace/thermo-2027/build/cpc-v2.1-templates-letter.pdf")
def page(fig_draw,title):
    fig=plt.figure(figsize=(PW/2.54,PH/2.54)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,PW); ax.set_ylim(0,PH); ax.axis("off")
    fig_draw(ax); ax.text(M,PH-0.6,title,fontsize=7)
    ax.plot([M,M+10],[0.6,0.6],'k',lw=1); ax.text(M,0.75,"10 cm check - measure before cutting",fontsize=6)
    pdf.savefig(fig); plt.close(fig)
# cover
def cover(ax):
    y=PH-2.5
    lines=["Thermo C 2027 - 3-band faceted CPC v2.1 cutting templates","Print at 100% / Actual size (NO fit-to-page). Check the 10 cm bar on every page.",
    "Tape pages edge-to-edge using the crosses and page grid labels (row,col). Trace onto poster board.",
    "Shaded strip = 1.5 cm overlap tab (glue/tape under the neighbouring piece).","Small arc = BOTTOM edge of each band. Mirror film goes on the CONCAVE (inside) face.",
    "Finished: radii 7.84 / 11.74 / 13.71 / 14.52 cm at 0 / 10 / 20 / 29.5 cm; top OD must measure <= 29.5 cm.",""]
    for p in pieces: lines.append(f"{p[0]}: Ri {p[1]:.1f} cm, Ro {p[2]:.1f} cm, angle {np.degrees(p[3]):.2f} deg (+tab)")
    for l in lines: ax.text(M,y,l,fontsize=7.5); y-=0.8
page(cover,"cover")
for name,Ri,Ro,th in pieces:
    tab=TAB/((Ri+Ro)/2); a=np.linspace(-th/2,th/2,400); at=np.linspace(th/2,th/2+tab,40)
    out=np.r_[a, a[::-1]]; rr=np.r_[np.full(400,Ro),np.full(400,Ri)]
    x=rr*np.sin(out); y=rr*np.cos(out)
    tx=np.r_[Ro*np.sin(at),Ri*np.sin(at[::-1])]; ty=np.r_[Ro*np.cos(at),Ri*np.cos(at[::-1])]
    xs=np.r_[x,tx]; ys=np.r_[y,ty]; x0,y0=xs.min()-0.5,ys.min()-0.5; x1,y1=xs.max()+0.5,ys.max()+0.5
    nc=int(np.ceil((x1-x0)/W)); nr=int(np.ceil((y1-y0)/H))
    for r in range(nr):
        for c in range(nc):
            ox,oy=x0+c*W,y0+r*H
            def d(ax,ox=ox,oy=oy):
                clip=plt.Rectangle((M,M),W,H,fill=False,lw=0.3,ls=':'); ax.add_patch(clip)
                for p in ax.fill(np.r_[x,x[0]]-ox+M,np.r_[y,y[0]]-oy+M,fill=False,lw=0.8)+ax.fill(tx-ox+M,ty-oy+M,color='0.85',lw=0.5,ec='k'): p.set_clip_path(clip)
                for cx in (M,M+W):
                    for cy in (M,M+H): ax.plot([cx-0.4,cx+0.4],[cy,cy],'k',lw=0.4); ax.plot([cx,cx],[cy-0.4,cy+0.4],'k',lw=0.4)
                ax.set_xlim(0,PW); ax.set_ylim(0,PH)
            page(d,f"{name}  page row {r+1}/{nr}, col {c+1}/{nc}  (row 1 = bottom of the piece)")
pdf.close()
print(len(pieces),"pieces")
