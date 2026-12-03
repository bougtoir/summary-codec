import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import pandas as pd, json, glob, os

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":7,
    "axes.titlesize":7,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":6,
    "legend.fontsize":6,"figure.dpi":300,"savefig.dpi":300,"axes.linewidth":0.6})
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.dirname(os.path.abspath(__file__))
MM=1/25.4; W=180*MM; H2=120*MM; H3=90*MM

# ---------- Figure 1: concept / architecture ----------
fig,axs=plt.subplots(1,2,figsize=(W,70*MM),gridspec_kw={"width_ratios":[1.15,1]})
ax=axs[0]; ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
ax.text(0,9.6,"a",fontweight="bold",fontsize=8)
def box(x,y,w,h,t,fc):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.15",fc=fc,ec="k",lw=0.7))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=6.5)
box(3.4,7.4,3.2,1.3,"Visible object V\n(figure or table)","#dce9f7")
box(0.2,4.6,3.0,1.3,"Payload P\ncanonical JSON:\ninputs, displayed","#e9f5e6")
box(3.4,4.6,3.2,1.3,"Manifest M\nlevel, hashes,\nprovenance, contract C","#fdf2d0")
box(6.8,4.6,3.0,1.3,"Signature Σ\nEd25519 over\nH(M)+H(P)","#f7dcdc")
box(3.4,1.4,3.2,1.3,"Envelope in container\nSVG metadata · PNG scDC · TIFF tag","#e8e8e8")
for (a,b) in [((5,7.4),(5,5.9)),((3.2,5.2),(3.4,5.2)),((6.6,5.2),(6.8,5.2)),((5,4.6),(5,2.7))]:
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=8,lw=0.8,color="0.3"))
ax.text(5,0.6,"O = (V, P, M, C, Σ)",ha="center",fontsize=7,fontweight="bold")
ax2=axs[1]; ax2.set_xlim(0,10); ax2.set_ylim(0,10); ax2.axis("off")
ax2.text(0,9.6,"b",fontweight="bold",fontsize=8)
steps=["1 detect format","2 extract envelope","3 verify hashes","4 verify signature",
       "5 recompute V from P","6 run level contract","→ explicit status"]
colours=["#dce9f7"]*5+["#fdf2d0"]+["#e9f5e6"]
for i,(s,c) in enumerate(zip(steps,colours)):
    ax2.add_patch(FancyBboxPatch((1.2,8.2-i*1.1),7.6,0.9,boxstyle="round,pad=0.1",fc=c,ec="k",lw=0.7))
    ax2.text(5,8.65-i*1.1,s,ha="center",va="center",fontsize=6.5)
    if i<6: ax2.add_patch(FancyArrowPatch((5,8.2-i*1.1),(5,8.0-i*1.1),arrowstyle="-|>",mutation_scale=7,lw=0.7,color="0.3"))
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_1.png"); fig.savefig(f"{OUT}/Figure_1.svg"); plt.close(fig)

# ---------- Figure 2: levels as contracts ----------
fig,axs=plt.subplots(1,3,figsize=(W,60*MM))
ax=axs[0]; ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(0,9.8,"a",fontweight="bold",fontsize=8)
lv=[("L0","visual integrity"),("L1","displayed values"),("L2","re-run analysis"),
    ("L3","prespecified secondary queries"),("L4","canonical dataset")]
cols=["#f2f2f2","#dce9f7","#b7d4ee","#8fbde4","#5f9fd4"]
for i,(l,d) in enumerate(lv):
    ax.add_patch(FancyBboxPatch((0.3,7.9-i*1.55),3.0+1.4*i,1.35,boxstyle="round,pad=0.1",fc=cols[i],ec="k",lw=0.6))
    ax.text(0.6,8.35-i*1.55,f"{l}",fontweight="bold",fontsize=7,va="center")
    ax.text(1.6,8.35-i*1.55,d,fontsize=6,va="center")
ax.text(5,0.4,"cumulative; higher is not always better",fontsize=6,style="italic",ha="center")
ax=axs[1]; ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
ax.text(0,9.8,"b",fontweight="bold",fontsize=8)
ax.text(0.4,8.9,"T7 forged level claims",fontsize=6.5,fontweight="bold")
cases=[("L3, no secondary data","LEVEL_NOT_SATISFIED"),
       ("L3, unknown query","LEVEL_NOT_SATISFIED"),
       ("L4, missing contract","LEVEL_NOT_SATISFIED"),
       ("L4, wrong canonical hash","LEVEL_NOT_SATISFIED")]
for i,(c,r) in enumerate(cases):
    ax.text(0.5,7.9-i*1.1,f"• {c}",fontsize=6)
    ax.text(0.9,7.45-i*1.1,f"→ {r}",fontsize=6,color="#b02020",fontweight="bold")
ax=axs[2]
ax.text(-0.5,9.5,"c",fontweight="bold",fontsize=8,transform=ax.transData)
ax.bar(["Forged\nclaims","Correctly\nrejected"],[12,12],color=["#b7d4ee","#5f9fd4"],width=0.5)
ax.text(1,12.3,"12/12",ha="center",fontsize=7,fontweight="bold")
ax.set_ylabel("containers"); ax.set_ylim(0,14)
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_2.png"); fig.savefig(f"{OUT}/Figure_2.svg"); plt.close(fig)

# ---------- Figure 3: semantic vs cryptographic validity ----------
fig,ax=plt.subplots(figsize=(140*MM,80*MM))
ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
def b3(x,y,w,h,t,fc,fs=6):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.15",fc=fc,ec="k",lw=0.8))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs)
b3(0.4,7.6,3.0,1.7,"Insider edits\ndisplayed value","#fdf2d0")
b3(0.4,4.9,3.0,1.7,"recompute hashes\n+ new key + re-sign","#fdf2d0")
b3(4.3,6.2,2.6,2.0,"Object passes all\ncryptographic checks\n✓ hashes ✓ signature","#dce9f7",fs=6.5)
b3(4.3,2.2,2.6,2.0,"recomputed V\n≠ stored displayed","#f7dcdc")
b3(7.8,4.9,2.0,2.4,"SEMANTIC_\nMISMATCH","#b02020",fs=7)
ax.add_patch(FancyArrowPatch((3.4,8.45),(4.3,7.4),arrowstyle="-|>",mutation_scale=9,lw=0.9))
ax.add_patch(FancyArrowPatch((3.4,5.75),(4.3,6.4),arrowstyle="-|>",mutation_scale=9,lw=0.9))
ax.add_patch(FancyArrowPatch((5.6,6.2),(5.6,4.2),arrowstyle="-|>",mutation_scale=9,lw=0.9))
ax.add_patch(FancyArrowPatch((6.9,3.2),(7.8,5.6),arrowstyle="-|>",mutation_scale=9,lw=0.9))
ax.add_patch(FancyArrowPatch((6.9,7.2),(7.8,6.4),arrowstyle="-|>",mutation_scale=9,lw=0.9))
ax.text(5.0,1.2,"15/15 forged objects detected — cryptography alone cannot tell the lie",
        ha="center",fontsize=7,fontweight="bold")
ax.text(5.0,0.3,"truth ≠ signature;  the contract = integrity + semantics + level",
        ha="center",fontsize=6.5,style="italic")
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_3.png"); fig.savefig(f"{OUT}/Figure_3.svg"); plt.close(fig)

# ---------- Figure 4: cross-format matrix + manipulation classes ----------
fig,axs=plt.subplots(1,3,figsize=(W,60*MM),gridspec_kw={"width_ratios":[1,0.8,1.4]})
ax=axs[0]; ax.text(-0.15,1.02,"a",fontweight="bold",fontsize=8,transform=ax.transAxes)
m=np.ones((4,3))
im=ax.imshow(m,cmap=matplotlib.colors.ListedColormap(["#5f9fd4"]),vmin=0,vmax=1,aspect="auto")
ax.set_xticks(range(3)); ax.set_xticklabels(["SVG","PNG","TIFF"])
ax.set_yticks(range(4)); ax.set_yticklabels(["mean_sd","contingency","histogram","survival"])
for i in range(4):
    for j in range(3):
        ax.text(j,i,"4/4\nVALID",ha="center",va="center",fontsize=5,color="white")
ax.set_title("encode→verify matrix",fontsize=7)
ax=axs[1]; ax.text(-0.15,1.02,"b",fontweight="bold",fontsize=8,transform=ax.transAxes)
d=[0.002,0.070,0.061]
ax.bar(["SVG","PNG","TIFF"],d,color="#8fbde4",width=0.55)
for x,v in enumerate(d): ax.text(x,v+0.002,f"{v*1000:.0f} ms",ha="center",fontsize=6)
ax.set_ylabel("encode time (s)"); ax.set_title("median encode",fontsize=7)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax=axs[2]; ax.text(-0.15,1.02,"c",fontweight="bold",fontsize=8,transform=ax.transAxes)
res=pd.read_csv(f"{ROOT}/03_PHASE1/corruption_tests/results.csv")
grp=res.groupby("observed").size().reindex(["VALID","PARTIALLY_VERIFIABLE","PAYLOAD_MISSING","CORRUPT"]).fillna(0)
colors={"VALID":"#5f9fd4","PARTIALLY_VERIFIABLE":"#e8a33d","PAYLOAD_MISSING":"#d96a6a","CORRUPT":"#8a5fa0"}
ax.barh(range(len(grp)),grp.values,color=[colors[s] for s in grp.index],height=0.6)
for i,v in enumerate(grp.values): ax.text(v+0.5,i,str(int(v)),va="center",fontsize=6)
ax.set_yticks(range(len(grp))); ax.set_yticklabels(grp.index,fontsize=6)
ax.invert_yaxis(); ax.set_xlabel("manipulated containers (n=168)")
ax.set_title("no silent VALID",fontsize=7)
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_4.png"); fig.savefig(f"{OUT}/Figure_4.svg"); plt.close(fig)

# ---------- Figure 5: biomedical reproduction ----------
fig,axs=plt.subplots(1,3,figsize=(W,62*MM))
rr=json.load(open(f"{ROOT}/04_PHASE2/reanalysis_demo/reanalysis_results.json"))
ax=axs[0]; ax.text(-0.15,1.02,"a",fontweight="bold",fontsize=8,transform=ax.transAxes)
km=rr["landmark_S1000d"]
ax.bar(["untreated","treated"],[km["no"],km["yes"]],color=["#b7d4ee","#5f9fd4"],width=0.55)
ax.set_ylabel("S(1000 d)"); ax.set_title("landmark survival (from figure alone)",fontsize=7)
for x,v in enumerate([km["no"],km["yes"]]): ax.text(x,v+0.01,f"{v:.3f}",ha="center",fontsize=6)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax=axs[1]; ax.text(-0.15,1.02,"b",fontweight="bold",fontsize=8,transform=ax.transAxes)
rm=rr["rmst_1500d"]
ax.bar(["untreated","treated"],[rm["no"],rm["yes"]],color=["#b7d4ee","#5f9fd4"],width=0.55)
ax.set_ylabel("RMST (days, τ=1500)"); ax.set_title("restricted mean survival",fontsize=7)
for x,v in enumerate([rm["no"],rm["yes"]]): ax.text(x,v+15,f"{v:.1f}",ha="center",fontsize=6)
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax=axs[2]; ax.text(-0.15,1.02,"c",fontweight="bold",fontsize=8,transform=ax.transAxes)
smd=rr["table1_smd_by_arm"]
labels=list(smd.keys()); vals=[smd[k] for k in labels]
ax.barh(range(len(vals)),vals,color="#8fbde4",height=0.55)
ax.axvline(0,color="k",lw=0.6)
ax.set_yticks(range(len(vals))); ax.set_yticklabels(labels,fontsize=6)
ax.set_xlabel("standardized mean difference"); ax.set_title("Table 1 SMDs",fontsize=7)
ax.invert_yaxis()
for s in ["top","right"]: ax.spines[s].set_visible(False)
fig.suptitle("log-rank χ² = 8.565, P = 0.0034  ·  24/24 objects VALID + reproduced + reanalysis_ok",
             fontsize=7,y=1.02)
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_5.png",bbox_inches="tight"); fig.savefig(f"{OUT}/Figure_5.svg",bbox_inches="tight"); plt.close(fig)

# ---------- Figure 6: threat model boundary ----------
fig,ax=plt.subplots(figsize=(140*MM,75*MM))
ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
ax.add_patch(FancyBboxPatch((0.4,1.0),5.6,8.0,boxstyle="round,pad=0.2",fc="#e9f5e6",ec="k",lw=0.9))
ax.text(3.2,8.6,"INSIDE the claimed threat model",ha="center",fontsize=7.5,fontweight="bold")
inside=["post-signing payload edits → SIGNATURE_INVALID","envelope stripping → PAYLOAD_MISSING",
        "visible-content alteration → PARTIALLY_VERIFIABLE","insider re-sign forgery → SEMANTIC_MISMATCH",
        "forged level claims → LEVEL_NOT_SATISFIED","corrupt containers → CORRUPT"]
for i,t in enumerate(inside): ax.text(0.7,7.7-i*1.05,"✓ "+t,fontsize=6.5)
ax.add_patch(FancyBboxPatch((6.4,1.0),3.4,8.0,boxstyle="round,pad=0.2",fc="#f7dcdc",ec="k",lw=0.9))
ax.text(8.1,8.6,"OUTSIDE (disclosed)",ha="center",fontsize=7.5,fontweight="bold")
outside=["pre-signing fabrication","fraud prevention in general","author-chosen non-disclosure",
         "naive re-save stripping\n(detected, not silent)"]
for i,t in enumerate(outside): ax.text(6.7,7.7-i*1.15,"✗ "+t,fontsize=6.5)
fig.tight_layout(); fig.savefig(f"{OUT}/Figure_6.png"); fig.savefig(f"{OUT}/Figure_6.svg"); plt.close(fig)
print("figures written")
