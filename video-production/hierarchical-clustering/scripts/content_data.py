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
        ("bridge", "Here are the same three linkage rules on data with three compact groups plus a bridge joining the first two. The three panels use exactly the same data and the same number of merges. Single linkage absorbs the bridge and merges the two connected groups. Complete and group average keep the compact groups separate at the same stage."),
        ("sixobs", "Consider six observations on a line: A at 0, B at 1, C at 3, D at 8, E at 9, F at 15. The distance is the absolute difference. The animation shows all six points becoming clusters under each method. The first two merges are shared: A with B and D with E at distance 1. Later merges and merge heights differ by linkage."),
        ("sixobs_linkage", "For cluster A,B versus C, single linkage gives min of 3 and 2, which is 2. Complete linkage gives max of 3 and 2, which is 3. Group average gives 3 plus 2 over 2, which is 2.5. The three rules join the same clusters but at different heights."),
        ("zmatrices", "SciPy records each merge in a linkage matrix Z with four columns: first cluster index, second cluster index, merge height, and number of observations in the new cluster. Using single linkage on the same six observations, the rows are revealed one at a time and each row is matched to its merge on the number line. Original observations have indices 0 to 5; the first new cluster is 6, and each merge creates the next index."),
        ("divisive", "Divisive clustering splits top-down. The Macnaughton-Smith splinter-group procedure selects the observation farthest on average from the rest to seed a new group H, then moves each remaining observation when its average distance to H exceeds its average distance to the rest of G. The score is average to rest of G minus average to H. A positive score means the observation is closer to H."),
        ("divisive_example", "For A=0, B=0.2, C=0.4, D=5, E=5.2, F=5.4, the first splinter group is A. The scores are B 3.60, C 3.25, D minus 2.50, E minus 2.65, F minus 2.70. B moves to H, then C moves to H. The remaining scores are negative, so the procedure stops with H equals A,B,C and G equals D,E,F."),
        ("advantages", "Advantages: the number of clusters need not be specified when building the hierarchy; the dendrogram preserves nested groupings at several resolutions; many dissimilarity measures can be used; and the merge history is interpretable. Limitations: merges are greedy and irreversible; results depend on the distance measure, scaling, linkage, and outliers; single linkage can chain; complete linkage can be sensitive to distant pairs; storage is O of N squared; and a dendrogram always exists even without true hierarchical structure."),
        ("summary", "To summarise: agglomerative clustering performs N minus 1 merges bottom-up; divisive clustering repeatedly splits top-down. A linkage rule defines how observation dissimilarities become cluster dissimilarities. Single linkage can chain, complete favours compact clusters, and group average is the compromise. The linkage matrix records merges, heights, and sizes, and a dendrogram supports cuts at different resolutions."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 12.47,
            "slide": ['Hierarchical Clustering', 'Nested partitions and dendrograms'],
            "cues": [
                (1.1, 6.23, 'Hierarchical clustering builds a nested sequence of partitions.'),
                (6.6, 11.72, 'It displays the result as a dendrogram.')
            ],
        },
        {
            "id": 'motivation', "start": 12.47, "end": 29.89,
            "slide": ['Why hierarchy?', 'One partition can hide structure'],
            "cues": [
                (12.89, 20.76, 'A single partition can hide useful structure.'),
                (21.18, 29.06, 'A dendrogram shows a whole family of partitions.')
            ],
        },
        {
            "id": 'paradigms', "start": 29.89, "end": 52.27,
            "slide": ['Two paradigms', 'Agglomerative vs divisive'],
            "cues": [
                (30.4, 40.57, 'Agglomerative clustering is bottom-up.'),
                (41.07, 51.25, 'Divisive clustering is top-down.')
            ],
        },
        {
            "id": 'dendrogram', "start": 52.27, "end": 75.24,
            "slide": ['Reading a dendrogram', 'Leaves, merges, heights, cuts'],
            "cues": [
                (52.75, 63.28, 'Leaves are observations; height is merge dissimilarity.'),
                (63.75, 74.27, 'A horizontal cut produces a partition.')
            ],
        },
        {
            "id": 'linkage', "start": 75.24, "end": 99.44,
            "slide": ['Linkage criteria', 'Single, complete, group average'],
            "cues": [
                (75.74, 86.84, 'Single uses the minimum cross-pair.'),
                (87.34, 98.43, 'Complete uses the maximum; average uses all pairs.')
            ],
        },
        {
            "id": 'linkage_pairs', "start": 99.44, "end": 117.01,
            "slide": ['Linkage on two clusters', 'Min, max, and mean'],
            "cues": [
                (99.81, 107.86, 'Single selects the closest cross-pair.'),
                (108.22, 116.28, 'Complete selects the farthest; average uses all.')
            ],
        },
        {
            "id": 'bridge', "start": 117.01, "end": 136.62,
            "slide": ['Chaining effect', 'Three groups plus a bridge'],
            "cues": [
                (117.41, 126.41, 'Single linkage chains through the bridge.'),
                (126.82, 135.79, 'Complete and average keep groups separate.')
            ],
        },
        {
            "id": 'sixobs', "start": 136.62, "end": 158.69,
            "slide": ['Six observations on a line', 'A=0 B=1 C=3 D=8 E=9 F=15'],
            "cues": [
                (137.04, 147.23, 'Six points on a line; distance is absolute difference.'),
                (147.65, 157.84, 'First merges are shared; later merges differ.')
            ],
        },
        {
            "id": 'sixobs_linkage', "start": 158.69, "end": 175.99,
            "slide": ['Linkage on A,B versus C', 'min=2, max=3, avg=2.5'],
            "cues": [
                (159.03, 167.01, 'Single gives 2, complete gives 3.'),
                (167.34, 175.33, 'Group average gives 2.5.')
            ],
        },
        {
            "id": 'zmatrices', "start": 175.99, "end": 202.33,
            "slide": ['SciPy linkage matrix Z', 'Four columns explained'],
            "cues": [
                (176.46, 188.69, 'Each Z row matches one merge on the line.'),
                (189.17, 201.4, 'Original indices 0 to 5; new clusters start at 6.')
            ],
        },
        {
            "id": 'divisive', "start": 202.33, "end": 225.52,
            "slide": ['Macnaughton-Smith divisive', 'Splinter-group procedure'],
            "cues": [
                (202.77, 213.48, 'Seed H with the farthest observation.'),
                (213.92, 224.62, 'Move when average to H exceeds average to G.')
            ],
        },
        {
            "id": 'divisive_example', "start": 225.52, "end": 257.9,
            "slide": ['Divisive split example', 'A=0 B=0.2 C=0.4 D=5 E=5.2 F=5.4'],
            "cues": [
                (226.1, 241.13, 'B and C move to H; remaining scores are negative.'),
                (241.71, 256.76, 'Final split: H equals A,B,C and G equals D,E,F.')
            ],
        },
        {
            "id": 'advantages', "start": 257.9, "end": 291.82,
            "slide": ['Advantages and limitations', 'Trade-offs of hierarchical clustering'],
            "cues": [
                (258.51, 274.25, 'Advantages: no K needed, nested, interpretable.'),
                (274.86, 290.6, 'Limitations: greedy, scaling, O of N squared.')
            ],
        },
        {
            "id": 'summary', "start": 291.82, "end": 317.99,
            "slide": ['Summary', 'Key ideas'],
            "cues": [
                (292.41, 304.31, 'Bottom-up merges versus top-down splits.'),
                (304.9, 316.8, 'Linkage choice changes the whole hierarchy.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
