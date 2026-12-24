import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Wedge
import numpy as np
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#2B2B3A","axes.linewidth":1.1,"mathtext.fontset":"dejavusans"})
INK="#1F5F5B"; GRN="#2E7D5B"; ORG="#D9822B"; RED="#B3261E"; BLU="#2F6DB5"; PUR="#6B4FA0"; GRY="#5B6070"; GRID="#D6D9E0"
LG="#E3F2EA"; LO="#FCEBCB"; LR="#F7D9D6"; LB="#DCE7F7"; LP="#E9E2F4"; LN="#EEF5F3"
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor="white"); plt.close(fig)
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,txt="",ec=INK,fc="white",fs=10,bold=False,tc="black",lw=1.8):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=lw))
    if txt: ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal",color=tc,linespacing=1.35)
def arr(ax,p,q,c="#444",lw=1.8): ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=15,color=c,lw=lw,shrinkA=0,shrinkB=0))
def title(ax,x,y,t,fs=13.5): ax.text(x,y,t,ha="center",fontsize=fs,color=INK,fontweight="bold")
def axes(w=8.6,h=5.0,g="y"):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.grid(axis=g,color=GRID,lw=0.9,zorder=0); ax.set_axisbelow(True)
    for s in ("top","right"): ax.spines[s].set_visible(False)
    return fig,ax

# F1 radial geometry (cross-section of the Bloch ball)
fig,ax=plt.subplots(figsize=(8.2,8.2),facecolor="white"); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Circle((0,0),1.0,fc="#F6F6F6",ec=GRY,lw=1.4,ls="--"))
for (r0,r1,c,f,l) in [(0.90,1.00,BLU,LB,"pre-channel shell  r in [0.90, 1.00]"),(0.855,0.95,ORG,LO,"B1 image  r in [0.855, 0.95]"),(0.54,0.60,RED,LR,"B2 image  r in [0.54, 0.60]")]:
    pass
ax.add_patch(Wedge((0,0),1.0,0,360,width=0.10,fc=LB,ec=BLU,lw=1.6))
ax.add_patch(Wedge((0,0),0.95,0,360,width=0.095,fc=LO,ec=ORG,lw=1.6,alpha=0.85))
ax.add_patch(Wedge((0,0),0.60,0,360,width=0.06,fc=LR,ec=RED,lw=1.6,alpha=0.95))
ax.plot([0,0],[-1.12,1.12],c="#888",lw=0.9); ax.plot([-1.12,1.12],[0,0],c="#888",lw=0.9)
ax.text(0,1.17,"z",ha="center",fontsize=11,style="italic"); ax.text(1.17,0,"x",va="center",fontsize=11,style="italic")
def lab(ang,r,txt,c,dx,dy):
    a=np.deg2rad(ang); p=(r*np.cos(a),r*np.sin(a)); ax.plot(*p,"o",c=c,ms=5)
    ax.annotate(txt,p,xytext=(p[0]+dx,p[1]+dy),fontsize=10,color=c,fontweight="bold",arrowprops=dict(arrowstyle="-",color=c,lw=1.2),ha="left")
lab(40,0.95,"pre-channel shell\nr in [0.90, 1.00]",BLU,0.35,0.25)
lab(-35,0.90,"B1 image (lambda = 0.05)\nr in [0.855, 0.95]",ORG,0.30,-0.28)
lab(-70,0.57,"B2 image (lambda = 0.40)\nr in [0.54, 0.60]",RED,0.55,-0.45)
ax.text(0,0,"maximally\nmixed",ha="center",va="center",fontsize=9,color=GRY)
ax.set_xlim(-1.35,2.0); ax.set_ylim(-1.45,1.35)
ax.set_title("Radial geometry of the pilot (cross-section of the Bloch ball)",fontsize=13,color=INK,fontweight="bold")
save(fig,"Figure_01_RadialGeometry")

# F2 channel map
fig,ax=axes(8.6,5.2,"both"); r=np.linspace(0.90,1.0,50)
ax.fill_between([0.88,1.02],0.855,0.95,color=LO,zorder=1); ax.fill_between([0.88,1.02],0.54,0.60,color=LR,zorder=1)
ax.plot(r,r,"--",c=GRY,lw=1.8,label="no channel (y = x)"); ax.plot(r,0.95*r,c=ORG,lw=2.6,label="B1: lambda = 0.05, r_post = 0.95 r"); ax.plot(r,0.60*r,c=RED,lw=2.6,label="B2: lambda = 0.40, r_post = 0.60 r")
ax.text(0.882,0.80,"B1 image band [0.855, 0.95] (shaded above)",fontsize=9.5,color="#9A5A10",va="center"); ax.text(0.882,0.485,"B2 image band [0.54, 0.60]",fontsize=9.5,color=RED,va="center")
ax.set_xlim(0.88,1.02); ax.set_ylim(0.45,1.05); ax.set_xlabel("pre-channel radius r"); ax.set_ylabel("post-channel radius"); ax.legend(loc="center",fontsize=9.5,frameon=True,bbox_to_anchor=(0.5,0.30))
ax.set_title("Depolarizing map restricted to the training shell",color=INK,fontweight="bold"); save(fig,"Figure_02_ChannelMap")

# F3 pipeline
fig,ax=canvas(12.6,5.6,12.6,5.6); title(ax,6.3,5.25,"Frozen pipeline: training sees no channel, evaluation applies it")
S=[("Sample pairs\nshell r in [0.90,1.00]\n200,000 train\n20,000 val",BLU,LB),("Train MLP\n128-128, ReLU,\nLayerNorm; latent 8\nMSE to D_B or D_H",GRN,LG),("Apply channel\nto test pairs only\nB1: lambda=0.05\nB2: lambda=0.40",ORG,LO),("Compute per pair\nm, e_pre, e_post, s_f\nenvelope membership",PUR,LP),("Aggregate\nP_viol_env per seed\nWilcoxon, TOST",RED,LR)]
for i,(t,c,f) in enumerate(S):
    x=0.2+i*2.5; box(ax,x,1.9,2.2,2.2,t,c,f,8.6,lw=2)
    if i<4: arr(ax,(x+2.2,3.0),(x+2.5,3.0),GRY)
ax.add_patch(Rectangle((0.2,1.5),4.7,0.18,fc=GRN,ec="none",alpha=0.6)); ax.text(2.55,1.05,"no channel seen during training",ha="center",fontsize=9.5,color=GRN)
ax.add_patch(Rectangle((5.2,1.5),7.2,0.18,fc=ORG,ec="none",alpha=0.6)); ax.text(8.8,1.05,"channel enters only at evaluation",ha="center",fontsize=9.5,color="#9A5A10")
ax.text(6.3,0.3,"15 paired seeds x 2 systems (quantum, classical) x 2 channel strengths (B1, B2)",ha="center",fontsize=10,color=INK,style="italic")
save(fig,"Figure_03_Pipeline")

# F4 seeds
fig,ax=canvas(11.5,5.6,11.5,5.6); title(ax,5.75,5.25,"Paired seed structure")
box(ax,0.3,3.6,3.2,1.2,"base_seed = 1,300,000 + b\nb = 0, ..., 14",INK,LN,10.5,True)
for i,(t,c,f) in enumerate([("q_data_seed",BLU,LB),("c_data_seed",ORG,LO),("q_model_seed",GRN,LG),("c_model_seed",PUR,LP)]):
    box(ax,4.6+i*1.75,3.7,1.6,1.0,t,c,f,8.6,True); arr(ax,(3.5,4.2),(4.6+i*1.75,4.2),GRY,1.2) if i==0 else None
ax.text(8.0,5.0,"SeedSequence.spawn(4)",ha="center",fontsize=10,color=INK,style="italic")
for b in range(15):
    x=0.4+b*0.72; ax.add_patch(Rectangle((x,1.9),0.62,0.62,fc=LB,ec=BLU,lw=1.2)); ax.add_patch(Rectangle((x,1.1),0.62,0.62,fc=LO,ec=ORG,lw=1.2)); ax.text(x+0.31,0.8,str(b),ha="center",fontsize=8.5,color=INK)
ax.text(0.3,2.75,"quantum branch",fontsize=9.5,color=BLU,fontweight="bold"); ax.text(0.3,0.42,"seed index b (classical branch directly below the quantum branch of the same b)",fontsize=9.5,color=INK)
ax.text(11.2,1.2,"classical",fontsize=9,color=ORG,ha="right",rotation=0)
save(fig,"Figure_04_SeedStructure")

# F5 envelope geometry (derived)
fig,ax=axes(8.8,5.6,"both"); m=np.linspace(0,0.6,200)
ax.axvspan(0,0.02,color="#E3E3E3",zorder=0); ax.fill_between(m,-m-0.04,-m+0.04,color=LO,zorder=1,label="admissible band: s_f = -m + (e_post - e_pre), |e_post - e_pre| <= 0.04")
ax.plot(m,-m,c=ORG,lw=2.2,label="s_f = -m (exact representation)"); ax.axhline(0,c=RED,ls="--",lw=2,label="violation boundary s_f = 0"); ax.axvline(0.02,c=BLU,lw=2.2,label="tau_m = 0.02")
ax.fill_between(m[m<=0.04],0,(-m+0.04)[m<=0.04],color=LR,zorder=2,alpha=0.9)
ax.text(0.205,0.055,"violation region reachable by the\nenvelope bounds only if m < 0.04",fontsize=9.5,color=RED,va="center")

ax.set_xlim(0,0.6); ax.set_ylim(-0.7,0.12); ax.set_xlabel("true contraction margin m (shaded left strip: m < tau_m, excluded)"); ax.set_ylabel("learned shift s_f"); ax.legend(loc="lower left",fontsize=8.8)
ax.set_title("Envelope geometry in the (m, s_f) plane (derived from the identity s_f = -m + e_post - e_pre)",color=INK,fontweight="bold",fontsize=11); save(fig,"Figure_05_EnvelopeGeometry")

# F6 occupancy
cells=["(q, B1)","(q, B2)","(c, B1)","(c, B2)"]; lo=[17457,13074,64,6874]; hi=[19298,23666,205,7196]
fig,ax=axes(8.8,5.0,"y"); cols=[BLU,RED,ORG,PUR]
for i,(a,b,c) in enumerate(zip(lo,hi,cols)):
    ax.bar(i,b-a,bottom=a,color=c,width=0.5,zorder=3,alpha=0.85); ax.text(i,b+500,f"{a:,} to {b:,}",ha="center",fontsize=9.5); ax.text(i,-2300,f"{a/500:.1f}% to {b/500:.1f}%",ha="center",fontsize=9,color=GRY)
ax.set_xticks(range(4)); ax.set_xticklabels(cells); ax.set_ylim(0,27000); ax.set_ylabel("pairs in the envelope (of 50,000)")
ax.set_title("Envelope occupancy: range over 15 seeds",color=INK,fontweight="bold"); save(fig,"Figure_06_Occupancy")

# F7 primary metric zeros
fig,ax=axes(8.4,4.8,"y")
for i,c in enumerate(cols): ax.bar(i,0.0007,color=c,width=0.5,zorder=3); ax.text(i,0.0013,"0.00",ha="center",fontweight="bold")
ax.axhline(0.02,ls="--",c=GRY,lw=1.6); ax.text(3.45,0.0215,"illustrative reference y = 0.02",ha="right",fontsize=9.5,color=GRY)
ax.set_xticks(range(4)); ax.set_xticklabels(["quantum B1","quantum B2","classical B1","classical B2"]); ax.set_ylim(0,0.05); ax.set_ylabel("P_viol_env")
ax.set_xlabel("every cell: 15 seeds, observed value exactly 0 (bars drawn at minimum visible height)",fontsize=9.5)
ax.set_title("Primary metric per cell",color=INK,fontweight="bold"); save(fig,"Figure_07_PrimaryMetric")

# F8 out-of-envelope
fig,(a1,a2)=plt.subplots(1,2,figsize=(11,4.8),facecolor="white")
for a in (a1,a2):
    a.grid(axis="y",color=GRID,zorder=0); a.set_axisbelow(True)
    for s in ("top","right"): a.spines[s].set_visible(False)
a1.bar(range(4),[30,0,2452,0],color=cols,width=0.55,zorder=3)
for i,v in enumerate([30,0,2452,0]): a1.text(i,v+60,f"{v:,}",ha="center",fontweight="bold")
a1.set_xticks(range(4)); a1.set_xticklabels(cells); a1.set_ylabel("out-of-envelope violations"); a1.set_title("Counts",color=INK,fontweight="bold"); a1.set_ylim(0,2900)
v=[1.48e-3,-6.66e-4,7.14e-4,-5.30e-8]; a2.bar(range(4),np.array(v)*1e3,color=cols,width=0.55,zorder=3); a2.axhline(0,c="k",lw=1)
for i,x in enumerate(v): a2.text(i,x*1e3+(0.06 if x>0 else -0.14),f"{x:.2e}",ha="center",fontsize=9,fontweight="bold")
a2.set_xticks(range(4)); a2.set_xticklabels(cells); a2.set_ylabel("max s_f outside envelope (x 1e-3)"); a2.set_title("Largest s_f",color=INK,fontweight="bold"); a2.set_ylim(-1.0,1.9)
fig.suptitle("Out-of-envelope diagnostics (diagnostic only)",color=INK,fontweight="bold",y=1.02); fig.tight_layout(); save(fig,"Figure_08_OutOfEnvelope")

# F9 degeneracy dot matrix
fig,ax=axes(9.2,4.2,"x")
for j,(n,c,mk) in enumerate([("Delta_Q",BLU,"o"),("Delta_C",ORG,"s"),("Theta = Delta_Q - Delta_C",GRN,"D")]): ax.plot(range(15),[2-j]*15,mk,c=c,ms=9,zorder=3); ax.text(-0.8,2-j,n,ha="right",va="center",fontsize=10)
ax.set_xlim(-6,14.6); ax.set_ylim(-0.7,3.3); ax.set_yticks([]); ax.set_xticks(range(15)); ax.set_xlabel("seed index b")
ax.text(4,2.85,"every value is exactly 0 in all 15 seeds\nWilcoxon statistic 0.0, p = NaN; TOST CI90 = [0, 0]",ha="center",fontsize=9.5,color=RED); ax.set_ylim(-0.7,3.6)
ax.set_title("Degenerate paired differences",color=INK,fontweight="bold"); save(fig,"Figure_09_Degenerate")

# F10 noise scale
fig,ax=axes(8.6,5.0,"y"); ax.set_yscale("log")
for y,c,l in [(0.02,BLU,"tau_m = epsilon = 0.02 (frozen thresholds)"),(1.48e-3,RED,"largest out-of-envelope s_f: quantum B1, 1.48e-3"),(7.14e-4,ORG,"classical B1, 7.14e-4")]: ax.axhline(y,c=c,lw=3.2 if y==0.02 else 2.2); ax.text(0.02,y*1.15,l,fontsize=9.5,color=c,transform=ax.get_yaxis_transform())
ax.annotate("",xy=(0.7,0.02),xytext=(0.7,1.48e-3),arrowprops=dict(arrowstyle="<->",color="k",lw=1.6),xycoords=("axes fraction","data"),textcoords=("axes fraction","data")); ax.text(0.72,0.0055,"ratio 0.02 / 1.48e-3 = 13.5 (derived)",fontsize=9.5,transform=ax.get_yaxis_transform())
ax.set_ylim(3e-4,0.06); ax.set_xticks([]); ax.set_ylabel("distance scale (log)"); ax.set_title("Noise scale versus conditioning threshold",color=INK,fontweight="bold"); save(fig,"Figure_10_NoiseScale")

# F11 decision table
fig,ax=canvas(12,5.8,12,5.8); title(ax,6,5.5,"Frozen decision table")
box(ax,3.8,4.2,4.4,0.9,"Wilcoxon on Delta_Q\n(one-sided, alpha 0.05)",INK,LN,10,True)
box(ax,0.2,2.2,3.4,1.2,"not significant\nREVIEW OR CLOSE",RED,LR,10,True)
box(ax,4.3,2.2,3.4,1.2,"significant + TOST passes\nGENERIC REPRESENTATION EFFECT",GRN,LG,9.2,True)
box(ax,8.4,2.2,3.4,1.2,"significant + TOST fails\nPRELIMINARY FAILURE PATTERN",ORG,LO,9.2,True)
for x in (1.9,6.0,10.1): arr(ax,(6,4.2),(x,3.4),GRY,1.4)
box(ax,3.0,0.4,6,0.9,"effect disappears at higher d or larger N: capacity / generalization",PUR,LP,9.6,False)
ax.add_patch(FancyBboxPatch((0.1,2.1),3.6,1.4,boxstyle="round,pad=0.05,rounding_size=0.15",fc="none",ec=RED,lw=3.2))
ax.text(1.9,1.8,"OBSERVED OUTCOME (statistic degenerate)",ha="center",fontsize=9,color=RED,fontweight="bold")
save(fig,"Figure_11_Decision")

# F12 three readings
fig,ax=canvas(12.2,5.2,12.2,5.2); title(ax,6.1,4.9,"Three non-exclusive readings of P_viol_env = 0")
R=[("Reading 1\nGeneralization\nwithin the regime","the MLP preserves contraction\nfor the tested shell, channels,\nseeds and architecture",GRN,LG),("Reading 2\nEnvelope excludes\nthe failure mode","violations occur outside the\nenvelope (order 1e-3) but are\nexcluded by construction",ORG,LO),("Reading 3\nDesign is not\ndiscriminating","Delta_Q = 0 in all seeds, so\nthe test machinery is not\nexercised",PUR,LP)]
for i,(h,t,c,f) in enumerate(R):
    x=0.3+i*4.0; box(ax,x,1.3,3.6,3.0,"",c,f,lw=2.2); ax.text(x+1.8,3.7,h,ha="center",va="center",fontsize=10.5,fontweight="bold",color=c); ax.text(x+1.8,2.25,t,ha="center",va="center",fontsize=9.6,linespacing=1.4)
ax.text(6.1,0.6,"The paper reports all three and does not choose among them.",ha="center",fontsize=10.5,style="italic",color=INK)
save(fig,"Figure_12_Readings")
