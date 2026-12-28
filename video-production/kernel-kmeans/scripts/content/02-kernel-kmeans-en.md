# Kernel K-means Clustering (02-kernel-kmeans-en)

## Scene `title` (0.0–14.21 s)

**Slide text**

- Kernel K-means Clustering
- Clustering in feature space

**English subtitles**

- `001.4–007.1` Kernel K-means extends K-means to feature space.
- `007.8–013.5` It finds nonlinear cluster boundaries.

## Scene `motivation` (14.21–34.4 s)

**Slide text**

- Motivation
- Ordinary K-means fails

**English subtitles**

- `015.0–023.9` K-means partitions into convex regions.
- `024.7–033.6` It fails on concentric circles.

## Scene `kmeansreview` (34.4–54.66 s)

**Slide text**

- Review of K-means
- Objective and steps

**English subtitles**

- `035.2–044.1` Minimize sum of squared distances.
- `044.9–053.9` Assign and update until stable.

## Scene `kernelidea` (54.66–73.16 s)

**Slide text**

- Central idea
- Feature-space centroid

**English subtitles**

- `055.4–063.5` Cluster in feature space.
- `064.3–072.4` Centroid need not be constructed.

## Scene `derivation` (73.16–107.1 s)

**Slide text**

- Derivation
- Distance formula

**English subtitles**

- `074.3–087.9` Expand the squared norm.
- `089.0–106.0` Express all terms with the kernel.

## Scene `objective` (107.1–119.88 s)

**Slide text**

- Objective
- Within-cluster compactness

**English subtitles**

- `107.6–113.2` Sum of squared distances in feature space.
- `113.8–119.4` Compactness in implicit space.

## Scene `algorithm` (119.88–145.0 s)

**Slide text**

- Algorithm
- Step by step

**English subtitles**

- `120.7–130.8` Initialize, compute, assign, update.
- `131.6–144.2` Handle empty clusters and stopping.

## Scene `experiment` (145.0–161.87 s)

**Slide text**

- Experiment
- Concentric circles

**English subtitles**

- `145.6–152.3` K-means fails; kernel K-means recovers rings.
- `152.9–161.3` RBF gamma affects the result.

## Scene `practical` (161.87–181.98 s)

**Slide text**

- Practical considerations
- Parameters and cost

**English subtitles**

- `162.5–170.6` Kernel and gamma selection.
- `171.3–181.3` Memory and computational cost.

## Scene `summary` (181.98–196.34 s)

**Slide text**

- Summary
- Key idea

**English subtitles**

- `182.6–188.9` Clustering in implicit feature space.
- `189.4–195.8` Kernel evaluations replace transformations.

