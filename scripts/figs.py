import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Patch
from resdyn import *
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.edgecolor":"#444","axes.linewidth":0.9})
NAVY="#1F2D5A"; GRID="#C9CFDA"; PANEL="#F4F6FA"
COL={"S1":"#1F5FA8","S2":"#E07B1A","S3":"#2E8B57","S4":"#C0392B","S5":"#7B4EA3","S6":"#8C5A3C","S7":"#D6559E","S8":"#4B5563"}
LAB={"S1":"Shared dependency failure","S2":"Single-function failure","S3":"Dependency-first recovery","S4":"Recovery reordering",
     "S5":"Simultaneous dependency failure","S6":"Partial function-level recovery","S7":"Scaled model (5c/6r/4d)","S8":"Sequential failure, two dependencies"}
R={n:run(n) for n in FROZEN}; CAP={n:[float(c) for c in R[n][0]] for n in FROZEN}
MET={n:metrics(R[n][0]) for n in FROZEN}
def ax_style(ax):
    ax.set_facecolor(PANEL); ax.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True)
    for s in ("top","right"): ax.spines[s].set_visible(False)

# Fig 2: capability trajectories (small multiples)
fig,axs=plt.subplots(2,4,figsize=(13,6.6),sharex=True,sharey=True,facecolor="white")
for ax,n in zip(axs.flat,FROZEN):
    ax_style(ax); y=CAP[n]; x=list(range(6))
    ax.fill_between(x,y,1,color=COL[n],alpha=0.18,lw=0)
    ax.plot(x,y,"-",color=COL[n],lw=2.4)
    ax.plot(x,y,"o",color=COL[n],ms=6.5,mec="white",mew=1.2)
    mx,cum,rt,_=MET[n]
    short=LAB[n].replace("Sequential failure, two dependencies","Sequential failure (2 deps)").replace("Partial function-level recovery","Partial function recovery").replace("Simultaneous dependency failure","Simultaneous failure")
    ax.set_title(f"{n}  {short}",fontsize=9,color=NAVY,fontweight="bold",loc="left",pad=17)
    ax.text(0,1.025,f"Σ Loss {float(cum):.2f}  ·  Max {float(mx):.2f}  ·  Recovery {rt}",transform=ax.transAxes,fontsize=8.2,color=COL[n],fontweight="bold",va="bottom")
    ax.set_ylim(-0.06,1.08); ax.set_xlim(-0.2,5.2); ax.set_xticks(range(6)); ax.set_yticks([0,.25,.5,.75,1])
for ax in axs[1]: ax.set_xlabel("Time step t")
for ax in axs[:,0]: ax.set_ylabel("Capability(t)")
fig.suptitle("Capability trajectories, S1 to S8 (shaded area = capability loss)",color=NAVY,fontweight="bold",fontsize=12.5)
fig.tight_layout(rect=(0,0,1,0.95)); fig.savefig("figures/Figure_02_Capability_Trajectories.png",dpi=300); plt.close(fig)

# Fig 3: loss comparison
fig,ax=plt.subplots(figsize=(10,5.2),facecolor="white"); ax_style(ax)
names=list(FROZEN); xs=range(len(names)); w=0.38
b1=ax.bar([i-w/2 for i in xs],[float(MET[n][1]) for n in names],w,color="#1F5FA8",label="Σ Loss (cumulative)",zorder=3)
b2=ax.bar([i+w/2 for i in xs],[float(MET[n][0]) for n in names],w,color="#E07B1A",label="Max Loss",zorder=3)
for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()+0.06,f"{b.get_height():.2f}",ha="center",fontsize=9,fontweight="bold")
ax.set_xticks(list(xs)); ax.set_xticklabels(names,fontsize=11); ax.set_ylabel("Loss (fraction of requirements; Σ over t)"); ax.set_ylim(0,4.3)
ax.set_title("Cumulative and maximum capability loss by scenario",color=NAVY,fontweight="bold"); ax.legend(frameon=True,facecolor="white",loc="upper right")
fig.tight_layout(); fig.savefig("figures/Figure_03_Loss_Comparison.png",dpi=300); plt.close(fig)

# Fig 4: recovery comparison
fig,axs=plt.subplots(1,2,figsize=(12,4.8),facecolor="white")
for ax,(idx,ttl,yl,top,color) in zip(axs,[(2,"Recovery time","Steps from first loss to full capability",5.4,"#2E8B57"),(3,"Recovery completeness","Recovery completeness",1.18,"#7B4EA3")]):
    ax_style(ax); vals=[float(MET[n][idx]) for n in names]
    bs=ax.bar(names,vals,color=color,zorder=3,width=0.65)
    for b,v in zip(bs,vals): ax.text(b.get_x()+b.get_width()/2,v+top*0.02,(f"{v:.0f}" if idx==2 else f"{v:.2f}"),ha="center",fontweight="bold")
    ax.set_ylim(0,top); ax.set_title(ttl,color=NAVY,fontweight="bold"); ax.set_ylabel(yl); ax.set_xlabel("Scenario")
fig.tight_layout(); fig.savefig("figures/Figure_04_Recovery_Comparison.png",dpi=300); plt.close(fig)

# Fig 5: availability is not recovery
fig,axs=plt.subplots(2,2,figsize=(11.5,7),sharex=True,sharey=True,facecolor="white")
for ax,n in zip(axs.flat,["S1","S3","S4","S8"]):
    ax_style(ax); cap,sat,av,_=R[n]; y=CAP[n]
    tfull=next(t for t in range(6) if all(c==1 for c in cap[t:]))
    tav=next(t for t in range(1,6) if av[t] and all(av[t:]))
    ax.axvspan(tfull,5.4,color="#2E8B57",alpha=0.16,lw=0); ax.axvspan(tav,tfull,color="#C0392B",alpha=0.22,lw=0)
    ax.plot(range(6),y,"-",color=COL[n],lw=2.6); ax.plot(range(6),y,"o",color=COL[n],ms=7,mec="white",mew=1.2)
    ax.annotate("",xy=(tfull,0.93),xytext=(tav,0.93),arrowprops=dict(arrowstyle="<->",color="#7A1F14",lw=1.5))
    ax.text((tav+tfull)/2,0.97,f"lag = {tfull-tav}",ha="center",va="bottom",fontsize=9,color="#7A1F14",fontweight="bold")
    ax.set_title(f"{n}  {LAB[n]}",fontsize=9.5,color=NAVY,fontweight="bold",loc="left")
    ax.set_ylim(-0.06,1.12); ax.set_xlim(-0.2,5.4); ax.set_xticks(range(6))
for ax in axs[1]: ax.set_xlabel("Time step t")
for ax in axs[:,0]: ax.set_ylabel("Capability(t)")
fig.legend(handles=[Patch(fc="#2E8B57",alpha=0.3,label="all dependency functions available and capability = 1"),Patch(fc="#C0392B",alpha=0.4,label="available but capability < 1 (lag)")],loc="lower center",ncol=2,frameon=True,facecolor="white")
fig.suptitle("Availability is not recovery: capability trails dependency availability",color=NAVY,fontweight="bold",fontsize=12.5)
fig.tight_layout(rect=(0,0.05,1,0.95)); fig.savefig("figures/Figure_05_Availability_vs_Recovery.png",dpi=300); plt.close(fig)

# Fig 6: paired comparisons
fig,axs=plt.subplots(1,2,figsize=(12.5,4.9),sharey=True,facecolor="white")
for ax,(a,b,ttl) in zip(axs,[("S1","S4","Same events, different order (O3)"),("S5","S8","Simultaneous vs sequential failure (O4)")]):
    ax_style(ax); x=list(range(6))
    ax.fill_between(x,CAP[a],CAP[b],color="#999",alpha=0.28,lw=0,label="difference")
    for n,ls in ((a,"-"),(b,"--")):
        ax.plot(x,CAP[n],color=COL[n],lw=2.8,ls=ls,label=f"{n}  Σ Loss {float(MET[n][1]):.2f}, Max {float(MET[n][0]):.2f}")
        ax.plot(x,CAP[n],"o",color=COL[n],ms=7,mec="white",mew=1.2)
    ax.set_title(ttl,color=NAVY,fontweight="bold"); ax.set_xlabel("Time step t"); ax.set_xticks(x); ax.set_ylim(-0.06,1.34); ax.set_xlim(-0.2,5.2)
    ax.legend(loc="upper right",frameon=True,facecolor="white",fontsize=9)
axs[0].set_ylabel("Capability(t)")
fig.tight_layout(); fig.savefig("figures/Figure_06_Paired_Comparisons.png",dpi=300); plt.close(fig)

# Fig 1: model diagram
fig,ax=plt.subplots(figsize=(12,6.8),facecolor="white"); ax.set_xlim(0,12); ax.set_ylim(0,6.9); ax.axis("off")
def box(x,y,w,h,txt,ec,fc="white",fs=9,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=1.8))
    ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal")
def arr(p,q,c="#555",lw=1.4): ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=11,color=c,lw=lw,shrinkA=0,shrinkB=0))
ax.text(0.2,6.65,"Dependencies and functions",color=NAVY,fontweight="bold"); ax.text(4.45,6.65,"Components (mandatory functions)",color=NAVY,fontweight="bold"); ax.text(8.45,6.65,"Requirements",color=NAVY,fontweight="bold")
dep={"d1":(["a","b"],4.35,1.95),"d2":(["c","d"],2.25,1.95),"d3":(["e"],0.4,1.3)}
chip={}
for d,(fs_,y0,h) in dep.items():
    ax.add_patch(FancyBboxPatch((0.2,y0),2.1,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc="#EEF3FB",ec="#1F5FA8",lw=1.8))
    ax.text(0.4,y0+h-0.22,d,fontweight="bold",color="#1F5FA8",va="center")
    for i,f in enumerate(fs_):
        cy=y0+0.15+(len(fs_)-1-i)*0.62
        ax.add_patch(FancyBboxPatch((0.45,cy),1.6,0.5,boxstyle="round,pad=0.02,rounding_size=0.1",fc="white",ec="#1F5FA8",lw=1.2))
        ax.text(1.25,cy+0.25,f"({d},{f})",ha="center",va="center",fontsize=8.6); chip[(d,f)]=(2.05,cy+0.25)
cp={"c1":(4.7,4.7),"c2":(4.7,3.05),"c3":(4.7,1.4)}
mtxt={"c1":"c1\nM = {(d1,a)}","c2":"c2\nM = {(d1,b), (d2,c)}","c3":"c3\nM = {(d2,d)}"}
for c,(x,y) in cp.items(): box(x,y,2.7,1.05,mtxt[c],"#2E8B57","#EEF8F2",9,True)
rp={"r1":(8.7,5.15,0.85),"r2":(8.7,3.95,0.85),"r3":(8.7,2.75,0.85),"r4":(8.7,1.05,1.3)}
rtxt={"r1":"r1 = c1","r2":"r2 = c1 AND c2","r3":"r3 = c3","r4":"r4 = c3 AND\n( (d2,c) OR (d3,e) )"}
for r,(x,y,h) in rp.items(): box(x,y,3.1,h,rtxt[r],"#C0392B","#FDF1EF",9,True)
tgt={("d1","a"):("c1",0.5),("d1","b"):("c2",0.7),("d2","c"):("c2",0.3),("d2","d"):("c3",0.5)}
for k,(c,off) in tgt.items(): arr(chip[k],(cp[c][0],cp[c][1]+off),"#1F5FA8")
for r,cs in {"r1":["c1"],"r2":["c1","c2"],"r3":["c3"],"r4":["c3"]}.items():
    for j,c in enumerate(cs):
        y=rp[r][1]+rp[r][2]/2+(0.14*(j-(len(cs)-1)/2) if len(cs)>1 else 0)
        arr((cp[c][0]+2.7,cp[c][1]+0.52),(rp[r][0],y),"#2E8B57")
ax.text(10.25,0.45,"OR alternatives are read directly from\nthe dependency functions (d2,c) and (d3,e)",ha="center",fontsize=8.4,color="#B35F0F",fontstyle="italic")
ax.text(6.0,0.1,"Capability(t) = |{ r : s(r,t) = 1 }| / |R|        u(c,t) = 1 iff M(c) available and c re-initialized since its last loss",ha="center",fontsize=9,color=NAVY)
fig.savefig("figures/Figure_01_System_Model.png",dpi=300,bbox_inches="tight",pad_inches=0.15); plt.close(fig)
print("ok")
