# English narration script — Video 1: DBSCAN: Density-Based Clustering with Noise Detection

- **Video:** 1
- **Title:** DBSCAN: Density-Based Clustering with Noise Detection
- **Language:** English
- **Total duration:** 4:23 (263 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — DBSCAN: Density-Based Clustering with Noise Detection

**Approx. time:** 0:00–0:17 (0.0–16.58 s, 16.58 s)

DBSCAN groups points by local density, recovers non-convex shapes, and labels isolated points as noise. In this video we learn its definitions, algorithm, parameters, limitations, and how OPTICS and HDBSCAN address varying density.

## Scene 2 — `motivation` — Motivation: non-convex clusters

**Approx. time:** 0:17–0:35 (16.58–35.48 s, 18.9 s)

K-means partitions by distance to centres, so it cannot follow a crescent. DBSCAN asks only whether a point has enough neighbours. On two interleaving moons it recovers both crescents and decides the number of clusters from the data, without a preset K.

## Scene 3 — `neighborhood` — Density and point types

**Approx. time:** 0:35–1:01 (35.48–61.22 s, 25.740000000000002 s)

Fix eps, the neighbourhood radius, and min_samples, the minimum number of points in that neighbourhood. The eps-ball of a point contains itself and all points within eps. If the count is at least min_samples, the point is a core point. A point that is not core but lies in a core point's ball is a border point. Everything else is noise. Only core points can extend a cluster.

## Scene 4 — `reachability` — Density-based definitions

**Approx. time:** 1:01–1:39 (61.22–99.29 s, 38.07000000000001 s)

Direct density-reachability is one step outward from a core point: q is directly reachable from p if q is in the eps-ball of p and p is core. Density-reachability is the transitive closure, a chain of such steps. Density-connectivity means both points are reachable from some common core point. A cluster is a maximal density-connected set, and noise is what remains. Reachability runs outward from core points, so a sparse edge point can join a cluster but cannot extend it, and a sparse gap cannot chain two dense regions.

## Scene 5 — `algorithm` — The DBSCAN algorithm

**Approx. time:** 1:39–2:16 (99.29–136.04 s, 36.749999999999986 s)

DBSCAN makes one sweep over the points. An unvisited core point starts a new cluster and seeds a queue with its eps-neighbours. While the queue is non-empty, pop a point: if it was noise, relabel it as border; if unvisited, label it and, only if it is core, add its neighbours. Border points never expand. A border point can be claimed by more than one cluster, and its final label may depend on processing order, but core points are determined by connectivity.

## Scene 6 — `parameters` — Parameter selection

**Approx. time:** 2:16–2:47 (136.04–167.3 s, 31.26000000000002 s)

Small eps fragments clusters and creates noise; large eps merges clusters. Large min_samples raises the density threshold; small min_samples admits sparse regions. The k-distance plot fixes k equal to min_samples, computes each point's distance to its k-th neighbour, sorts these distances, and looks for a knee where close turns into far. The knee is a heuristic, not a unique correct value, and the result should be checked for stability.

## Scene 7 — `variable_density` — The different-density limitation

**Approx. time:** 2:47–3:16 (167.3–196.48 s, 29.17999999999998 s)

A single global eps cannot fit clusters with very different densities. On three clouds with different spread, a small eps keeps the tight cloud but shatters the medium one and marks the loose cloud as noise. A large eps absorbs the loose cloud but merges the dense structures. Values in between still fail on at least one cloud. This is a limitation of the single-threshold model, not a tuning mistake.

## Scene 8 — `optics` — OPTICS

**Approx. time:** 3:16–3:36 (196.48–215.62 s, 19.140000000000015 s)

OPTICS does not commit to one eps. It orders points by reachability and produces a reachability plot. Valleys in that plot reveal clusters at different density levels, so structure at several scales can be read from one run. It is not simply DBSCAN with a different parameter.

## Scene 9 — `hdbscan` — HDBSCAN

**Approx. time:** 3:36–3:57 (215.62–237.0 s, 21.379999999999995 s)

HDBSCAN builds a hierarchy of density-based clusters across all scales and selects clusters by persistence, or stability, rather than by one threshold. It often handles varying densities better than DBSCAN, but it does not solve every variable-density problem and it is not DBSCAN with an automatically chosen eps.

## Scene 10 — `summary` — Summary

**Approx. time:** 3:57–4:23 (237.0–263.1 s, 26.100000000000023 s)

DBSCAN finds density-connected clusters and labels noise using one global density threshold. OPTICS reveals structure across density levels through reachability. HDBSCAN selects persistent clusters from a density hierarchy. Choose DBSCAN when densities are reasonably consistent; use OPTICS or HDBSCAN when one global threshold is inadequate.

