# English narration script — Video 1: Hierarchical Clustering

- **Video:** 1
- **Title:** Hierarchical Clustering
- **Language:** English (not used in final silent clip)
- **Total duration:** 6:11 (371 s)

Timings follow the final scene timeline.

## Scene 1 — `title` — Hierarchical Clustering

**Approx. time:** 0:00–0:12 (0.0–11.96 s, 11.96 s)

Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result.

## Scene 2 — `motivation` — Why hierarchy?

**Approx. time:** 0:12–0:29 (11.96–28.97 s, 17.009999999999998 s)

When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once.

## Scene 3 — `paradigms` — Two paradigms

**Approx. time:** 0:29–0:50 (28.97–49.98 s, 21.009999999999998 s)

Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two.

## Scene 4 — `section_agglomerative` — Agglomerative clustering

**Approx. time:** 0:50–0:52 (49.98–52.48 s, 2.5 s)



## Scene 5 — `dendrogram` — Reading a dendrogram

**Approx. time:** 0:52–1:15 (52.48–75.05 s, 22.57 s)

In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure.

## Scene 6 — `linkage` — Linkage criteria

**Approx. time:** 1:15–1:38 (75.05–97.9 s, 22.85000000000001 s)

Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best.

## Scene 7 — `linkage_pairs` — Linkage on two clusters

**Approx. time:** 1:38–1:55 (97.9–115.04 s, 17.14 s)

Here are two fixed clusters, G and H. Single linkage selects the closest cross-pair. Complete linkage selects the farthest cross-pair. Group average uses every cross-pair equally. The three rules therefore require different amounts of evidence before two groups are considered close.

## Scene 8 — `bridge` — Chaining effect

**Approx. time:** 1:55–2:13 (115.04–132.57 s, 17.529999999999987 s)

Here are the same two linkage rules on data with three compact groups plus a bridge joining the first two. Both panels use the same data and the same number of merges. Single linkage absorbs the bridge and merges the two connected groups. Complete linkage keeps the compact groups separate at the same stage.

## Scene 9 — `sixobs` — Single linkage

**Approx. time:** 2:13–2:36 (132.57–155.79 s, 23.22 s)

Consider six observations on a line: A at 0, B at 1, C at 3, D at 8, E at 9, F at 15. The distance is the absolute difference. Under single linkage, the first merges are A with B and D with E at distance 1. Then C joins the A-B cluster at height 2, and the two groups merge at height 5. The final merge with F occurs at height 6.

## Scene 10 — `sixobs_title_complete` — Complete linkage

**Approx. time:** 2:36–2:38 (155.79–157.79 s, 2.0 s)



## Scene 11 — `sixobs_complete` — Complete linkage

**Approx. time:** 2:38–2:53 (157.79–172.86 s, 15.070000000000022 s)

Now the same six observations under complete linkage. The first two merges are again A with B and D with E at distance 1. But C joins the A-B cluster at height 3 instead of 2. The later merges also differ, and the final merge occurs at height 15.

## Scene 12 — `sixobs_linkage` — Linkage on A,B versus C

**Approx. time:** 2:53–3:09 (172.86–189.48 s, 16.619999999999976 s)

For cluster A,B versus C, single linkage gives min of 3 and 2, which is 2. Complete linkage gives max of 3 and 2, which is 3. Group average gives 3 plus 2 over 2, which is 2.5. The three rules join the same clusters but at different heights.

## Scene 13 — `zmatrices` — SciPy linkage matrix Z

**Approx. time:** 3:09–3:35 (189.48–215.17 s, 25.689999999999998 s)

SciPy records each merge in a linkage matrix Z with four columns: first cluster index, second cluster index, merge height, and number of observations in the new cluster. Using single linkage on the same six observations, the rows are revealed one at a time and each row is matched to its merge on the number line. Original observations have indices 0 to 5; the first new cluster is 6, and each merge creates the next index.

## Scene 14 — `section_divisive` — Divisive clustering

**Approx. time:** 3:35–3:38 (215.17–217.67 s, 2.5 s)



## Scene 15 — `divisive_topdown` — Top-down idea

**Approx. time:** 3:38–3:55 (217.67–235.25 s, 17.580000000000013 s)

Divisive clustering starts with all observations in one cluster and repeatedly splits a selected cluster into two. Agglomerative clustering does the opposite: it starts with many singleton clusters and repeatedly merges them. Both produce a nested family of partitions, but from opposite directions.

## Scene 16 — `divisive_baseline` — A simple baseline

**Approx. time:** 3:55–4:18 (235.25–258.03 s, 22.779999999999973 s)

A simple divisive strategy is to apply K-means with K equals 2 to the current cluster and split recursively. However, the result depends on the K-means initialisation at every split, different initialisations can produce different hierarchies, and split heights need not be monotone. Such a sequence may be difficult to represent as a conventional dendrogram with a consistent vertical scale.

## Scene 17 — `divisive_ms` — Macnaughton-Smith

**Approx. time:** 4:18–4:41 (258.03–280.88 s, 22.850000000000023 s)

The Macnaughton-Smith splinter-group procedure offers a deterministic alternative. Group G holds the observations still in the original cluster; group H is the new splinter group. The score s of i equals the average dissimilarity from i to the rest of G minus the average dissimilarity from i to H. A positive score means the observation is, on average, closer to H than to the rest of G.

## Scene 18 — `divisive_example` — Divisive split example

**Approx. time:** 4:41–5:11 (280.88–311.06 s, 30.180000000000007 s)

For A=0, B=0.2, C=0.4, D=5, E=5.2, F=5.4, the first splinter group is A. The scores are B 3.60, C 3.25, D minus 2.50, E minus 2.65, F minus 2.70. B moves to H, then C moves to H. The remaining scores are negative, so the procedure stops with H equals A,B,C and G equals D,E,F.

## Scene 19 — `advantages` — Advantages and limitations

**Approx. time:** 5:11–5:44 (311.06–344.44 s, 33.379999999999995 s)

Advantages: the number of clusters need not be specified when building the hierarchy; the dendrogram preserves nested groupings at several resolutions; many dissimilarity measures can be used; and the merge history is interpretable. Limitations: merges are greedy and irreversible; results depend on the distance measure, scaling, linkage, and outliers; single linkage can chain; complete linkage can be sensitive to distant pairs; storage is O of N squared; and a dendrogram always exists even without true hierarchical structure.

## Scene 20 — `summary` — Summary

**Approx. time:** 5:44–6:11 (344.44–371.23 s, 26.79000000000002 s)

To summarise: agglomerative clustering performs N minus 1 merges bottom-up; divisive clustering repeatedly splits top-down. A linkage rule defines how observation dissimilarities become cluster dissimilarities. Single linkage can chain, complete favours compact clusters, and group average is the compromise. The linkage matrix records merges, heights, and sizes, and a dendrogram supports cuts at different resolutions.

