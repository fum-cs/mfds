# Hierarchical Clustering (01-hierarchical-clustering-en)

## Scene `title` (0.0–12.87 s)

**Slide text**

- Hierarchical Clustering
- Nested partitions and dendrograms

**English subtitles**

- `001.1–006.4` Hierarchical clustering builds a nested sequence of partitions.
- `006.8–012.1` It displays the result as a dendrogram.

## Scene `motivation` (12.87–30.07 s)

**Slide text**

- Why hierarchy?
- One partition can hide structure

**English subtitles**

- `013.3–021.1` A single partition can hide useful structure.
- `021.5–029.2` A dendrogram shows a whole family of partitions.

## Scene `paradigms` (30.07–52.14 s)

**Slide text**

- Two paradigms
- Agglomerative vs divisive

**English subtitles**

- `030.6–040.6` Agglomerative clustering is bottom-up.
- `041.1–051.1` Divisive clustering is top-down.

## Scene `dendrogram` (52.14–75.47 s)

**Slide text**

- Reading a dendrogram
- Leaves, merges, heights, cuts

**English subtitles**

- `052.6–063.3` Leaves are observations; height is merge dissimilarity.
- `063.8–074.5` A horizontal cut produces a partition.

## Scene `linkage` (75.47–99.27 s)

**Slide text**

- Linkage criteria
- Single, complete, group average

**English subtitles**

- `076.0–086.9` Single uses the minimum cross-pair.
- `087.4–098.3` Complete uses the maximum; average uses all pairs.

## Scene `linkage_pairs` (99.27–116.88 s)

**Slide text**

- Linkage on two clusters
- Min, max, and mean

**English subtitles**

- `099.6–107.7` Single selects the closest cross-pair.
- `108.1–116.2` Complete selects the farthest; average uses all.

## Scene `bridge` (116.88–131.51 s)

**Slide text**

- Chaining effect
- Three groups plus a bridge

**English subtitles**

- `117.2–123.9` Single linkage can chain through the bridge.
- `124.2–130.9` Complete and average resist chaining.

## Scene `sixobs` (131.51–153.4 s)

**Slide text**

- Six observations on a line
- A=0 B=1 C=3 D=8 E=9 F=15

**English subtitles**

- `131.9–142.0` Six points on a line; distance is absolute difference.
- `142.4–152.6` First merges: A,B and D,E at distance 1.

## Scene `sixobs_linkage` (153.4–170.36 s)

**Slide text**

- Linkage on A,B versus C
- min=2, max=3, avg=2.5

**English subtitles**

- `153.7–161.6` Single gives 2, complete gives 3.
- `161.9–169.7` Group average gives 2.5.

## Scene `zmatrices` (170.36–192.15 s)

**Slide text**

- SciPy linkage matrix Z
- Four columns explained

**English subtitles**

- `170.8–180.9` Z records cluster indices, height, and size.
- `181.3–191.4` Original indices 0 to 5; new clusters start at 6.

## Scene `divisive` (192.15–215.5 s)

**Slide text**

- Macnaughton-Smith divisive
- Splinter-group procedure

**English subtitles**

- `192.6–203.4` Seed H with the farthest observation.
- `203.8–214.6` Move when average to H exceeds average to G.

## Scene `divisive_example` (215.5–247.16 s)

**Slide text**

- Divisive split example
- A=0 B=0.2 C=0.4 D=5 E=5.2 F=5.4

**English subtitles**

- `216.1–230.8` B and C move to H; remaining scores are negative.
- `231.3–246.0` Final split: H equals A,B,C and G equals D,E,F.

## Scene `advantages` (247.16–281.69 s)

**Slide text**

- Advantages and limitations
- Trade-offs of hierarchical clustering

**English subtitles**

- `247.8–263.8` Advantages: no K needed, nested, interpretable.
- `264.4–280.4` Limitations: greedy, scaling, O of N squared.

## Scene `summary` (281.69–308.68 s)

**Slide text**

- Summary
- Key ideas

**English subtitles**

- `282.3–294.6` Bottom-up merges versus top-down splits.
- `295.2–307.5` Linkage choice changes the whole hierarchy.

