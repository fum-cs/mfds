import os, sys, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.neighbors import kneighbors_graph
from scipy.sparse import csr_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh
from scipy.spatial.distance import cdist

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

# helpers from notebook
def rings(n_per_ring=150, radii=(1.0, 2.8, 5.0), noise=0.25, seed=0):
    g = np.random.default_rng(seed)
    pts, truth = [], []
    for j, r in enumerate(radii):
        theta = g.uniform(0.0, 2 * np.pi, n_per_ring)
        ring = np.column_stack([r * np.cos(theta), r * np.sin(theta)])
        pts.append(ring + g.normal(0.0, noise, size=ring.shape))
        truth.append(np.full(n_per_ring, j))
    return np.vstack(pts), np.concatenate(truth)

def rbf_graph(X, c):
    X = np.asarray(X, float)
    D2 = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)
    W = np.exp(-D2 / c)
    np.fill_diagonal(W, 0.0)
    return csr_matrix(W)

def knn_graph(X, k, c, weighted=True):
    A = kneighbors_graph(X, n_neighbors=k, mode="distance", include_self=False)
    A = A.maximum(A.T).tocoo()
    vals = np.exp(-(A.data ** 2) / c) if weighted else np.ones_like(A.data)
    W = csr_matrix((vals, (A.row, A.col)), shape=A.shape)
    W.eliminate_zeros()
    return W

def laplacian(W, normalized=True):
    d = np.asarray(W.sum(axis=1)).ravel()
    if not normalized:
        return (diags(d) - W).tocsr(), d
    s = 1.0 / np.sqrt(d)
    return (diags(np.ones_like(d)) - diags(s) @ W @ diags(s)).tocsr(), d

def eigen_embedding(W, m, normalized=True):
    L, d = laplacian(W, normalized=normalized)
    if L.shape[0] <= 2000:
        vals, vecs = np.linalg.eigh(L.toarray())
    else:
        vals, vecs = eigsh(L.tocsc(), k=m + 2, sigma=-1e-5, which="LM")
        order = np.argsort(vals)
        vals, vecs = vals[order], vecs[:, order]
    return vals, vecs, d

def spectral(W, n_clusters, normalized=True, m=None, row_normalize=True, seed=0):
    m = n_clusters if m is None else m
    vals, vecs, d = eigen_embedding(W, m, normalized=normalized)
    Z = vecs[:, 1:m + 1]
    if row_normalize:
        Z = Z / np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-12)
    return KMeans(n_clusters=n_clusters, n_init=20, random_state=seed).fit_predict(Z), Z, vals

# 1. motivation: three rings truth vs K-means
X, truth = rings()
km = KMeans(n_clusters=3, n_init=20, random_state=0).fit(X)
ari_km = adjusted_rand_score(truth, km.labels_)
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].scatter(X[:, 0], X[:, 1], c=truth, s=10, cmap="viridis")
ax[0].set_title("three rings (truth)")
ax[1].scatter(X[:, 0], X[:, 1], c=km.labels_, s=10, cmap="viridis")
ax[1].set_title(f"K-means on coordinates (ARI = {ari_km:.2f})")
for a in ax:
    a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([])
save(fig, "motivation.png")

# 2. graph: kNN graph on a subset of rings
idx = np.arange(0, 120, 3)
Xs = X[idx]
k_nn = 10
nn = kneighbors_graph(X, n_neighbors=k_nn, mode="distance", include_self=False)
c0 = np.median(nn.data ** 2)
W = knn_graph(Xs, k_nn, c0)
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].scatter(Xs[:, 0], Xs[:, 1], s=18, c="#2f5f6b")
ax[0].set_title("points")
ax[0].set_aspect("equal"); ax[0].set_xticks([]); ax[0].set_yticks([])
# draw edges
Wd = W.toarray()
for i in range(len(Xs)):
    for j in range(i + 1, len(Xs)):
        if Wd[i, j] > 0:
            ax[1].plot([Xs[i, 0], Xs[j, 0]], [Xs[i, 1], Xs[j, 1]], color="#b87a0a", alpha=0.4, lw=0.8)
ax[1].scatter(Xs[:, 0], Xs[:, 1], s=18, c="#2f5f6b")
ax[1].set_title(f"symmetric kNN graph (k={k_nn})")
ax[1].set_aspect("equal"); ax[1].set_xticks([]); ax[1].set_yticks([])
save(fig, "graph.png")

# 3. laplacian: small graph + matrices
# small 4-node weighted graph
A = np.array([[0, 0.8, 0.2, 0],
              [0.8, 0, 0.5, 0],
              [0.2, 0.5, 0, 0.9],
              [0, 0, 0.9, 0]])
Wsm = csr_matrix(A)
Lsm, dsm = laplacian(Wsm, normalized=False)
fig = plt.figure(figsize=(10, 4.5))
gs = fig.add_gridspec(1, 4)
ax0 = fig.add_subplot(gs[0, 0])
# draw graph
pos = [(0, 1), (1, 1), (0, 0), (1, 0)]
for i in range(4):
    for j in range(i + 1, 4):
        if A[i, j] > 0:
            ax0.plot([pos[i][0], pos[j][0]], [pos[i][1], pos[j][1]], lw=2 * A[i, j] + 0.5, color="#2f5f6b")
for i in range(4):
    ax0.scatter(pos[i][0], pos[i][1], s=200, c="#c0492f", zorder=5)
    ax0.text(pos[i][0], pos[i][1], str(i), color="white", ha="center", va="center", fontsize=10, fontweight="bold")
ax0.set_title("small graph")
ax0.set_xticks([]); ax0.set_yticks([]); ax0.set_aspect("equal")
for ai, (M, title) in enumerate([(A, "W"), (np.diag(dsm), "G"), (Lsm.toarray(), "L=G-W")]):
    ax = fig.add_subplot(gs[0, ai + 1])
    im = ax.imshow(M, cmap="viridis", aspect="auto")
    ax.set_title(title)
    ax.set_xticks(range(4)); ax.set_yticks(range(4))
    for i in range(4):
        for j in range(4):
            ax.text(j, i, f"{M[i,j]:.1f}", ha="center", va="center", color="white", fontsize=8)
fig.suptitle("Adjacency, degree and Laplacian matrices")
save(fig, "laplacian.png")

# 4. eigenvectors: three disconnected blobs
def blobs(centers, n=4, sd=0.25, seed=1):
    g = np.random.default_rng(seed)
    pts, lab = [], []
    for j, cen in enumerate(centers):
        pts.append(g.normal(cen, sd, size=(n, 2)))
        lab.append(np.full(n, j))
    return np.vstack(pts), np.concatenate(lab)
Xb, truth_b = blobs(((0.0, 0.0), (6.0, 0.0), (0.0, 6.0)), n=12)
cb = np.median(kneighbors_graph(Xb, 5, mode="distance", include_self=False).data ** 2)
Wb = knn_graph(Xb, 5, cb, weighted=False)
vals_b, vecs_b, _ = eigen_embedding(Wb, 3, normalized=False)
n_b = connected_components(Wb, directed=False)[0]
labels_b = KMeans(n_clusters=3, n_init=20, random_state=0).fit_predict(vecs_b[:, :3])
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].scatter(Xb[:, 0], Xb[:, 1], c=truth_b, s=25, cmap="viridis")
ax[0].set_title(f"three disconnected blobs ({n_b} components)")
ax[1].scatter(vecs_b[:, 0], vecs_b[:, 1], c=truth_b, s=25, cmap="viridis")
ax[1].set_title("null embedding (ARI=1.00)")
for a in ax:
    a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([])
fig.suptitle(f"zero eigenvalues: {np.round(vals_b[:4], 3)}")
save(fig, "eigenvectors.png")

# 5. cuts: mincut vs Ncut on small graph with outlier
Xc, _ = blobs(((0.0, 0.0), (1.6, 0.0), (0.8, 1.5)), n=3, sd=0.10, seed=7)
Xs2 = np.vstack([Xc, [[4.5, 3.2]]])
cs = np.median(kneighbors_graph(Xs2, 5, mode="distance", include_self=False).data ** 2)
Ws = rbf_graph(Xs2, cs).toarray()
ds = Ws.sum(axis=1)
n = len(Xs2)
best_cut = best_ncut = None
for code in range(2 ** (n - 1) - 1):
    mask = np.array([True] + [bool((code >> i) & 1) for i in range(n - 1)])
    cut = Ws[np.ix_(mask, ~mask)].sum()
    val = cut / ds[mask].sum() + cut / ds[~mask].sum()
    if best_cut is None or cut < best_cut[0]:
        best_cut = (cut, mask)
    if best_ncut is None or val < best_ncut[0]:
        best_ncut = (val, mask)
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
for a, (name, (obj, mask)) in zip(ax, (("mincut", best_cut), ("Ncut", best_ncut))):
    a.scatter(Xs2[mask, 0], Xs2[mask, 1], s=45, c="#2b6cb0", label="A")
    a.scatter(Xs2[~mask, 0], Xs2[~mask, 1], s=45, c="#c0492f", label="B")
    a.set_title(f"{name} optimum ({mask.sum()} vs {(~mask).sum()})")
    a.set_aspect("equal"); a.legend(loc="upper left", fontsize=8)
save(fig, "cuts.png")

# 6. relaxation: two moons relaxed indicator + sweep
Xm, truth_m = make_moons(n_samples=400, noise=0.10, random_state=1)
cm = np.median(kneighbors_graph(Xm, 10, mode="distance", include_self=False).data ** 2)
Wm = knn_graph(Xm, 10, cm)
vals_m, vecs_m, dm = eigen_embedding(Wm, 2, normalized=True)
f_relaxed = vecs_m[:, 1] / np.sqrt(dm)
Wmd = Wm.toarray()
dm_sum = Wmd.sum(axis=1)
def ncut_of(mask):
    cut = Wmd[np.ix_(mask, ~mask)].sum()
    return cut / dm_sum[mask].sum() + cut / dm_sum[~mask].sum()
order = np.argsort(f_relaxed)
sweep = np.array([ncut_of(np.isin(np.arange(len(Xm)), order[:t])) for t in range(1, len(Xm))])
t_best = sweep.argmin() + 1
fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
ax[0].scatter(Xm[:, 0], Xm[:, 1], c=truth_m, s=10, cmap="coolwarm")
ax[0].set_title("two moons (truth)")
ax[1].scatter(np.arange(len(Xm)), f_relaxed, c=truth_m, s=8, cmap="coolwarm")
ax[1].axhline(0.0, color="k", lw=0.8, ls=":")
ax[1].set_title("relaxed indicator f")
ax[2].plot(np.arange(1, len(sweep) + 1), sweep, lw=0.9)
ax[2].plot([t_best], [sweep.min()], "r*", ms=10)
ax[2].set_title("Ncut of every prefix")
for a in ax:
    a.set_xticks([]) if a is not ax[2] else None
save(fig, "relaxation.png")

# 7. algorithm: pipeline text
fig, ax = plt.subplots(figsize=(12, 5))
ax.axis("off")
steps = [
    "1. Build weighted similarity graph (W)",
    "2. Degree matrix G",
    "3. Symmetric normalized Laplacian L_sym",
    "4. Eigenvectors for smallest eigenvalues",
    "5. Form matrix Y",
    "6. Normalize each row of Y to unit length",
    "7. K-means on rows",
    "8. Assign labels to original observations",
]
for i, s in enumerate(steps):
    ax.text(0.05, 0.9 - i * 0.11, s, fontsize=16, transform=ax.transAxes,
            bbox=dict(boxstyle="round", fc="#ffffff", ec="#2f5f6b"))
ax.set_title("Ng-Jordan-Weiss spectral clustering", fontsize=18)
save(fig, "algorithm.png")

# 8. rings: eigenvectors, spectrum, embedding
X, truth = rings()
k_nn = 10
nn = kneighbors_graph(X, n_neighbors=k_nn, mode="distance", include_self=False)
c0 = np.median(nn.data ** 2)
W = knn_graph(X, k_nn, c0)
vals_fig, vecs_fig, _ = eigen_embedding(W, 15, normalized=True)
Z_fig = vecs_fig[:, 1:3]
lab_m2, _, _ = spectral(W, 3, normalized=True, m=2)
lab_m3, _, _ = spectral(W, 3, normalized=True, m=3)
ari2 = adjusted_rand_score(truth, lab_m2)
ari3 = adjusted_rand_score(truth, lab_m3)
fig, ax = plt.subplots(1, 4, figsize=(13, 3.5))
ax[0].scatter(np.arange(len(X)), vecs_fig[:, 1], c=truth, s=5, cmap="viridis")
ax[0].set_title("2nd eigenvector")
ax[1].scatter(np.arange(len(X)), vecs_fig[:, 2], c=truth, s=5, cmap="viridis")
ax[1].set_title("3rd eigenvector")
ax[2].semilogy(np.arange(2, 16), vals_fig[1:15], "o-")
ax[2].set_title("eigenvalues 2-15")
ax[3].scatter(Z_fig[:, 0], Z_fig[:, 1], c=truth, s=6, cmap="viridis")
ax[3].set_title(f"embedding (m=3 ARI={ari3:.2f})")
for a in ax[:2]:
    a.set_xticks([]); a.set_yticks([])
ax[3].set_xticks([]); ax[3].set_yticks([])
save(fig, "rings.png")

# 9. sensitivity: k sweep + c sweep
ks = [3, 5, 8, 10, 15, 30, 60, 120, 200, 300, 449]
rows = []
for k in ks:
    Wk = knn_graph(X, k, c0)
    lab_k, _, _ = spectral(Wk, 3, normalized=True)
    nk = connected_components(Wk, directed=False)[0]
    rows.append((k, adjusted_rand_score(truth, lab_k), nk))
factors = [0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 20.0]
cs_list = []
for fac in factors:
    Wc = knn_graph(X, 10, fac * c0)
    lab_c, _, _ = spectral(Wc, 3, normalized=True)
    cs_list.append(adjusted_rand_score(truth, lab_c))
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot([r[0] for r in rows], [r[1] for r in rows], "o-")
ax[0].set_xscale("log")
ax[0].set_xlabel("k (neighbours)"); ax[0].set_ylabel("ARI")
ax[0].set_title("sensitivity to k")
ax[1].semilogx(factors, cs_list, "s-")
ax[1].set_xlabel("c / c0"); ax[1].set_ylabel("ARI")
ax[1].set_title("sensitivity to kernel scale (k=10)")
save(fig, "sensitivity.png")

# 10. image segmentation
from skimage import data
img = data.immunohistochemistry().astype(float)[::5, ::5]
Hpx, Wpx = img.shape[:2]
yy, xx = np.mgrid[0:Hpx, 0:Wpx]
F = np.column_stack([0.5 * xx.ravel() / Wpx, 0.5 * yy.ravel() / Hpx, 2.0 * img.reshape(-1, 3) / 255.0])
ci = np.median(kneighbors_graph(F, 15, mode="distance", include_self=False).data ** 2)
Wi = knn_graph(F, 15, ci)
labels_img, Zi, vals_img = spectral(Wi, 3, normalized=True)
labels_kmf = KMeans(n_clusters=3, n_init=20, random_state=0).fit_predict(F)
fig, ax = plt.subplots(1, 3, figsize=(11, 4))
ax[0].imshow(img.astype(int)); ax[0].set_title("tissue micrograph")
ax[1].imshow(labels_kmf.reshape(Hpx, Wpx), cmap="viridis"); ax[1].set_title("K-means on (x,y,colour)")
ax[2].imshow(labels_img.reshape(Hpx, Wpx), cmap="viridis"); ax[2].set_title("spectral, K=3")
for a in ax:
    a.set_xticks([]); a.set_yticks([])
save(fig, "image.png")

# 11. summary: pipeline flow
fig, ax = plt.subplots(figsize=(12, 3.5))
ax.axis("off")
boxes = ["Data", "Similarity\nGraph", "Graph\nLaplacian", "Eigenvectors", "Embedding", "K-means"]
for i, b in enumerate(boxes):
    x = 0.05 + i * 0.16
    ax.text(x, 0.5, b, ha="center", va="center", fontsize=14, transform=ax.transAxes,
            bbox=dict(boxstyle="round", fc="#ffffff", ec="#2f5f6b"))
    if i < len(boxes) - 1:
        ax.annotate("", xy=(x + 0.13, 0.5), xytext=(x + 0.03, 0.5), xycoords="axes fraction",
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#2f5f6b"))
ax.set_title("Spectral clustering pipeline", fontsize=16)
save(fig, "summary.png")

print("ALL DIAGRAMS DONE")
