import os, sys, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from skimage.color import rgb2lab
from scipy.cluster.hierarchy import linkage, dendrogram, leaves_list
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "public", "diagrams")
os.makedirs(OUT, exist_ok=True)
IMGDIR = "/data/git/fum-cs/mfds/notebooks/high-dimensional-spaces/images"

files = sorted(f for f in os.listdir(IMGDIR) if f.endswith(".jpg") and f != "Ronald_Fisher.jpg")
images = [np.asarray(Image.open(os.path.join(IMGDIR, f))) for f in files]
stems = [f[:-4] for f in files]
series = [re.sub(r"\d+$", "", s) for s in stems]
SERIES = ["flower", "ocean", "tiger"]
truth = np.array([SERIES.index(s) for s in series])
BINS = 8
RANGES = [(0, 100), (-128, 128), (-128, 128)]

def colour_histogram(img, bins=BINS):
    lab = rgb2lab(img / 255.0)
    parts = [np.histogram(lab[..., ch], bins=bins, range=RANGES[ch])[0] for ch in range(3)]
    h = np.concatenate(parts).astype(float)
    return h / h.sum()

X_hist = np.array([colour_histogram(im) for im in images])
Z = linkage(X_hist, method="ward")
leaf_order = leaves_list(Z)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=110)
    plt.close(fig)
    print("wrote", name)

# motivation: fixed partition vs hierarchy (text-based simple)
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
ax.text(0.5, 0.9, "One fixed partition  vs.  a nested family (hierarchy)", ha="center", fontsize=22, weight="bold")
ax.text(0.25, 0.5, "Single K-means partition\nK=3: 3 flat groups\nNo nesting between K values", ha="center", fontsize=16,
        bbox=dict(boxstyle="round", fc="#fdecea", ec="#c0492f"))
ax.text(0.75, 0.5, "Hierarchical clustering\nDendrogram: nested partitions\nCut at any height -> any K", ha="center", fontsize=16,
        bbox=dict(boxstyle="round", fc="#e8f1f3", ec="#2f5f6b"))
ax.text(0.5, 0.15, "A dendrogram represents a family of partitions, not a single answer.", ha="center", fontsize=14, style="italic")
save(fig, "motivation.png")

# agglomerative: small 5-point merge sketch
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
ax = axes[0]
pts = np.array([[0,0],[1,0.5],[2,0],[4,0],[5,0.5]])
ax.scatter(pts[:,0], pts[:,1], s=80, c="#2f5f6b")
for i,p in enumerate(pts):
    ax.text(p[0], p[1]+0.15, str(i), ha="center")
ax.set_title("Start: 5 singleton clusters")
ax.set_xlim(-0.5,5.5); ax.set_ylim(-0.5,1.2)
ax2 = axes[1]
# dendrogram of these 5 points
from scipy.spatial.distance import pdist
D = pdist(pts)
Z2 = linkage(D, method="single")
dendrogram(Z2, ax=ax2, labels=[str(i) for i in range(5)])
ax2.set_title("Agglomerative merges (single linkage)")
save(fig, "agglomerative.png")

# divisive
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
ax.text(0.5, 0.85, "Divisive (top-down)", ha="center", fontsize=22, weight="bold")
ax.text(0.5, 0.65, "Start: one cluster with all observations", ha="center", fontsize=16)
ax.text(0.5, 0.5, "Repeatedly split a selected cluster into two", ha="center", fontsize=16)
ax.text(0.5, 0.35, "K-means (K=2) at each node: simple but not monotone", ha="center", fontsize=14, color="#c0492f")
ax.text(0.5, 0.2, "Macnaughton-Smith: nested by construction", ha="center", fontsize=14, color="#2f5f6b")
save(fig, "divisive.png")

# dendrogram reading
fig, ax = plt.subplots(figsize=(16, 6))
# use a small dendrogram
rng = np.random.default_rng(1)
X = np.vstack([rng.normal((0,0),0.4,size=(5,2)), rng.normal((4,0),0.4,size=(5,2)), rng.normal((2,3),0.4,size=(5,2))])
Zd = linkage(X, method="average")
dd = dendrogram(Zd, ax=ax, no_labels=True)
ax.axhline(1.5, color="#c0492f", ls="--", lw=2)
ax.text(0.02, 1.6, "cut -> K clusters", color="#c0492f", transform=ax.get_yaxis_transform(), fontsize=12)
ax.set_title("Dendrogram: leaves=observations, height=merge dissimilarity")
ax.set_ylabel("dissimilarity")
save(fig, "dendrogram.png")

# linkage highlight
A = np.array([[0.0,0.0],[0.7,1.1],[1.1,-0.1],[1.4,0.7]])
B = np.array([[4.0,0.2],[4.5,1.4],[5.1,-0.2],[5.5,0.8]])
fig, axes = plt.subplots(1,3,figsize=(16,5))
titles = ["Single: min cross-pair", "Complete: max cross-pair", "Group average: all pairs"]
pairs_list = []
dists = np.array([np.linalg.norm(A[i]-B[j]) for i in range(len(A)) for j in range(len(B))])
pp = [(i,j) for i in range(len(A)) for j in range(len(B))]
single_pair = pp[int(np.argmin(dists))]
complete_pair = pp[int(np.argmax(dists))]
for k,ax in enumerate(axes):
    ax.scatter(A[:,0],A[:,1],c="#2f5f6b",s=60)
    ax.scatter(B[:,0],B[:,1],c="#c0492f",s=60)
    if k==0:
        i,j = single_pair
        ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],"k-",lw=2)
        ax.scatter([A[i,0],B[j,0]],[A[i,1],B[j,1]],c="black",s=120,zorder=5)
    elif k==1:
        i,j = complete_pair
        ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],"k-",lw=2)
        ax.scatter([A[i,0],B[j,0]],[A[i,1],B[j,1]],c="black",s=120,zorder=5)
    else:
        for (i,j) in pp:
            ax.plot([A[i,0],B[j,0]],[A[i,1],B[j,1]],color="gray",alpha=0.3,lw=0.8)
    ax.set_title(titles[k])
    ax.set_xlim(-0.5,6); ax.set_ylim(-0.8,2)
save(fig, "linkage.png")

# bridge example: three dendrograms
rng = np.random.default_rng(0)
g1 = rng.normal((-4.0,0.0),0.6,size=(8,2))
g2 = rng.normal((4.0,0.0),0.6,size=(8,2))
g3 = rng.normal((0.0,5.0),0.6,size=(8,2))
bridge = np.column_stack([np.linspace(-3.4,3.4,9), np.linspace(-0.4,0.4,9)])
Xb = np.vstack([g1,g2,g3,bridge])
from scipy.spatial.distance import pdist, squareform
D1 = pdist(Xb)
methods = ["single","complete","average"]
fig, axes = plt.subplots(1,3,figsize=(16,5))
for ax,m in zip(axes,methods):
    Zm = linkage(D1, method=m)
    dendrogram(Zm, ax=ax, no_labels=True, color_threshold=0, above_threshold_color="0.3")
    ax.set_title(m + " linkage")
    ax.set_ylabel("dissimilarity")
save(fig, "bridge.png")

# invariance table
fig, ax = plt.subplots(figsize=(16,5))
ax.axis("off")
rows = [["method","same partition after d -> d^3?"],
        ["single","True"],["complete","True"],["group average","False (can change)"]]
y = 0.8
for r in rows:
    ax.text(0.25, y, r[0], ha="center", fontsize=16, weight="bold" if r==rows[0] else "normal")
    ax.text(0.75, y, r[1], ha="center", fontsize=16)
    y -= 0.18
ax.set_title("Scale invariance under strictly increasing transform", fontsize=18)
save(fig, "invariance.png")

# macnaughton
fig, ax = plt.subplots(figsize=(16,5))
ax.axis("off")
steps = ["1. Start with one group G containing all observations.",
        "2. Pick the observation farthest on average from the rest -> seed H.",
        "3. Move i from G to H if avg dist(i,H) > avg dist(i,G).",
        "4. Repeat until no more moves. Result: nested partition."]
y=0.8
for s in steps:
    ax.text(0.5, y, s, ha="center", fontsize=15); y-=0.18
ax.set_title("Macnaughton-Smith divisive split", fontsize=18)
save(fig, "macnaughton.png")

# images intro: 3x3 grid
fig, axes = plt.subplots(3,3,figsize=(16,6))
for ax,im,s in zip(axes.ravel(),images,stems):
    ax.imshow(im); ax.set_title(s,fontsize=10); ax.axis("off")
save(fig, "images_intro.png")

# images features: mean CIELAB scatter (2D a,b) + dendrogram? Just show feature vector
fig, axes = plt.subplots(1,2,figsize=(16,6))
ax=axes[0]
lab_means=np.array([rgb2lab(im/255.0).reshape(-1,3).mean(axis=0) for im in images])
for i,s in enumerate(stems):
    c = {"flower":"#1f77b4","ocean":"#ff7f0e","tiger":"#2ca02c"}[series[i]]
    ax.scatter(lab_means[i,1], lab_means[i,2], c=c, s=80)
    ax.text(lab_means[i,1], lab_means[i,2]+2, s, fontsize=8, ha="center")
ax.set_xlabel("a*"); ax.set_ylabel("b*"); ax.set_title("Mean CIELAB per image")
ax=axes[1]
# show first image histogram vector
ax.bar(range(24), X_hist[0], color="#2f5f6b")
ax.set_title("Lab histogram feature (24 bins) - flower1")
ax.set_xlabel("bin"); ax.set_ylabel("share")
save(fig, "images_features.png")

# images ward: dendrogram + reordered images
fig = plt.figure(figsize=(16,6))
gs = fig.add_gridspec(2,1,height_ratios=[2.4,1])
ax0=fig.add_subplot(gs[0])
dendrogram(Z, labels=stems, ax=ax0, color_threshold=0, above_threshold_color="0.35")
ax0.set_ylabel("Ward merge cost")
ax0.axhline(0.5, color="#c0492f", ls="--", lw=1)
ax0.text(0.02,0.55,"cut for K=3", color="#c0492f", fontsize=9, transform=ax0.get_yaxis_transform())
ax1=fig.add_subplot(gs[1]); ax1.axis("off")
for j,i in enumerate(leaf_order):
    a=ax1.inset_axes([j/len(leaf_order),0.05,1/len(leaf_order),0.9])
    a.imshow(images[i]); a.axis("off")
    a.set_title(stems[i], fontsize=7)
save(fig, "images_ward.png")

# tumor
fig, ax = plt.subplots(figsize=(16,5))
ax.axis("off")
ax.text(0.5,0.8,"Tumour microarray: 64 samples x 6830 genes", ha="center", fontsize=18, weight="bold")
ax.text(0.5,0.6,"K-means with different K: not nested", ha="center", fontsize=15, color="#c0492f")
ax.text(0.5,0.4,"Hierarchical clustering: nested family", ha="center", fontsize=15, color="#2f5f6b")
ax.text(0.5,0.2,"Useful when number of groups is uncertain", ha="center", fontsize=14, style="italic")
save(fig, "tumor.png")

# summary
fig, ax = plt.subplots(figsize=(16,5))
ax.axis("off")
items = ["Agglomerative: N-1 merges (bottom-up)",
         "Divisive: repeated splits (top-down)",
         "Dendrogram: leaves, merges, heights, cuts",
         "Linkage: single (chains), complete (compact), average (compromise)",
         "Ward on images: recovers 3 series at K=3",
         "Hierarchical: nested family (K-means: not)"]
y=0.9
for it in items:
    ax.text(0.5,y,"• "+it, ha="center", fontsize=15); y-=0.13
ax.set_title("Summary", fontsize=20)
save(fig, "summary.png")

print("ALL DONE")
