# English narration script — Video 1: Hierarchical Clustering

- **Video:** 1
- **Title:** Hierarchical Clustering
- **Language:** English
- **Total duration:** 5:09 (309 s)

Timings follow the final scene timeline.

## Scene 1 — `title` — Hierarchical Clustering

**Approx. time:** 0:00–0:13 (0.0–12.87 s, 12.87 s)

Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result.

## Scene 2 — `motivation` — Why hierarchy?

**Approx. time:** 0:13–0:30 (12.87–30.07 s, 17.200000000000003 s)

When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once.

## Scene 3 — `paradigms` — Two paradigms

**Approx. time:** 0:30–0:52 (30.07–52.14 s, 22.07 s)

Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two.

## Scene 4 — `dendrogram` — Reading a dendrogram

**Approx. time:** 0:52–1:15 (52.14–75.47 s, 23.33 s)

In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure.

## Scene 5 — `linkage` — Linkage criteria

**Approx. time:** 1:15–1:39 (75.47–99.27 s, 23.799999999999997 s)

Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best.

## Scene 6 — `linkage_pairs` — Linkage on two clusters

**Approx. time:** 1:39–1:57 (99.27–116.88 s, 17.61 s)

Here are two fixed clusters, G and H. Single linkage selects the closest cross-pair. Complete linkage selects the farthest cross-pair. Group average uses every cross-pair equally. The three rules therefore require different amounts of evidence before two groups are considered close.

## Scene 7 — `bridge` — Chaining effect

**Approx. time:** 1:57–2:12 (116.88–131.51 s, 14.629999999999995 s)

Now the same three rules on data with three compact groups plus a bridge joining the first two. Single linkage absorbs the bridge early and merges the two connected groups. Complete and group average resist this chaining and keep the compact groups separate.

## Scene 8 — `sixobs` — Six observations on a line

**Approx. time:** 2:12–2:33 (131.51–153.4 s, 21.890000000000015 s)

Consider six observations on a line: A at 0, B at 1, C at 3, D at 8, E at 9, F at 15. The Euclidean distance is the absolute difference. The smallest distance is 1, attained by both A,B and D,E, so the first two merges are these pairs. After them the clusters are A,B, C, D,E, and F.

## Scene 9 — `sixobs_linkage` — Linkage on A,B versus C

**Approx. time:** 2:33–2:50 (153.4–170.36 s, 16.960000000000008 s)

For cluster A,B versus C, single linkage gives min of 3 and 2, which is 2. Complete linkage gives max of 3 and 2, which is 3. Group average gives 3 plus 2 over 2, which is 2.5. The three rules join the same clusters but at different heights.

## Scene 10 — `zmatrices` — SciPy linkage matrix Z

**Approx. time:** 2:50–3:12 (170.36–192.15 s, 21.789999999999992 s)

SciPy records each merge in a linkage matrix Z with four columns: first cluster index, second cluster index, merge height, and number of observations in the new cluster. Original observations have indices 0 to 5; new clusters receive 6, 7, and so on. The three matrices for single, complete, and average linkage are shown.

## Scene 11 — `divisive` — Macnaughton-Smith divisive

**Approx. time:** 3:12–3:36 (192.15–215.5 s, 23.349999999999994 s)

Divisive clustering splits top-down. The Macnaughton-Smith splinter-group procedure selects the observation farthest on average from the rest to seed a new group H, then moves each remaining observation when its average distance to H exceeds its average distance to the rest of G. The score is average to rest of G minus average to H. A positive score means the observation is closer to H.

## Scene 12 — `divisive_example` — Divisive split example

**Approx. time:** 3:36–4:07 (215.5–247.16 s, 31.659999999999997 s)

For A=0, B=0.2, C=0.4, D=5, E=5.2, F=5.4, the first splinter group is A. The scores are B 3.60, C 3.25, D minus 2.50, E minus 2.65, F minus 2.70. B moves to H, then C moves to H. The remaining scores are negative, so the procedure stops with H equals A,B,C and G equals D,E,F.

## Scene 13 — `advantages` — Advantages and limitations

**Approx. time:** 4:07–4:42 (247.16–281.69 s, 34.53 s)

Advantages: the number of clusters need not be specified when building the hierarchy; the dendrogram preserves nested groupings at several resolutions; many dissimilarity measures can be used; and the merge history is interpretable. Limitations: merges are greedy and irreversible; results depend on the distance measure, scaling, linkage, and outliers; single linkage can chain; complete linkage can be sensitive to distant pairs; storage is O of N squared; and a dendrogram always exists even without true hierarchical structure.

## Scene 14 — `summary` — Summary

**Approx. time:** 4:42–5:09 (281.69–308.68 s, 26.99000000000001 s)

To summarise: agglomerative clustering performs N minus 1 merges bottom-up; divisive clustering repeatedly splits top-down. A linkage rule defines how observation dissimilarities become cluster dissimilarities. Single linkage can chain, complete favours compact clusters, and group average is the compromise. The linkage matrix records merges, heights, and sizes, and a dendrogram supports cuts at different resolutions.

