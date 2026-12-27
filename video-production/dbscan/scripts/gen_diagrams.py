import os, sys, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons, make_blobs
from sklearn.cluster import DBSCAN as SklearnDBSCAN, KMeans, OPTICS, HDBSCAN
from sklearn.neighbors import NearestNeighbors
from scipy.cluster.hierarchy import dendrogram

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "public", "diagrams")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".png"):
        os.remove(os.path.join(OUT, f))

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=110)
    plt.close(fig)
    print("wrote", name)

# 1. motivation: two moons K-means vs DBSCAN
X, y = make_moons(n_samples=400, noise=0.06, random_state=1)
from sklearn.preprocessing import StandardScaler
X = StandardScaler().fit_transform(X)
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(X)
db = SklearnDBSCAN(eps=0.3, min_samples=5).fit_predict(X)
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
for ax, labels, title in [(axes[0], km, "K-means, K = 2"), (axes[1], db, "DBSCAN, eps = 0.3, min_samples = 5")]:
    noise = labels == -1
    ax.scatter(X[~noise, 0], X[~noise, 1], c=labels[~noise], cmap="viridis", s=18)
    if noise.any():
        ax.scatter(X[noise, 0], X[noise, 1], c="crimson", marker="x", s=30)
    ax.set_title(title); ax.set_xticks([]); ax.set_yticks([])
fig.suptitle("Two moons: a straight cut cannot follow a crescent")
save(fig, "motivation.png")

# 2. neighborhood / point types
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
rng = np.random.default_rng(0)
core_pts = rng.normal((0, 0), 0.25, size=(9, 2))
# ensure a core center
center = np.array([[0.0, 0.0]])
Xn = np.vstack([center, core_pts])
eps = 0.6
min_samples = 5
# panel 1 core
ax = axes[0]
ax.scatter(Xn[:, 0], Xn[:, 1], c="#2f5f6b", s=60)
circle = plt.Circle((0, 0), eps, fill=False, ec="#b87a0a", lw=2)
ax.add_patch(circle)
ax.scatter([0], [0], c="#b87a0a", s=120, zorder=5)
ax.set_title(f"Core point: {len(Xn)} points in eps-ball >= {min_samples}")
ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2); ax.set_aspect("equal")
# panel 2 border
border_center = np.array([[2.0, 0.0]])
nbr = rng.normal((2.0, 0.0), 0.2, size=(2, 2))
Xb = np.vstack([border_center, nbr])
ax = axes[1]
ax.scatter(Xb[:, 0], Xb[:, 1], c="#c0492f", s=60)
circle = plt.Circle((2.0, 0.0), eps, fill=False, ec="#b87a0a", lw=2)
ax.add_patch(circle)
ax.scatter([2.0], [0.0], c="#b87a0a", s=120, zorder=5)
ax.set_title("Border point: fewer than min_samples, but in a core point's ball")
ax.set_xlim(0.8, 3.2); ax.set_ylim(-1.2, 1.2); ax.set_aspect("equal")
# panel 3 noise
ax = axes[2]
noise_pt = np.array([[5.0, 0.0]])
ax.scatter(noise_pt[:, 0], noise_pt[:, 1], c="crimson", marker="x", s=80)
circle = plt.Circle((5.0, 0.0), eps, fill=False, ec="#b87a0a", lw=2)
ax.add_patch(circle)
ax.set_title("Noise point: no core point reaches it")
ax.set_xlim(3.8, 6.2); ax.set_ylim(-1.2, 1.2); ax.set_aspect("equal")
save(fig, "neighborhood.png")

# 3. reachability definitions
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
# panel direct
ax = axes[0]
pts = np.array([[0,0],[0.7,0.1],[1.4,0.0]])
ax.scatter(pts[:,0], pts[:,1], c=["#2f5f6b","#2f5f6b","#c0492f"], s=80)
for i in range(2):
    ax.annotate("", xy=pts[i+1], xytext=pts[i], arrowprops=dict(arrowstyle="->", lw=2))
ax.add_patch(plt.Circle(pts[0], 0.85, fill=False, ec="#b87a0a", lw=1.5, ls="--"))
ax.set_title("Directly density-reachable")
ax.set_xlim(-0.5,2.0); ax.set_ylim(-0.8,0.8)
# panel chain
ax = axes[1]
pts = np.array([[0,0],[0.7,0.1],[1.4,0.0],[2.1,0.1]])
ax.scatter(pts[:,0], pts[:,1], c=["#2f5f6b","#2f5f6b","#2f5f6b","#c0492f"], s=80)
for i in range(3):
    ax.annotate("", xy=pts[i+1], xytext=pts[i], arrowprops=dict(arrowstyle="->", lw=2))
ax.set_title("Density-reachable (chain)")
ax.set_xlim(-0.5,2.7); ax.set_ylim(-0.8,0.8)
# panel connected
ax = axes[2]
o = np.array([[0,0]])
a = np.array([[0.9,0.6]])
b = np.array([[-0.9,0.6]])
ax.scatter(o[:,0], o[:,1], c="#b87a0a", s=120, label="o core")
ax.scatter(a[:,0], a[:,1], c="#2f5f6b", s=80, label="p")
ax.scatter(b[:,0], b[:,1], c="#c0492f", s=80, label="q")
ax.annotate("", xy=a[0], xytext=o[0], arrowprops=dict(arrowstyle="->", lw=2))
ax.annotate("", xy=b[0], xytext=o[0], arrowprops=dict(arrowstyle="->", lw=2))
ax.add_patch(plt.Circle(o[0], 1.1, fill=False, ec="#b87a0a", lw=1.5, ls="--"))
ax.set_title("Density-connected via o")
ax.set_xlim(-1.6,1.6); ax.set_ylim(-0.8,1.4)
save(fig, "reachability.png")

# 4. algorithm pseudocode
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
lines = [
 "DBSCAN(X, eps, min_samples):",
 "  compute N_eps(p) for every point p",
 "  label all points UNVISITED",
 "  for each unvisited point p:",
 "      if |N_eps(p)| < min_samples: mark p as NOISE (may be reclaimed)",
 "      else: new cluster C; seeds = N_eps(p)",
 "          while seeds not empty:",
 "              q = pop(seeds)",
 "              if q is NOISE: mark q as C   (border point)",
 "              if q is UNVISITED:",
 "                  mark q as C",
 "                  if q is core: seeds += N_eps(q)   (only core expands)",
 "  return labels",
]
for i, line in enumerate(lines):
    ax.text(0.05, 0.92 - i*0.07, line, family="monospace", fontsize=18, color="#14171a")
ax.text(0.5, 0.05, "A cluster is one connected component of the 'neighbour of a core point' graph.",
        ha="center", fontsize=14, style="italic")
save(fig, "algorithm.png")

# 5. parameters: k-distance + eps effect
Xm, ym = make_moons(n_samples=400, noise=0.06, random_state=1)
from sklearn.preprocessing import StandardScaler
Xm = StandardScaler().fit_transform(Xm)
k = 5
kd = np.sort(NearestNeighbors(n_neighbors=k).fit(Xm).kneighbors(Xm)[0][:, -1])
fig, axes = plt.subplots(2, 2, figsize=(16, 9))
ax = axes[0,0]
ax.plot(kd, marker=".", markersize=3, linewidth=0.8)
ax.axhline(0.3, color="crimson", ls="--", label="eps = 0.3")
ax.set_title("k-distance plot (k = min_samples)")
ax.set_xlabel("points sorted"); ax.set_ylabel("k-distance"); ax.legend()
for ax, eps, title in [(axes[0,1], 0.15, "eps too small: fragmentation"),
                       (axes[1,0], 0.3, "eps near knee: two crescents"),
                       (axes[1,1], 0.7, "eps too large: clusters merge")]:
    lab = SklearnDBSCAN(eps=eps, min_samples=k).fit_predict(Xm)
    noise = lab == -1
    ax.scatter(Xm[~noise,0], Xm[~noise,1], c=lab[~noise], cmap="viridis", s=16)
    if noise.any():
        ax.scatter(Xm[noise,0], Xm[noise,1], c="crimson", marker="x", s=24)
    ax.set_title(f"{title} (eps={eps})"); ax.set_xticks([]); ax.set_yticks([])
save(fig, "parameters.png")

# 6. variable density
Xv, _ = make_blobs(n_samples=[500,150,50], centers=[[-2.0,0.0],[0.5,0.0],[3.0,0.0]],
                   cluster_std=[0.15,0.7,1.8], random_state=11)
fig, axes = plt.subplots(1, 2, figsize=(16, 6), sharey=True)
for ax, eps in zip(axes, [0.12, 0.8]):
    lab = SklearnDBSCAN(eps=eps, min_samples=5).fit_predict(Xv)
    noise = lab == -1
    ax.scatter(Xv[~noise,0], Xv[~noise,1], c=lab[~noise], cmap="viridis", s=16)
    if noise.any():
        ax.scatter(Xv[noise,0], Xv[noise,1], c="crimson", marker="x", s=24)
    ncl = len([c for c in set(lab) if c != -1])
    ax.set_title(f"eps = {eps}: {ncl} cluster(s), {int((lab==-1).sum())} noise")
    ax.set_xticks([]); ax.set_yticks([])
save(fig, "variable_density.png")

# 7. OPTICS reachability
Xo, _ = make_blobs(n_samples=[300,120,60], centers=[[-2.5,0.0],[0.5,0.0],[3.5,0.0]],
                   cluster_std=[0.18,0.7,1.6], random_state=7)
opt = OPTICS(min_samples=8, xi=0.05, min_cluster_size=0.05)
opt.fit(Xo)
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
ax = axes[0]
noise = opt.labels_ == -1
ax.scatter(Xo[~noise,0], Xo[~noise,1], c=opt.labels_[~noise], cmap="viridis", s=16)
if noise.any():
    ax.scatter(Xo[noise,0], Xo[noise,1], c="crimson", marker="x", s=24)
ax.set_title("OPTICS clustering"); ax.set_xticks([]); ax.set_yticks([])
ax = axes[1]
reach = opt.reachability_[opt.ordering_]
ax.plot(reach, color="#2f5f6b", lw=1.2)
ax.fill_between(range(len(reach)), reach, color="#2f5f6b", alpha=0.2)
ax.set_title("Reachability plot: valleys mark clusters")
ax.set_xlabel("point order"); ax.set_ylabel("reachability distance")
save(fig, "optics.png")

# 8. HDBSCAN hierarchy
Xh, _ = make_blobs(n_samples=[300,120,60], centers=[[-2.5,0.0],[0.5,0.0],[3.5,0.0]],
                   cluster_std=[0.18,0.7,1.6], random_state=7)
hd = HDBSCAN(min_cluster_size=15, min_samples=8).fit(Xh)
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
ax = axes[0]
noise = hd.labels_ == -1
ax.scatter(Xh[~noise,0], Xh[~noise,1], c=hd.labels_[~noise], cmap="viridis", s=16)
if noise.any():
    ax.scatter(Xh[noise,0], Xh[noise,1], c="crimson", marker="x", s=24)
ax.set_title("HDBSCAN clustering"); ax.set_xticks([]); ax.set_yticks([])
ax = axes[1]
Z = hd._single_linkage_tree_
names = Z.dtype.names
Zm = np.column_stack([Z[names[0]], Z[names[1]], Z[names[2]], Z[names[3]]]).astype(float)
dendrogram(Zm, ax=ax, no_labels=True, color_threshold=0.3, above_threshold_color="0.4",
           truncate_mode="lastp", p=40)
ax.set_title("Single-linkage hierarchy used by HDBSCAN")
ax.set_ylabel("distance (density scale)")
save(fig, "hdbscan.png")

# 9. summary table
fig, ax = plt.subplots(figsize=(16, 6))
ax.axis("off")
rows = [
 ("DBSCAN", "Density connectivity", "Finds dense clusters; labels noise"),
 ("OPTICS", "Ordering + reachability", "Shows structure across density levels"),
 ("HDBSCAN", "Hierarchical density clustering", "Uses cluster stability across scales"),
]
ax.text(0.5, 0.9, "Density-based clustering: summary", ha="center", fontsize=22, weight="bold")
y = 0.75
ax.text(0.15, y, "Method", fontsize=16, weight="bold")
ax.text(0.45, y, "Main idea", fontsize=16, weight="bold")
ax.text(0.78, y, "Important characteristic", fontsize=16, weight="bold")
for i,(a,b,c) in enumerate(rows):
    yy = 0.62 - i*0.18
    ax.text(0.15, yy, a, fontsize=16)
    ax.text(0.45, yy, b, fontsize=14)
    ax.text(0.78, yy, c, fontsize=14)
ax.text(0.5, 0.12, "DBSCAN works when one global density threshold is reasonable; "
                    "OPTICS and HDBSCAN help explore varying density.", ha="center", fontsize=13, style="italic")
save(fig, "summary.png")
