"""Course SOM helpers (updated MFDS lesson, Self-Organizing-Maps.ipynb).

The `som` function below is a faithful, instrumented copy of the course code:
same RNG calls, same updates, same schedules. Recording hooks never change the
computed numbers (verified in prepare_data.py).
"""
from __future__ import annotations
import numpy as np


def som_course(X, M, epochs=40, R0=2.0, seed=0, node=None, snapshots=None):
    """Exact copy of the course function (cell 9 of the English lesson)."""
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
    snapshot_every=None, capture_t=None,
):
    """Same algorithm as som_course, with read-only recording hooks.

    snapshot_every: record M after every this many updates (t+1).
    capture_t: set of update indices t for which the full step is recorded.
    """
    rng = np.random.default_rng(seed)
    M = M.copy()
    total = epochs * len(X)
    t = 0
    snaps = []
    steps = []
    capture_t = set(capture_t or [])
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
    return M, snaps, steps, t
