# English narration script — Video 1: Hierarchical Clustering

- **Video:** 1
- **Title:** Hierarchical Clustering
- **Language:** English
- **Total duration:** 4:51 (291 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Hierarchical Clustering

**Approx. time:** 0:00–0:15 (0.0–15.22 s, 15.22 s)

Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result.

## Scene 2 — `motivation` — Why hierarchy?

**Approx. time:** 0:15–0:37 (15.22–36.8 s, 21.58 s)

When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once.

## Scene 3 — `agglomerative` — Agglomerative (bottom-up)

**Approx. time:** 0:37–0:56 (36.8–55.62 s, 18.82 s)

Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Every step is a binary merge, so the result is a binary tree.

## Scene 4 — `divisive` — Divisive (top-down)

**Approx. time:** 0:56–1:16 (55.62–76.12 s, 20.500000000000007 s)

Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two. Different divisive algorithms need not make the same decisions, and the sequence of splits need not be monotone unless the method guarantees nesting.

## Scene 5 — `dendrogram` — Reading a dendrogram

**Approx. time:** 1:16–1:40 (76.12–99.9 s, 23.78 s)

In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure.

## Scene 6 — `linkage` — Linkage criteria

**Approx. time:** 1:40–2:12 (99.9–131.6 s, 31.69999999999999 s)

Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best.

## Scene 7 — `bridge` — Compare linkages on one data set

**Approx. time:** 2:12–2:32 (131.6–152.34 s, 20.74000000000001 s)

Here is the same data for all three rules: three compact groups plus a bridge joining the first two. Single linkage absorbs the bridge early and merges the two connected groups. Complete and group average resist this chaining and keep the compact groups separate.

## Scene 8 — `invariance` — Scale invariance

**Approx. time:** 2:32–2:49 (152.34–168.88 s, 16.539999999999992 s)

Single and complete linkage depend only on the ordering of dissimilarities, so a strictly increasing transformation preserves their merge order. Group average does not have this property, because the average of transformed values is not the transform of the average.

## Scene 9 — `macnaughton` — Macnaughton-Smith divisive

**Approx. time:** 2:49–3:14 (168.88–193.98 s, 25.099999999999994 s)

The Macnaughton-Smith divisive algorithm avoids K-means' dependence on starting values. It picks the observation farthest on average from the rest, seeds a new group with it, then moves each remaining observation to that group when its average distance to the new group exceeds its average distance to the old one. The result is nested by construction.

## Scene 10 — `images_intro` — Applied example: images

**Approx. time:** 3:14–3:22 (193.98–201.8 s, 7.820000000000022 s)

Now an application: nine photographs, three flowers, three oceans, three tigers. The task is to recover the three groups from the pixels alone, with no labels.

## Scene 11 — `images_features` — Feature representation

**Approx. time:** 3:22–3:38 (201.8–217.54 s, 15.73999999999998 s)

Each image becomes one feature vector: the image is converted to CIELAB, and the mean colour vector per image is used. The filenames and categories are never used as features; they are used only for scoring after clustering.

## Scene 12 — `images_ward` — Ward dendrogram of images

**Approx. time:** 3:38–4:01 (217.54–241.12 s, 23.580000000000013 s)

Ward linkage is applied to these nine feature vectors. It merges clusters by the smallest increase in within-cluster sum of squares. The dendrogram shows the merge history, and a horizontal cut at three clusters recovers the three series exactly. Reordering the images by the dendrogram leaves shows tigers, then flowers, then oceans.

## Scene 13 — `tumor` — Tumour microarray connection

**Approx. time:** 4:01–4:23 (241.12–263.3 s, 22.180000000000007 s)

In the tumour microarray setting, the number of groups is often unknown. K-means with different K does not give a nested family, so its partitions need not refine one another. A dendrogram provides a nested family, which is useful when the number of groups is uncertain. The hierarchical analysis itself is left as an exercise.

## Scene 14 — `summary` — Summary

**Approx. time:** 4:23–4:51 (263.3–290.6 s, 27.30000000000001 s)

To summarise: agglomerative clustering performs N minus 1 merges; divisive clustering repeatedly splits. A dendrogram is readable because merge heights are monotone, and a horizontal cut chooses K after the fact. Single linkage chains, complete linkage gives compact clusters, group average is the compromise. Hierarchical clustering gives a nested family, which K-means does not.

