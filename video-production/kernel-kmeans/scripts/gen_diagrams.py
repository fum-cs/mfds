import os, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_circles

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "public", "diagrams")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".png"):
        os.remove(os.path.join(OUT, f))

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=120)
    plt.close(fig)
    print("wrote", name)

def text_fig(title, lines, name, figsize=(10, 6)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")
    ax.set_title(title, fontsize=18, fontweight="bold")
    y = 0.9
    for ln in lines:
        ax.text(0.05, y, ln, fontsize=15, transform=ax.transAxes)
        y -= 0.12
    save(fig, name)

text_fig("Motivation: K-means fails",
  [r"$J=\sum_k\sum_{x_i\in C_k}\|x_i-\mu_k\|^2$",
   "Convex regions; fails on circles."], "motivation.png")

text_fig("Review of K-means",
  ["Init K centroids; assign; update; repeat.",
   "Objective: within-cluster SSE."], "kmeansreview.png")

text_fig("Central idea",
  [r"$\mu_k^\phi = \frac{1}{n_k}\sum_{x_i\in C_k}\phi(x_i)$",
   "Cluster in feature space; no explicit centroid."], "kernelidea.png")

text_fig("Distance derivation",
  [r"$d^2(x_j,C_k)=\|\phi(x_j)-\mu_k^\phi\|^2$",
   r"$=K(x_j,x_j)-\frac{2}{n_k}\sum K(x_j,x_i)$",
   r"$+\frac{1}{n_k^2}\sum_{a,b}K(x_a,x_b)$"], "derivation.png")

text_fig("Objective",
  [r"$J=\sum_k\sum_{x_j\in C_k} d^2(x_j,C_k)$",
   "Within-cluster compactness in feature space."], "objective.png")

text_fig("Algorithm",
  ["1. Choose K and kernel.",
   "2. Initialize assignments.",
   "3. Compute distances via kernel.",
   "4. Assign nearest; update.",
   "5. Repeat until stable."], "algorithm.png")

# experiment plot
X, y = make_circles(n_samples=400, factor=0.4, noise=0.08, random_state=0)
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit(X)
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].scatter(X[:,0], X[:,1], c=km.labels_, s=10, cmap="viridis")
ax[0].set_title("K-means on raw coordinates")
ax[0].set_aspect("equal"); ax[0].set_xticks([]); ax[0].set_yticks([])
ax[1].scatter(X[:,0], X[:,1], c=y, s=10, cmap="viridis")
ax[1].set_title("True rings")
ax[1].set_aspect("equal"); ax[1].set_xticks([]); ax[1].set_yticks([])
save(fig, "experiment.png")

text_fig("Practical considerations",
  ["Kernel and gamma selection.",
   "Initialization sensitivity.",
   "Memory O(n^2); cost."], "practical.png")

text_fig("Summary",
  ["Clustering in implicit feature space.",
   "Kernel evaluations replace transformations."], "summary.png")

print("ALL DIAGRAMS DONE")
