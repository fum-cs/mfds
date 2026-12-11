"""Make the static comparison figure for the LVQ page.

The figure repeats the 3-class simulation of Learning-Vector-Quantization.ipynb
and draws the decision regions of the K-means-per-class prototypes before and
after LVQ1.  Run from the repository root:

    python tools/make_lvq_vs_kmeans_figure.py

Output: notebooks/high-dimensional-spaces/img/lvq-vs-kmeans.png
"""

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

COLORS = np.array(["tab:blue", "tab:orange", "tab:green"])


def make_mixture(n_per_class=100, n_means=10, seed=0):
    """ESL section 2.3.3 simulation, extended to three classes (Figure 13.1)."""
    rng = np.random.default_rng(seed)
    centres = np.array([[1.5, 0.0], [0.0, 1.5], [1.5, 1.5]])
    X, y = [], []
    for k in range(3):
        means = centres[k] + rng.normal(scale=0.5, size=(n_means, 2))
        pick = rng.integers(0, n_means, size=n_per_class)
        noise = rng.normal(scale=np.sqrt(1 / 5), size=(n_per_class, 2))
        X.append(means[pick] + noise)
        y.append(np.full(n_per_class, k))
    return np.vstack(X), np.concatenate(y)


def standardize(X_train, *others):
    mu, sd = X_train.mean(axis=0), X_train.std(axis=0)
    return [(Z - mu) / sd for Z in (X_train, *others)]


def kmeans_prototypes(X, y, R=5, seed=0):
    protos, pclass = [], []
    for k in np.unique(y):
        km = KMeans(n_clusters=R, n_init=10, random_state=seed).fit(X[y == k])
        protos.append(km.cluster_centers_)
        pclass.append(np.full(R, k))
    return np.vstack(protos), np.concatenate(pclass)


def predict(X, protos, pclass):
    d = ((X[:, None, :] - protos[None, :, :]) ** 2).sum(axis=2)
    return pclass[d.argmin(axis=1)]


def plot_regions(ax, protos, pclass, X, y, title):
    pad = 0.4
    xs = np.linspace(X[:, 0].min() - pad, X[:, 0].max() + pad, 300)
    ys = np.linspace(X[:, 1].min() - pad, X[:, 1].max() + pad, 300)
    xx, yy = np.meshgrid(xs, ys)
    zz = predict(np.c_[xx.ravel(), yy.ravel()], protos, pclass).reshape(xx.shape)
    ax.contourf(xx, yy, zz, levels=[-0.5, 0.5, 1.5, 2.5], colors=COLORS, alpha=0.15)
    ax.scatter(X[:, 0], X[:, 1], c=COLORS[y], s=10, alpha=0.6)
    ax.scatter(protos[:, 0], protos[:, 1], c=COLORS[pclass], marker="*",
               s=230, edgecolor="black", linewidth=0.7)
    ax.set_title(title)


def lvq1(X, y, protos, pclass, epochs=150, eps0=0.1, seed=0):
    m, c = protos.copy(), pclass.copy()
    rng = np.random.default_rng(seed)
    for epoch in range(epochs):
        eps = eps0 / (1.0 + epoch)
        for i in rng.permutation(len(X)):
            x = X[i]
            j = ((m - x) ** 2).sum(axis=1).argmin()
            if c[j] == y[i]:
                m[j] += eps * (x - m[j])
            else:
                m[j] -= eps * (x - m[j])
    return m, c


def main():
    X_train, y_train = make_mixture(seed=0)
    X_test, y_test = make_mixture(seed=1)
    X_train, X_test = standardize(X_train, X_test)

    protos_km, class_km = kmeans_prototypes(X_train, y_train, R=5)
    protos_lvq, class_lvq = lvq1(X_train, y_train, protos_km, class_km)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), dpi=150)
    plot_regions(axes[0], protos_km, class_km, X_train, y_train,
                 "K-means per class: prototypes on the boundary")
    plot_regions(axes[1], protos_lvq, class_lvq, X_train, y_train,
                 "after LVQ1: prototypes pulled into their regions")
    for ax in axes:
        ax.set_xlabel("feature 1")
        ax.set_ylabel("feature 2")
    plt.tight_layout()

    out = "notebooks/high-dimensional-spaces/img/lvq-vs-kmeans.png"
    fig.savefig(out, bbox_inches="tight")
    print("wrote", out)


if __name__ == "__main__":
    main()
