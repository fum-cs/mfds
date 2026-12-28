VIDEO = {
    "key": "video2",
    "comp": "KernelKmeans",
    "filename": "02-kernel-kmeans-en",
    "narration_slug": "02-kernel-kmeans",
    "title_en": "Kernel K-means Clustering",
    "title_fa": "Kernel K-means Clustering",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/learning/Kernel-Trick.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/learning/Kernel-Trick.md",
    "tags": ["kernel k-means", "clustering", "feature space", "RBF kernel"],
    "objectives": [
        "Explain why ordinary K-means fails on nonlinear clusters.",
        "Define the feature-space centroid.",
        "Derive the Kernel K-means distance formula.",
        "State the Kernel K-means objective.",
        "Present the complete algorithm with pseudocode.",
        "Discuss empty-cluster handling and initialization.",
        "Run a nonlinear clustering experiment.",
        "Discuss practical considerations.",
    ],
    "description_en": "An instructional video on Kernel K-means: motivation, derivation, algorithm, experiment, and practice.",
    "description_fa": "Kernel K-means Clustering.",
    "attribution": "Course material: MFDS, Ferdowsi University of Mashhad; instructor Mahmood Amintoosi.",
    "narration_en": [
        ("title", "Kernel K-means extends K-means to feature space. It can find clusters with nonlinear boundaries by using kernel evaluations instead of explicit feature vectors. In this video we derive the algorithm and run an experiment."),
        ("motivation", "Ordinary K-means minimizes the sum of squared distances to centroids. It partitions the plane into convex regions, so it fails on nonlinear structures such as concentric circles. The objective relies on Euclidean distance, so more iterations or better initialization cannot fix this. We need to measure similarity in a feature space."),
        ("kmeansreview", "Recall standard K-means. Initialize K centroids. Assign each point to the nearest centroid. Update each centroid as the mean of its points. Repeat until stable. The objective is the sum over clusters of the sum of squared distances to the centroid. Kernel K-means keeps this objective but evaluates it in feature space."),
        ("kernelidea", "We map each point x to phi of x in feature space. The centroid of cluster C k in feature space is the mean of phi of x i over the cluster. We never compute this centroid explicitly. Instead we express distances using the kernel K of x and z equals phi of x transpose phi of z."),
        ("derivation", "The squared distance from phi of x j to the centroid is the norm squared of phi of x j minus two times the inner product with the centroid plus the norm squared of the centroid. Substituting the centroid definition gives three terms: K of x j x j, minus two over n k times the sum of K of x j x i over the cluster, plus one over n k squared times the double sum of K over cluster pairs. The term K of x j x j is independent of the candidate cluster, so it can be omitted when comparing clusters, but it remains in the full distance."),
        ("objective", "The objective is the sum over clusters and points of this squared distance. It measures within-cluster compactness in feature space. Minimizing it groups points that are close in the implicit feature space."),
        ("algorithm", "The algorithm: choose K and a kernel. Initialize assignments. Compute cluster statistics from kernel evaluations. Compute each point's distance to each cluster using the derived formula. Assign to the nearest cluster. Update membership. Repeat until stable. Use a precomputed kernel matrix. Handle empty clusters by reinitializing. The result is generally a local optimum, sensitive to initialization."),
        ("experiment", "We generate concentric circles. Ordinary K-means on raw coordinates fails. Kernel K-means with an RBF kernel recovers the rings. We display both results side by side and show how the RBF gamma affects the outcome. Random seeds make the experiment reproducible."),
        ("practical", "Practical issues: choosing K, selecting the kernel and its parameters, initialization sensitivity, memory for the n by n kernel matrix, and computational cost. A suitable kernel and gamma are essential. Kernel K-means can be expensive for large datasets. It does not guarantee a global optimum."),
        ("summary", "Kernel K-means clusters according to distances in an implicit feature space, using kernel evaluations instead of explicit transformations. The distance formula and the algorithm follow directly from the feature-space centroid."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 14.21,
            "slide": ['Kernel K-means Clustering', 'Clustering in feature space'],
            "cues": [
                (1.42, 7.11, 'Kernel K-means extends K-means to feature space.'),
                (7.82, 13.5, 'It finds nonlinear cluster boundaries.')
            ],
        },
        {
            "id": 'motivation', "start": 14.21, "end": 34.4,
            "slide": ['Motivation', 'Ordinary K-means fails'],
            "cues": [
                (15.02, 23.9, 'K-means partitions into convex regions.'),
                (24.71, 33.59, 'It fails on concentric circles.')
            ],
        },
        {
            "id": 'kmeansreview', "start": 34.4, "end": 54.66,
            "slide": ['Review of K-means', 'Objective and steps'],
            "cues": [
                (35.21, 44.13, 'Minimize sum of squared distances.'),
                (44.94, 53.85, 'Assign and update until stable.')
            ],
        },
        {
            "id": 'kernelidea', "start": 54.66, "end": 73.16,
            "slide": ['Central idea', 'Feature-space centroid'],
            "cues": [
                (55.4, 63.54, 'Cluster in feature space.'),
                (64.28, 72.42, 'Centroid need not be constructed.')
            ],
        },
        {
            "id": 'derivation', "start": 73.16, "end": 107.1,
            "slide": ['Derivation', 'Distance formula'],
            "cues": [
                (74.29, 87.87, 'Expand the squared norm.'),
                (89.0, 105.97, 'Express all terms with the kernel.')
            ],
        },
        {
            "id": 'objective', "start": 107.1, "end": 119.88,
            "slide": ['Objective', 'Within-cluster compactness'],
            "cues": [
                (107.61, 113.24, 'Sum of squared distances in feature space.'),
                (113.75, 119.37, 'Compactness in implicit space.')
            ],
        },
        {
            "id": 'algorithm', "start": 119.88, "end": 145.0,
            "slide": ['Algorithm', 'Step by step'],
            "cues": [
                (120.72, 130.77, 'Initialize, compute, assign, update.'),
                (131.6, 144.16, 'Handle empty clusters and stopping.')
            ],
        },
        {
            "id": 'experiment', "start": 145.0, "end": 161.87,
            "slide": ['Experiment', 'Concentric circles'],
            "cues": [
                (145.56, 152.31, 'K-means fails; kernel K-means recovers rings.'),
                (152.87, 161.31, 'RBF gamma affects the result.')
            ],
        },
        {
            "id": 'practical', "start": 161.87, "end": 181.98,
            "slide": ['Practical considerations', 'Parameters and cost'],
            "cues": [
                (162.54, 170.58, 'Kernel and gamma selection.'),
                (171.26, 181.31, 'Memory and computational cost.')
            ],
        },
        {
            "id": 'summary', "start": 181.98, "end": 196.34,
            "slide": ['Summary', 'Key idea'],
            "cues": [
                (182.55, 188.87, 'Clustering in implicit feature space.'),
                (189.45, 195.77, 'Kernel evaluations replace transformations.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
