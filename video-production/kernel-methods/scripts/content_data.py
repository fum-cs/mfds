VIDEO = {
    "key": "video1",
    "comp": "KernelMethods",
    "filename": "01-kernel-methods-en",
    "narration_slug": "01-kernel-methods",
    "title_en": "Kernel Methods: Feature Maps and the Kernel Trick",
    "title_fa": "Kernel Methods: Feature Maps and the Kernel Trick",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/learning/Kernel-Trick.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/learning/Kernel-Trick.md",
    "tags": ["kernel methods", "kernel trick", "feature map", "RBF kernel", "Gram matrix", "Mercer theorem"],
    "objectives": [
        "Explain why linear models can be inadequate for nonlinear patterns.",
        "Define a feature map from input space to feature space.",
        "State the kernel trick and the kernel function.",
        "List common kernels and their parameters.",
        "Define the Gram matrix and positive semidefiniteness.",
        "State Mercer's theorem precisely.",
        "Compute distances and norms in feature space using kernels.",
        "Explain kernelization of algorithms.",
    ],
    "description_en": (
        "An instructional video on kernel methods: motivation, feature maps, the kernel trick, "
        "common kernels, the Gram matrix, Mercer's theorem, operations in feature space, and kernelization."
    ),
    "description_fa": "Kernel Methods: Feature Maps and the Kernel Trick.",
    "attribution": (
        "Course material: MFDS (Mathematical Foundations of Data Science), Department of Computer Science, "
        "Ferdowsi University of Mashhad; instructor Mahmood Amintoosi. Source: Kernel-Trick.md. "
        "Repository notice states CC0 licensing."
    ),
    "narration_en": [
        ("title", "Kernel methods let linear algorithms work on nonlinear data. The key idea is the kernel trick: instead of transforming data into a high-dimensional feature space explicitly, we compute inner products in that space directly. In this video we build the idea from motivation to Mercer's theorem."),
        ("motivation", "Many machine learning algorithms rely on linear relationships. A linear model finds a hyperplane decision boundary. If the data has a nonlinear structure, such as concentric circles or the XOR pattern, no single hyperplane can separate the classes in the original input space. We need a way to handle nonlinearity without abandoning linear methods."),
        ("featuremap", "We introduce a feature map phi from the input space X to a feature space F. The map can raise the dimension, sometimes to infinity. A simple example is phi of x equals x and x squared. In the new space, a nonlinear relationship in the original space can become linear. The feature space is where the linear model actually operates."),
        ("kerneltrick", "Linear algorithms often need only inner products between data points. In feature space these inner products are phi of x transpose phi of z. Computing phi explicitly can be expensive or impossible. The kernel trick defines a kernel function K of x and z that equals that inner product, computed directly from x and z. We replace every dot product in the algorithm with a kernel evaluation."),
        ("kernels", "Common kernels include the linear kernel K equals x transpose z, the polynomial kernel K equals gamma x transpose z plus c to the power d, and the Gaussian RBF kernel K equals exp of minus gamma norm x minus z squared. For the Gaussian, gamma equals one over two sigma squared. Changing parameters changes the notion of similarity and the induced feature space."),
        ("gram", "For a dataset, the Gram matrix K has entries K sub i j equals K of x i and x j. It is symmetric for symmetric kernels. Its diagonal gives squared norms in feature space. A valid kernel must yield a positive semidefinite Gram matrix: c transpose K c is at least zero for every vector c. This condition is necessary and sufficient for the finite case."),
        ("mercer", "Mercer's theorem characterizes valid kernels on a compact domain. The classical theorem requires continuity and positive semidefiniteness of the Gram matrix for every finite set. In machine learning we often use the simpler finite criterion. The two are related but not identical: the finite criterion is necessary, and for the kernels we use it is also sufficient in practice."),
        ("operations", "Using kernels we can compute inner products, squared norms, and distances in feature space without phi. The squared distance between phi of x and phi of z is K of x x plus K of z z minus two K of x z. We can also compute the feature-space mean and centering. This identity is the basis for many kernel algorithms."),
        ("kernelization", "An algorithm can be kernelized when its computations can be written in terms of inner products. Examples include kernel PCA, kernel ridge regression, and kernel K-means. We do not explain them here; they are the topics of the next videos. The principle is: replace dot products with kernel evaluations."),
        ("summary", "A kernel lets an algorithm behave as if it used a high-dimensional feature representation, without constructing that representation. The kernel function computes inner products directly. Validity is governed by positive semidefiniteness and Mercer's theorem. This foundation supports kernel K-means and kernel ridge regression."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 17.92,
            "slide": ['Kernel Methods: Feature Maps and the Kernel Trick', 'Feature maps and the kernel trick'],
            "cues": [
                (1.79, 8.96, 'Kernel methods let linear algorithms work on nonlinear data.'),
                (9.85, 17.02, "We build the idea from motivation to Mercer's theorem.")
            ],
        },
        {
            "id": 'motivation', "start": 17.92, "end": 39.35,
            "slide": ['Motivation: limitations of linear models', 'Why linear models fail'],
            "cues": [
                (18.78, 28.21, 'Linear models find a hyperplane boundary.'),
                (29.07, 38.5, 'Nonlinear structures need a different representation.')
            ],
        },
        {
            "id": 'featuremap', "start": 39.35, "end": 59.75,
            "slide": ['Feature maps', 'Mapping to feature space'],
            "cues": [
                (40.17, 49.14, 'A feature map sends X to a feature space F.'),
                (49.96, 58.93, 'Nonlinear relations can become linear there.')
            ],
        },
        {
            "id": 'kerneltrick', "start": 59.75, "end": 84.16,
            "slide": ['The Kernel Trick', 'Implicit computation'],
            "cues": [
                (60.73, 71.46, 'Algorithms need inner products, not vectors.'),
                (72.44, 83.18, 'K computes the inner product directly.')
            ],
        },
        {
            "id": 'kernels', "start": 84.16, "end": 107.99,
            "slide": ['Common kernel functions', 'Linear, polynomial, RBF'],
            "cues": [
                (85.11, 95.6, 'Linear, polynomial, and Gaussian RBF kernels.'),
                (96.55, 107.03, 'Parameters control similarity and flexibility.')
            ],
        },
        {
            "id": 'gram', "start": 107.99, "end": 132.11,
            "slide": ['Gram matrix', 'Similarity matrix'],
            "cues": [
                (108.95, 119.57, 'K sub i j equals K of x i and x j.'),
                (120.53, 131.14, 'Positive semidefiniteness is required.')
            ],
        },
        {
            "id": 'mercer', "start": 132.11, "end": 155.54,
            "slide": ["Mercer's theorem", 'Validity of kernels'],
            "cues": [
                (133.05, 143.36, 'Mercer characterizes valid kernels.'),
                (144.29, 154.6, 'Finite criterion versus classical theorem.')
            ],
        },
        {
            "id": 'operations', "start": 155.54, "end": 176.54,
            "slide": ['Operations in feature space', 'Distances and norms'],
            "cues": [
                (156.38, 165.62, 'Distance formula using only kernels.'),
                (166.46, 175.7, 'Mean and centering via kernels.')
            ],
        },
        {
            "id": 'kernelization', "start": 176.54, "end": 195.88,
            "slide": ['Kernelization of algorithms', 'Principle'],
            "cues": [
                (177.31, 185.83, 'Kernelize when computations use inner products.'),
                (186.6, 195.11, 'Examples: KPCA, KRR, K-means.')
            ],
        },
        {
            "id": 'summary', "start": 195.88, "end": 215.08,
            "slide": ['Summary', 'Key idea'],
            "cues": [
                (196.65, 205.1, 'Kernels mimic high-dimensional features.'),
                (205.87, 214.32, 'Validity via positive semidefiniteness.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
