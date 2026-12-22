"""Course SOM helpers (updated MFDS lesson, Self-Organizing-Maps.ipynb).

`som_course` and `som_gaussian_course` are faithful copies of the two course
functions. The instrumented copies record read-only snapshots and steps with
the same RNG calls and updates; prepare_data.py asserts equality with
np.allclose before writing any JSON.
"""
from __future__ import annotations
import numpy as np


def som_course(X, M, epochs=40, R0=2.0, seed=0, node=None, snapshots=None):
    """Exact copy of the course `som` function (hard-radius online SOM)."""
    rng = np.random.default_rng(seed)
    M = M.copy()
    total = epochs * len(X)
    t = 0
    for epoch in range(epochs):
        for _ in range(len(X)):
            x = X[rng.integers(len(X))]
            j = int(np.argmin(((M - x) ** 2).sum(axis=1)))
            eps = 1.0 - t / total
            r = R0 * (1.0 - t / (total - 1))
            neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2
            M[neighbours] += eps * (x - M[neighbours])
            t += 1
        if snapshots is not None:
            snapshots[epoch] = M.copy()
    return M


def som_instrumented(
    X, M, epochs=40, R0=2.0, seed=0, node=None,
    snapshot_every=None, snapshot_epochs=None, capture_t=None,
):
    """Same algorithm as som_course, with read-only recording hooks."""
    rng = np.random.default_rng(seed)
    M = M.copy()
    total = epochs * len(X)
    t = 0
    snaps = []
    steps = []
    capture_t = set(capture_t or [])
    snapshot_epochs = set(snapshot_epochs or [])
    if snapshot_every:
        snaps.append({"t": 0, "epoch": 0, "eps": 1.0, "r": float(R0), "M": M.copy()})
    for epoch in range(epochs):
        for _ in range(len(X)):
            before = M.copy() if t in capture_t else None
            x = X[rng.integers(len(X))]
            j = int(np.argmin(((M - x) ** 2).sum(axis=1)))
            eps = 1.0 - t / total
            r = R0 * (1.0 - t / (total - 1))
            neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2
            if before is not None:
                steps.append({
                    "t": t, "epoch": epoch + 1, "x": x.copy(), "j": j,
                    "neighbours": np.flatnonzero(neighbours).tolist(),
                    "eps": float(eps), "r": float(r),
                    "M_before": before, "M_after": M.copy(),
                })
            M[neighbours] += eps * (x - M[neighbours])
            t += 1
            if snapshot_every and t % snapshot_every == 0:
                snaps.append({
                    "t": t, "epoch": epoch + 1, "eps": float(eps),
                    "r": float(r), "M": M.copy(),
                })
        if snapshot_epochs and epoch in snapshot_epochs:
            snaps.append({
                "t": t, "epoch": epoch + 1, "eps": float(eps),
                "r": float(r), "M": M.copy(),
            })
    return M, snaps, steps, t


def som_gaussian_course(
    X, M, node, epochs=35,
    alpha0=0.35, alpha1=0.04,
    sigma0=2.5, sigma1=0.35,
    seed=0, snapshots=None,
):
    """Exact copy of the course `som_gaussian` function (Gaussian neighbourhood)."""
    rng = np.random.default_rng(seed)
    M = M.copy()
    total = epochs * len(X)
    t = 0
    for epoch in range(epochs):
        for _ in range(len(X)):
            x = X[rng.integers(len(X))]
            j = int(np.argmin(((M - x) ** 2).sum(axis=1)))
            progress = t / max(total - 1, 1)
            alpha = alpha0 + (alpha1 - alpha0) * progress
            sigma = sigma0 + (sigma1 - sigma0) * progress
            map_dist2 = ((node - node[j]) ** 2).sum(axis=1)
            h = np.exp(-map_dist2 / (2.0 * sigma ** 2))
            M += (alpha * h)[:, None] * (x - M)
            t += 1
        if snapshots is not None:
            snapshots[epoch] = M.copy()
    return M


def som_gaussian_instrumented(
    X, M, node, epochs=35,
    alpha0=0.35, alpha1=0.04,
    sigma0=2.5, sigma1=0.35,
    seed=0, snapshot_every=None, snapshot_epochs=None, capture_t=None,
):
    """Same algorithm as som_gaussian_course, with read-only recording hooks."""
    rng = np.random.default_rng(seed)
    M = M.copy()
    total = epochs * len(X)
    t = 0
    snaps = []
    steps = []
    capture_t = set(capture_t or [])
    snapshot_epochs = set(snapshot_epochs or [])
    if snapshot_every:
        snaps.append({"t": 0, "epoch": 0, "alpha": float(alpha0), "sigma": float(sigma0),
                      "eps": float(alpha0), "r": float(sigma0), "M": M.copy()})
    for epoch in range(epochs):
        for _ in range(len(X)):
            before = M.copy() if t in capture_t else None
            x = X[rng.integers(len(X))]
            j = int(np.argmin(((M - x) ** 2).sum(axis=1)))
            progress = t / max(total - 1, 1)
            alpha = alpha0 + (alpha1 - alpha0) * progress
            sigma = sigma0 + (sigma1 - sigma0) * progress
            map_dist2 = ((node - node[j]) ** 2).sum(axis=1)
            h = np.exp(-map_dist2 / (2.0 * sigma ** 2))
            if before is not None:
                steps.append({
                    "t": t, "epoch": epoch + 1, "x": x.copy(), "j": j,
                    "alpha": float(alpha), "sigma": float(sigma),
                    "eps": float(alpha), "r": float(sigma),
                    "h": h.copy(),
                    "M_before": before, "M_after": M.copy(),
                })
            M += (alpha * h)[:, None] * (x - M)
            t += 1
            if snapshot_every and t % snapshot_every == 0:
                snaps.append({
                    "t": t, "epoch": epoch + 1, "alpha": float(alpha),
                    "sigma": float(sigma), "eps": float(alpha), "r": float(sigma),
                    "M": M.copy(),
                })
        if snapshot_epochs and epoch in snapshot_epochs:
            snaps.append({
                "t": t, "epoch": epoch + 1, "alpha": float(alpha),
                "sigma": float(sigma), "eps": float(alpha), "r": float(sigma),
                "M": M.copy(),
            })
    return M, snaps, steps, t
