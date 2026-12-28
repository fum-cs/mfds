# English narration script — Video 2: Kernel K-means Clustering

- **Video:** 2
- **Title:** Kernel K-means Clustering
- **Language:** English
- **Total duration:** 3:16 (196 s)

Timings follow the final scene timeline.

## Scene 1 — `title` — Kernel K-means Clustering

**Approx. time:** 0:00–0:14 (0.0–14.21 s, 14.21 s)

Kernel K-means extends K-means to feature space. It can find clusters with nonlinear boundaries by using kernel evaluations instead of explicit feature vectors. In this video we derive the algorithm and run an experiment.

## Scene 2 — `motivation` — Motivation

**Approx. time:** 0:14–0:34 (14.21–34.4 s, 20.189999999999998 s)

Ordinary K-means minimizes the sum of squared distances to centroids. It partitions the plane into convex regions, so it fails on nonlinear structures such as concentric circles. The objective relies on Euclidean distance, so more iterations or better initialization cannot fix this. We need to measure similarity in a feature space.

## Scene 3 — `kmeansreview` — Review of K-means

**Approx. time:** 0:34–0:55 (34.4–54.66 s, 20.259999999999998 s)

Recall standard K-means. Initialize K centroids. Assign each point to the nearest centroid. Update each centroid as the mean of its points. Repeat until stable. The objective is the sum over clusters of the sum of squared distances to the centroid. Kernel K-means keeps this objective but evaluates it in feature space.

## Scene 4 — `kernelidea` — Central idea

**Approx. time:** 0:55–1:13 (54.66–73.16 s, 18.5 s)

We map each point x to phi of x in feature space. The centroid of cluster C k in feature space is the mean of phi of x i over the cluster. We never compute this centroid explicitly. Instead we express distances using the kernel K of x and z equals phi of x transpose phi of z.

## Scene 5 — `derivation` — Derivation

**Approx. time:** 1:13–1:47 (73.16–107.1 s, 33.94 s)

The squared distance from phi of x j to the centroid is the norm squared of phi of x j minus two times the inner product with the centroid plus the norm squared of the centroid. Substituting the centroid definition gives three terms: K of x j x j, minus two over n k times the sum of K of x j x i over the cluster, plus one over n k squared times the double sum of K over cluster pairs. The term K of x j x j is independent of the candidate cluster, so it can be omitted when comparing clusters, but it remains in the full distance.

## Scene 6 — `objective` — Objective

**Approx. time:** 1:47–2:00 (107.1–119.88 s, 12.780000000000001 s)

The objective is the sum over clusters and points of this squared distance. It measures within-cluster compactness in feature space. Minimizing it groups points that are close in the implicit feature space.

## Scene 7 — `algorithm` — Algorithm

**Approx. time:** 2:00–2:25 (119.88–145.0 s, 25.120000000000005 s)

The algorithm: choose K and a kernel. Initialize assignments. Compute cluster statistics from kernel evaluations. Compute each point's distance to each cluster using the derived formula. Assign to the nearest cluster. Update membership. Repeat until stable. Use a precomputed kernel matrix. Handle empty clusters by reinitializing. The result is generally a local optimum, sensitive to initialization.

## Scene 8 — `experiment` — Experiment

**Approx. time:** 2:25–2:42 (145.0–161.87 s, 16.870000000000005 s)

We generate concentric circles. Ordinary K-means on raw coordinates fails. Kernel K-means with an RBF kernel recovers the rings. We display both results side by side and show how the RBF gamma affects the outcome. Random seeds make the experiment reproducible.

## Scene 9 — `practical` — Practical considerations

**Approx. time:** 2:42–3:02 (161.87–181.98 s, 20.109999999999985 s)

Practical issues: choosing K, selecting the kernel and its parameters, initialization sensitivity, memory for the n by n kernel matrix, and computational cost. A suitable kernel and gamma are essential. Kernel K-means can be expensive for large datasets. It does not guarantee a global optimum.

## Scene 10 — `summary` — Summary

**Approx. time:** 3:02–3:16 (181.98–196.34 s, 14.360000000000014 s)

Kernel K-means clusters according to distances in an implicit feature space, using kernel evaluations instead of explicit transformations. The distance formula and the algorithm follow directly from the feature-space centroid.

