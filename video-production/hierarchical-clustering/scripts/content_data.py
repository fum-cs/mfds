VIDEO = {
    "key": "video1",
    "comp": "HcFundamentals",
    "filename": "01-hierarchical-clustering-en",
    "narration_slug": "01-hierarchical-clustering",
    "title_en": "Hierarchical Clustering",
    "title_fa": "Hierarchical Clustering",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/high-dimensional-spaces/Hierarchical-Clustering.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/high-dimensional-spaces/Hierarchical-Clustering.ipynb",
    "tags": ["Hierarchical clustering", "Agglomerative", "Divisive", "Dendrogram", "Single linkage",
             "Complete linkage", "Group average", "Chaining effect", "Macnaughton-Smith", "SciPy linkage"],
    "objectives": [
        "Distinguish agglomerative (bottom-up) and divisive (top-down) clustering.",
        "Read a dendrogram and obtain a partition by cutting it.",
        "Define single, complete, and group-average linkage.",
        "Calculate the three linkages by hand on the six-observation example.",
        "Read the four columns of SciPy's linkage matrix.",
        "Explain the chaining effect on the bridge example.",
        "Work through the Macnaughton-Smith divisive splitting procedure.",
        "State the main advantages and limitations of hierarchical clustering.",
    ],
    "description_en": (
        "An instructional video on hierarchical clustering: agglomerative and divisive strategies, "
        "dendrograms and cuts, linkage criteria (single, complete, group average), a six-observation "
        "numerical example with SciPy linkage matrices, the chaining effect on a bridge example, "
        "Macnaughton-Smith divisive splitting, and advantages and limitations."
    ),
    "description_fa": "Hierarchical Clustering.",
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Notebook: Hierarchical-Clustering.ipynb. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Hierarchical clustering builds a nested sequence of partitions and displays it as a dendrogram. In this video we learn how it works, how to read the tree, and how the choice of linkage changes the result."),
        ("motivation", "When the number of groups is not known in advance, a single partition can hide useful structure. Hierarchical clustering builds a nested family of partitions, so the analyst can inspect several values of K without rerunning the procedure. A dendrogram shows the whole family at once."),
        ("paradigms", "Agglomerative clustering is bottom-up. It starts with N singleton clusters and repeatedly merges the pair with the smallest inter-cluster dissimilarity. After N minus 1 merges, all observations belong to one cluster. Divisive clustering works top-down. It starts with all observations in one cluster and repeatedly splits a selected cluster into two."),
        ("dendrogram", "In an agglomerative dendrogram, leaves are observations, internal nodes are merges, and the height of a node is the dissimilarity at which its two children were joined. A horizontal cut produces a partition: lower cuts give more, smaller clusters; higher cuts give fewer, larger clusters. The heights are the algorithm's decisions, not proof that the data have a true tree structure."),
        ("linkage", "Agglomerative clustering needs a rule for comparing two clusters. Single linkage uses the minimum cross-cluster dissimilarity and can chain groups through nearby points. Complete linkage uses the maximum and favours compact clusters but is sensitive to distant pairs. Group average uses the mean of all cross-cluster pairs and offers a compromise. No single rule is universally best."),
        ("linkage_pairs", "Here are two fixed clusters, G and H. Single linkage selects the closest cross-pair. Complete linkage selects the farthest cross-pair. Group average uses every cross-pair equally. The three rules therefore require different amounts of evidence before two groups are considered close."),
        ("bridge", "Now the same three rules on data with three compact groups plus a bridge joining the first two. Single linkage absorbs the bridge early and merges the two connected groups. Complete and group average resist this chaining and keep the compact groups separate."),
        ("sixobs", "Consider six observations on a line: A at 0, B at 1, C at 3, D at 8, E at 9, F at 15. The Euclidean distance is the absolute difference. The smallest distance is 1, attained by both A,B and D,E, so the first two merges are these pairs. After them the clusters are A,B, C, D,E, and F."),
        ("sixobs_linkage", "For cluster A,B versus C, single linkage gives min of 3 and 2, which is 2. Complete linkage gives max of 3 and 2, which is 3. Group average gives 3 plus 2 over 2, which is 2.5. The three rules join the same clusters but at different heights."),
        ("zmatrices", "SciPy records each merge in a linkage matrix Z with four columns: first cluster index, second cluster index, merge height, and number of observations in the new cluster. Original observations have indices 0 to 5; new clusters receive 6, 7, and so on. The three matrices for single, complete, and average linkage are shown."),
        ("divisive", "Divisive clustering splits top-down. The Macnaughton-Smith splinter-group procedure selects the observation farthest on average from the rest to seed a new group H, then moves each remaining observation when its average distance to H exceeds its average distance to the rest of G. The score is average to rest of G minus average to H. A positive score means the observation is closer to H."),
        ("divisive_example", "For A=0, B=0.2, C=0.4, D=5, E=5.2, F=5.4, the first splinter group is A. The scores are B 3.60, C 3.25, D minus 2.50, E minus 2.65, F minus 2.70. B moves to H, then C moves to H. The remaining scores are negative, so the procedure stops with H equals A,B,C and G equals D,E,F."),
        ("advantages", "Advantages: the number of clusters need not be specified when building the hierarchy; the dendrogram preserves nested groupings at several resolutions; many dissimilarity measures can be used; and the merge history is interpretable. Limitations: merges are greedy and irreversible; results depend on the distance measure, scaling, linkage, and outliers; single linkage can chain; complete linkage can be sensitive to distant pairs; storage is O of N squared; and a dendrogram always exists even without true hierarchical structure."),
        ("summary", "To summarise: agglomerative clustering performs N minus 1 merges bottom-up; divisive clustering repeatedly splits top-down. A linkage rule defines how observation dissimilarities become cluster dissimilarities. Single linkage can chain, complete favours compact clusters, and group average is the compromise. The linkage matrix records merges, heights, and sizes, and a dendrogram supports cuts at different resolutions."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 12.87,
            "slide": ['Hierarchical Clustering', 'Nested partitions and dendrograms'],
            "cues": [
                (1.14, 6.43, 'Hierarchical clustering builds a nested sequence of partitions.'),
                (6.81, 12.1, 'It displays the result as a dendrogram.')
            ],
        },
        {
            "id": 'motivation', "start": 12.87, "end": 30.07,
            "slide": ['Why hierarchy?', 'One partition can hide structure'],
            "cues": [
                (13.28, 21.06, 'A single partition can hide useful structure.'),
                (21.47, 29.25, 'A dendrogram shows a whole family of partitions.')
            ],
        },
        {
            "id": 'paradigms', "start": 30.07, "end": 52.14,
            "slide": ['Two paradigms', 'Agglomerative vs divisive'],
            "cues": [
                (30.57, 40.6, 'Agglomerative clustering is bottom-up.'),
                (41.1, 51.14, 'Divisive clustering is top-down.')
            ],
        },
        {
            "id": 'dendrogram', "start": 52.14, "end": 75.47,
            "slide": ['Reading a dendrogram', 'Leaves, merges, heights, cuts'],
            "cues": [
                (52.63, 63.32, 'Leaves are observations; height is merge dissimilarity.'),
                (63.8, 74.49, 'A horizontal cut produces a partition.')
            ],
        },
        {
            "id": 'linkage', "start": 75.47, "end": 99.27,
            "slide": ['Linkage criteria', 'Single, complete, group average'],
            "cues": [
                (75.96, 86.88, 'Single uses the minimum cross-pair.'),
                (87.37, 98.28, 'Complete uses the maximum; average uses all pairs.')
            ],
        },
        {
            "id": 'linkage_pairs', "start": 99.27, "end": 116.88,
            "slide": ['Linkage on two clusters', 'Min, max, and mean'],
            "cues": [
                (99.64, 107.71, 'Single selects the closest cross-pair.'),
                (108.07, 116.15, 'Complete selects the farthest; average uses all.')
            ],
        },
        {
            "id": 'bridge', "start": 116.88, "end": 131.51,
            "slide": ['Chaining effect', 'Three groups plus a bridge'],
            "cues": [
                (117.18, 123.89, 'Single linkage can chain through the bridge.'),
                (124.2, 130.89, 'Complete and average resist chaining.')
            ],
        },
        {
            "id": 'sixobs', "start": 131.51, "end": 153.4,
            "slide": ['Six observations on a line', 'A=0 B=1 C=3 D=8 E=9 F=15'],
            "cues": [
                (131.93, 142.03, 'Six points on a line; distance is absolute difference.'),
                (142.45, 152.55, 'First merges: A,B and D,E at distance 1.')
            ],
        },
        {
            "id": 'sixobs_linkage', "start": 153.4, "end": 170.36,
            "slide": ['Linkage on A,B versus C', 'min=2, max=3, avg=2.5'],
            "cues": [
                (153.73, 161.56, 'Single gives 2, complete gives 3.'),
                (161.88, 169.71, 'Group average gives 2.5.')
            ],
        },
        {
            "id": 'zmatrices', "start": 170.36, "end": 192.15,
            "slide": ['SciPy linkage matrix Z', 'Four columns explained'],
            "cues": [
                (170.75, 180.87, 'Z records cluster indices, height, and size.'),
                (181.26, 191.38, 'Original indices 0 to 5; new clusters start at 6.')
            ],
        },
        {
            "id": 'divisive', "start": 192.15, "end": 215.5,
            "slide": ['Macnaughton-Smith divisive', 'Splinter-group procedure'],
            "cues": [
                (192.59, 203.38, 'Seed H with the farthest observation.'),
                (203.82, 214.6, 'Move when average to H exceeds average to G.')
            ],
        },
        {
            "id": 'divisive_example', "start": 215.5, "end": 247.16,
            "slide": ['Divisive split example', 'A=0 B=0.2 C=0.4 D=5 E=5.2 F=5.4'],
            "cues": [
                (216.07, 230.76, 'B and C move to H; remaining scores are negative.'),
                (231.33, 246.04, 'Final split: H equals A,B,C and G equals D,E,F.')
            ],
        },
        {
            "id": 'advantages', "start": 247.16, "end": 281.69,
            "slide": ['Advantages and limitations', 'Trade-offs of hierarchical clustering'],
            "cues": [
                (247.78, 263.8, 'Advantages: no K needed, nested, interpretable.'),
                (264.42, 280.45, 'Limitations: greedy, scaling, O of N squared.')
            ],
        },
        {
            "id": 'summary', "start": 281.69, "end": 308.68,
            "slide": ['Summary', 'Key ideas'],
            "cues": [
                (282.3, 294.57, 'Bottom-up merges versus top-down splits.'),
                (295.18, 307.46, 'Linkage choice changes the whole hierarchy.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
