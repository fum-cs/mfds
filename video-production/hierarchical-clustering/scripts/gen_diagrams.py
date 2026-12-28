import os, sys, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, leaves_list
from scipy.spatial.distance import pdist, squareform

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "public", "diagrams")
os.makedirs(OUT, exist_ok=True)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=110)
    plt.close(fig)
    print("wrote", name)

# motivation
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
ax.text(0.5, 0.9, "One fixed partition  vs.  a nested family (hierarchy)", ha="center", fontsize=26, weight="bold")
ax.text(0.25, 0.5, "Single partition\nK=3: 3 flat groups\nNo nesting between K values", ha="center", fontsize=20,
        bbox=dict(boxstyle="round", fc="#fdecea", ec="#c0492f"))
ax.text(0.75, 0.5, "Hierarchical clustering\nDendrogram: nested partitions\nCut at any height -> any K", ha="center", fontsize=20,
        bbox=dict(boxstyle="round", fc="#e8f1f3", ec="#2f5f6b"))
ax.text(0.5, 0.15, "A dendrogram represents a family of partitions, not a single answer.", ha="center", fontsize=18, style="italic")
save(fig, "motivation.png")

# paradigms
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
ax.text(0.5, 0.88, "Two paradigms", ha="center", fontsize=26, weight="bold")
ax.text(0.25, 0.62, "Agglomerative\nbottom-up\nN singletons -> N-1 merges", ha="center", fontsize=20,
        bbox=dict(boxstyle="round", fc="#e8f1f3", ec="#2f5f6b"))
ax.text(0.5, 0.62, "vs.", ha="center", fontsize=22, weight="bold")
ax.text(0.75, 0.62, "Divisive\ntop-down\none cluster -> repeated splits", ha="center", fontsize=20,
        bbox=dict(boxstyle="round", fc="#fdecea", ec="#c0492f"))
ax.text(0.5, 0.35, "Binary merge or split => rooted binary tree", ha="center", fontsize=18)
ax.text(0.5, 0.2, "Leaves = observations; internal nodes = merges/splits; height = dissimilarity", ha="center", fontsize=16, style="italic")
save(fig, "paradigms.png")

# dendrogram reading
rng = np.random.default_rng(1)
X = np.vstack([rng.normal((0,0),0.4,size=(5,2)), rng.normal((4,0),0.4,size=(5,2)), rng.normal((2,3),0.4,size=(5,2))])
Zd = linkage(X, method="average")
fig, ax = plt.subplots(figsize=(16, 6))
dendrogram(Zd, ax=ax, no_labels=True)
ax.axhline(1.5, color="#c0492f", ls="--", lw=2)
ax.text(0.02, 1.6, "cut -> K clusters", color="#c0492f", fontsize=15, transform=ax.get_yaxis_transform())
ax.set_title("Dendrogram: leaves=observations, height=merge dissimilarity")
ax.set_ylabel("dissimilarity")
save(fig, "dendrogram.png")

# linkage geometric
A = np.array([[0.0,0.0],[0.7,1.1],[1.1,-0.1],[1.4,0.7]])
B = np.array([[4.0,0.2],[4.5,1.4],[5.1,-0.2],[5.5,0.8]])
pairs = [(i,j) for i in range(len(A)) for j in range(len(B))]
dists = np.array([np.linalg.norm(A[i]-B[j]) for i,j in pairs])
single_pair = pairs[int(np.argmin(dists))]
complete_pair = pairs[int(np.argmax(dists))]
avg = dists.mean()
fig, axes = plt.subplots(1,3,figsize=(16,5))
titles = ["Single: min cross-pair", "Complete: max cross-pair", "Group average: all pairs"]
for k,ax in enumerate(axes):
    ax.scatter(A[:,0],A[:,1],c="#2f5f6b",s=60)
    ax.scatter(B[:,0],B[:,1],c="#c0492f",s=60,marker="s")
    for (i,j) in pairs:
        ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],color="#64748b",alpha=0.62,lw=1.2)
    if k==0:
        i,j=single_pair
        ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],"k-",lw=3.2)
        ax.scatter([A[i,0],B[j,0]],[A[i,1],B[j,1]],c="black",s=145,zorder=5)
        ax.text(0.5,0.04,f"selected = {np.linalg.norm(A[i]-B[j]):.2f}",transform=ax.transAxes,ha="center",fontsize=12)
    elif k==1:
        i,j=complete_pair
        ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],"k-",lw=2.5)
        ax.scatter([A[i,0],B[j,0]],[A[i,1],B[j,1]],c="black",s=120,zorder=5)
        ax.text(0.5,0.04,f"selected = {np.linalg.norm(A[i]-B[j]):.2f}",transform=ax.transAxes,ha="center",fontsize=12)
    else:
        for (i,j) in pairs:
            ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],color="#7b2cbf",alpha=0.72,lw=1.55)
        ax.text(0.5,0.04,f"mean of all {len(pairs)} pairs = {avg:.2f}",transform=ax.transAxes,ha="center",fontsize=12)
    ax.set_title(titles[k])
    ax.set_xlim(-0.5,6); ax.set_ylim(-0.8,2)
    ax.set_xticks([]); ax.set_yticks([])
save(fig, "linkage.png")

# bridge example
rng = np.random.default_rng(0)
g1 = rng.normal((-4.0,0.0),0.6,size=(8,2))
g2 = rng.normal((4.0,0.0),0.6,size=(8,2))
g3 = rng.normal((0.0,5.0),0.6,size=(8,2))
bridge = np.column_stack([np.linspace(-3.4,3.4,9), np.linspace(-0.4,0.4,9)])
Xb = np.vstack([g1,g2,g3,bridge])
D1 = pdist(Xb)
fig = plt.figure(figsize=(16,6))
gs = fig.add_gridspec(1,4,width_ratios=[1.2,1,1,1])
ax0 = fig.add_subplot(gs[0])
ax0.scatter(g1[:,0],g1[:,1],s=20,c="#2f5f6b")
ax0.scatter(g2[:,0],g2[:,1],s=20,c="#c0492f")
ax0.scatter(g3[:,0],g3[:,1],s=20,c="#2ca02c")
ax0.scatter(bridge[:,0],bridge[:,1],s=20,c="#777777")
ax0.set_title("data: 3 groups + bridge")
ax0.set_xticks([]); ax0.set_yticks([])
for ax,m in zip([fig.add_subplot(gs[1]),fig.add_subplot(gs[2]),fig.add_subplot(gs[3])],["single","complete","average"]):
    Zm = linkage(D1, method=m)
    dendrogram(Zm, ax=ax, no_labels=True, color_threshold=0, above_threshold_color="0.3")
    ax.set_title(m+" linkage")
    ax.set_ylabel("dissimilarity")
    ax.set_xticks([])
save(fig, "bridge.png")

# six observations
names = ["A","B","C","D","E","F"]
coords = [0,1,3,8,9,15]
fig = plt.figure(figsize=(16,6))
gs = fig.add_gridspec(1,2,width_ratios=[1.2,1])
ax0 = fig.add_subplot(gs[0])
ys = [0]*len(coords)
ax0.scatter(coords, ys, s=120, c="#2f5f6b", zorder=3)
for name,x in zip(names,coords):
    ax0.text(x, 0.12, name, ha="center", fontsize=18, weight="bold")
    ax0.text(x, -0.18, str(x), ha="center", fontsize=15)
ax0.set_xlim(-1,16); ax0.set_ylim(-0.5,0.5)
ax0.set_yticks([]); ax0.set_xlabel("coordinate")
ax0.set_title("Six observations on a line")
# distance matrix text
ax1 = fig.add_subplot(gs[1])
ax1.axis("off")
mat = [[0,1,3,8,9,15],[1,0,2,7,8,14],[3,2,0,5,6,12],[8,7,5,0,1,7],[9,8,6,1,0,6],[15,14,12,7,6,0]]
header = "     " + "  ".join(f"{n:>2}" for n in names)
lines = [header]
for n,row in zip(names,mat):
    lines.append(f"  {n}  " + "  ".join(f"{v:>2}" for v in row))
ax1.text(0.05,0.95,"\n".join(lines), family="monospace", fontsize=14, va="top")
ax1.set_title("Pairwise distance matrix")
save(fig, "sixobs.png")

# sixobs linkage calculations
fig, ax = plt.subplots(figsize=(16,6))
ax.axis("off")
ax.text(0.5,0.92,"Linkage for {A,B} versus C", ha="center", fontsize=24, weight="bold")
ax.text(0.5,0.82,"d(A,C)=3,  d(B,C)=2", ha="center", fontsize=20)
items = [
 ("Single linkage", "min(3, 2) = 2", "#2f5f6b"),
 ("Complete linkage", "max(3, 2) = 3", "#c0492f"),
 ("Group average", "(3 + 2) / 2 = 2.5", "#7b2cbf"),
]
y=0.68
for title, calc, col in items:
    ax.text(0.35, y, title, ha="center", fontsize=20, weight="bold", color=col)
    ax.text(0.65, y, calc, ha="center", fontsize=20)
    y -= 0.16
ax.text(0.5,0.22,"Same clusters, different merge heights.", ha="center", fontsize=18, style="italic")
save(fig, "sixobs_linkage.png")

# z matrices
fig, ax = plt.subplots(figsize=(16,6))
ax.axis("off")
Zs = {
 "Single": [[0,1,1,2],[3,4,1,2],[2,6,2,3],[7,8,5,5],[5,9,6,6]],
 "Complete": [[0,1,1,2],[3,4,1,2],[2,6,3,3],[5,7,7,3],[8,9,15,6]],
 "Average": [[0,1,1,2],[3,4,1,2],[2,6,2.5,3],[5,7,6.5,3],[8,9,9.333,6]],
}
x=0.08
for name,Z in Zs.items():
    ax.text(x,0.92,name+" linkage", fontsize=18, weight="bold")
    y=0.86
    for row in Z:
        ax.text(x,y, str(row), family="monospace", fontsize=15)
        y -= 0.055
    x += 0.32
ax.text(0.5,0.05,"Columns: cluster1, cluster2, height, size. Original indices 0..5; new clusters 6,7,...", ha="center", fontsize=15, style="italic")
save(fig, "zmatrices.png")

# divisive score table
fig, ax = plt.subplots(figsize=(16,6))
ax.axis("off")
ax.text(0.5,0.92,"Macnaughton-Smith scores after seeding H={A}", ha="center", fontsize=22, weight="bold")
header = ["Candidate","Avg to rest of G","Avg to H","s(i)"]
rows = [["B","3.80","0.20","3.60"],["C","3.65","0.40","3.25"],["D","2.50","5.00","-2.50"],["E","2.55","5.20","-2.65"],["F","2.70","5.40","-2.70"]]
colx = [0.2,0.42,0.62,0.82]
y=0.82
for i,h in enumerate(header):
    ax.text(colx[i],y,h,ha="center",fontsize=16,weight="bold")
y-=0.06
for row in rows:
    for i,val in enumerate(row):
        ax.text(colx[i],y,val,ha="center",fontsize=16)
    y-=0.06
ax.text(0.5,0.38,"B moves to H, then C moves to H. Remaining scores are negative, so stop.", ha="center", fontsize=16)
ax.text(0.5,0.28,"Final split: H={A,B,C}, G={D,E,F}", ha="center", fontsize=18, weight="bold")
save(fig, "divisive.png")

# advantages
fig, ax = plt.subplots(figsize=(16,6))
ax.axis("off")
ax.text(0.5,0.92,"Advantages and limitations", ha="center", fontsize=24, weight="bold")
adv = ["No K needed at construction","Nested partitions at several resolutions","Many dissimilarity measures","Interpretable merge history"]
lim = ["Greedy, irreversible merges","Depends on distance, scaling, linkage, outliers","Single linkage can chain","Complete sensitive to distant pairs","O(N^2) memory","Dendrogram always exists"]
y=0.82
ax.text(0.25,y,"Advantages",ha="center",fontsize=18,weight="bold",color="#2f5f6b"); y-=0.06
for a in adv:
    ax.text(0.25,y,"• "+a,ha="center",fontsize=16); y-=0.055
y=0.82
ax.text(0.75,y,"Limitations",ha="center",fontsize=18,weight="bold",color="#c0492f"); y-=0.06
for l in lim:
    ax.text(0.75,y,"• "+l,ha="center",fontsize=16); y-=0.055
save(fig, "advantages.png")

# summary
fig, ax = plt.subplots(figsize=(16,6))
ax.axis("off")
items = ["Agglomerative: N-1 merges (bottom-up)","Divisive: repeated splits (top-down)",
        "Dendrogram: leaves, merges, heights, cuts","Single chains; complete compact; average compromise",
        "Z matrix: indices, height, size","Nested family; not proof of structure"]
y=0.9
for it in items:
    ax.text(0.08,y,"• "+it,ha="left",fontsize=18); y-=0.12
ax.set_title("Summary", fontsize=24)
save(fig, "summary.png")

print("ALL DONE")
