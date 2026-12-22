"""Course LVQ helpers (MFDS lesson, Learning-Vector-Quantization.ipynb).

`lvq1_course` is a faithful copy of the course `lvq1` function.
The instrumented copy records read-only snapshots and steps.
prepare_data.py asserts equality with np.allclose before writing any JSON.
"""
from __future__ import annotations
import numpy as np


def lvq1_course(X, y, protos, pclass, epochs=150, eps0=0.1, seed=0):
    """Exact copy of the course `lvq1` function (LVQ1 online update)."""
    m, c = protos.copy(), pclass.copy()
    rng = np.random.default_rng(seed)
    errors = []

    for epoch in range(epochs):
        eps = eps0 / (1.0 + epoch)
        for i in rng.permutation(len(X)):
            x = X[i]
            j = ((m - x) ** 2).sum(axis=1).argmin()
            if c[j] == y[i]:
                m[j] += eps * (x - m[j])
            else:
                m[j] -= eps * (x - m[j])
        errors.append((predict(X, m, c) != y).mean())

    return m, c, errors


def lvq1_instrumented(
    X, y, protos, pclass, epochs=150, eps0=0.1, seed=0,
    snapshot_every=None, snapshot_epochs=None, capture_t=None,
):
    """Same algorithm as lvq1_course, with read-only recording hooks."""
    m, c = protos.copy(), pclass.copy()
    rng = np.random.default_rng(seed)
    errors = []
    snaps = []
    steps = []
    capture_t = set(capture_t or [])
    snapshot_epochs = set(snapshot_epochs or [])
    t = 0
    total = epochs * len(X)

    if snapshot_every:
        snaps.append({"t": 0, "epoch": 0, "eps": float(eps0), "M": m.copy()})

    for epoch in range(epochs):
        eps = eps0 / (1.0 + epoch)
        for i in rng.permutation(len(X)):
            before = m.copy() if t in capture_t else None
            x = X[i]
            j = ((m - x) ** 2).sum(axis=1).argmin()
            if before is not None:
                steps.append({
                    "t": t, "epoch": epoch + 1, "x": x.copy(), "j": int(j),
                    "eps": float(eps), "label": int(y[i]), "proto_class": int(c[j]),
                    "M_before": m.copy(), "M_after": None,
                })
            if c[j] == y[i]:
                m[j] += eps * (x - m[j])
            else:
                m[j] -= eps * (x - m[j])
            if before is not None:
                steps[-1]["M_after"] = m.copy()
            t += 1
            if snapshot_every and t % snapshot_every == 0:
                snaps.append({"t": t, "epoch": epoch + 1, "eps": float(eps), "M": m.copy()})
        errors.append((predict(X, m, c) != y).mean())
        if snapshot_epochs and epoch in snapshot_epochs:
            snaps.append({"t": t, "epoch": epoch + 1, "eps": float(eps), "M": m.copy()})

    return m, c, errors, snaps, steps, t


def predict(X, protos, pclass):
    """Nearest-prototype classifier."""
    d = ((X[:, None, :] - protos[None, :, :]) ** 2).sum(axis=2)
    return pclass[d.argmin(axis=1)]


def kmeans_prototypes(X, y, R=5, seed=0):
    """R centres per class via KMeans (ESL 13.2.1)."""
    from sklearn.cluster import KMeans
    protos, pclass = [], []
    for k in np.unique(y):
        km = KMeans(n_clusters=R, n_init=10, random_state=seed).fit(X[y == k])
        protos.append(km.cluster_centers_)
        pclass.append(np.full(R, k))
    return np.vstack(protos), np.concatenate(pclass)


def nearest_class_mean_prototypes(X, y):
    """One arithmetic-mean prototype per class (NCM)."""
    classes = np.unique(y)
    means = np.vstack([X[y == k].mean(axis=0) for k in classes])
    return means, classes


def make_mixture(n_per_class=100, n_means=10, seed=0):
    """ESL 2.3.3 simulation, extended to three classes."""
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
    """Standardise with training-set statistics only."""
    mu, sd = X_train.mean(axis=0), X_train.std(axis=0)
    return [(Z - mu) / sd for Z in (X_train, *others)]


def random_prototypes(X, y, R=5, seed=0):
    """Sample R training points per class as prototypes."""
    rng = np.random.default_rng(seed)
    protos, pclass = [], []
    for k in np.unique(y):
        idx = rng.choice(np.flatnonzero(y == k), size=R, replace=False)
        protos.append(X[idx])
        pclass.append(np.full(R, k))
    return np.vstack(protos), np.concatenate(pclass)


def median_gap_to_enemy(protos, pclass):
    """Median distance from each prototype to nearest other-class prototype."""
    d = np.sqrt(((protos[:, None, :] - protos[None, :, :]) ** 2).sum(axis=2))
    d[pclass[:, None] == pclass[None, :]] = np.inf
    return np.median(d.min(axis=1))
