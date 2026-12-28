VIDEO = {
    "key": "video3",
    "comp": "KernelRegression",
    "filename": "03-kernel-regression-en",
    "narration_slug": "03-kernel-regression",
    "title_en": "Kernel Regression: Kernel Ridge Regression",
    "title_fa": "Kernel Regression: Kernel Ridge Regression",
    "thumb_time": 60,
    "course_url": "https://fum-cs.github.io/mfds/notebooks/learning/Kernel-Regression.html",
    "source_url": "https://github.com/fum-cs/mfds/blob/main/notebooks/learning/Kernel-Regression.ipynb",
    "tags": ["kernel regression", "kernel ridge regression", "dual formulation", "RBF kernel"],
    "objectives": [
        "Formulate linear regression in feature space.",
        "Derive the dual representation.",
        "Define the kernel matrix and training predictions.",
        "Solve unregularized kernel regression.",
        "Derive Kernel Ridge Regression.",
        "Predict for new observations.",
        "Run a reproducible experiment.",
        "Discuss computational considerations.",
    ],
    "description_en": "An instructional video on Kernel Ridge Regression: derivation, regularization, prediction, experiment.",
    "description_fa": "Kernel Regression: Kernel Ridge Regression.",
    "attribution": "Course material: MFDS, Ferdowsi University of Mashhad; instructor Mahmood Amintoosi.",
    "narration_en": [
        ("title", "Kernel Ridge Regression performs regularized regression in an implicit feature space. We derive the dual solution and show how regularization controls complexity. This video completes the kernel methods sequence."),
        ("motivation", "Linear regression assumes a linear relationship. Real data is often nonlinear. We map inputs to a feature space where the relationship becomes linear. The model is f of x equals w transpose phi of x. The challenge is that phi may be high or infinite dimensional."),
        ("featuremodel", "In feature space, linear regression minimizes the sum of squared errors between y i and w transpose phi of x i. The primal solution needs phi explicitly. We instead use the dual formulation, which expresses w as a linear combination of the training feature vectors."),
        ("dual", "Because the solution lies in the span of the training points, w equals the sum of alpha i phi of x i. Then f of x equals the sum of alpha i times the inner product phi of x i transpose phi of x, which is the sum of alpha i K of x i and x. The prediction is a weighted sum of kernel similarities to training points."),
        ("kernelmatrix", "Define the kernel matrix K with entries K of x i x j. Training predictions are K alpha. The matrix has size n by n. K alpha gives the vector of fitted values. This links the coefficients to the data through kernel evaluations only."),
        ("unregularized", "The unregularized least squares objective is the norm of y minus K alpha squared. For an invertible K, the solution is alpha equals K inverse y. This interpolates the training data exactly. If K is singular, use the pseudoinverse. Exact interpolation holds only under invertibility and without regularization."),
        ("krr", "Unregularized solutions can overfit and be ill-conditioned. Kernel Ridge Regression adds a penalty lambda alpha transpose K alpha. The objective is the norm of y minus K alpha squared plus lambda alpha transpose K alpha. Differentiating gives alpha equals K plus lambda I inverse y. Lambda controls smoothness and numerical stability."),
        ("prediction", "For a new point x star, form the vector k star of kernel evaluations between x star and each training point. The prediction is k star transpose alpha. Only kernel evaluations are needed; no explicit feature vector is constructed."),
        ("experiment", "We use a sine function with noise. We fit kernel ridge regression with an RBF kernel. We vary the regularization lambda and the kernel gamma. We plot the fitted curve against the true function and report test error. Random seeds ensure reproducibility."),
        ("computational", "Kernel methods build an n by n kernel matrix, costing O of n squared memory and O of n cubed to solve. The dual formulation is necessary for nonlinear kernels. Primal is preferred when n is large and d is small. Kernel methods become expensive as n grows."),
        ("summary", "Kernel Ridge Regression uses kernel evaluations to perform regularized regression in an implicit feature space. It avoids explicit feature vectors while controlling complexity through regularization."),
    ],
    "narration_fa": [],
    "scenes": [
        {
            "id": 'title', "start": 0.0, "end": 13.31,
            "slide": ['Kernel Regression: Kernel Ridge Regression', 'Regularized regression in feature space'],
            "cues": [
                (1.33, 6.65, 'Kernel Ridge Regression in feature space.'),
                (7.32, 12.64, 'Derivation and regularization.')
            ],
        },
        {
            "id": 'motivation', "start": 13.31, "end": 29.68,
            "slide": ['Motivation', 'Nonlinear regression'],
            "cues": [
                (13.96, 21.17, 'Linear models cannot capture nonlinear patterns.'),
                (21.82, 29.03, 'Map to a feature space.')
            ],
        },
        {
            "id": 'featuremodel', "start": 29.68, "end": 47.16,
            "slide": ['Feature-space model', 'f(x)=w^T phi(x)'],
            "cues": [
                (30.38, 38.07, 'Linear in feature space.'),
                (38.77, 46.46, 'Primal needs explicit phi.')
            ],
        },
        {
            "id": 'dual', "start": 47.16, "end": 67.65,
            "slide": ['Dual representation', 'Weights as combination'],
            "cues": [
                (47.98, 57.0, 'w is a combination of training points.'),
                (57.82, 66.83, 'Prediction uses kernel evaluations.')
            ],
        },
        {
            "id": 'kernelmatrix', "start": 67.65, "end": 82.73,
            "slide": ['Kernel matrix', 'K alpha = y-hat'],
            "cues": [
                (68.25, 74.89, 'K entries are kernel evaluations.'),
                (75.49, 82.13, 'Training predictions are K alpha.')
            ],
        },
        {
            "id": 'unregularized', "start": 82.73, "end": 103.26,
            "slide": ['Unregularized solution', 'alpha = K^{-1} y'],
            "cues": [
                (83.41, 91.63, 'Least squares gives alpha = K inverse y.'),
                (92.31, 102.57, 'Exact interpolation under invertibility.')
            ],
        },
        {
            "id": 'krr', "start": 103.26, "end": 124.83,
            "slide": ['Kernel Ridge Regression', 'alpha = (K+lambda I)^-1 y'],
            "cues": [
                (103.98, 112.61, 'Regularized objective.'),
                (113.33, 124.11, 'Lambda controls smoothness.')
            ],
        },
        {
            "id": 'prediction', "start": 124.83, "end": 140.43,
            "slide": ['Prediction', 'k_star^T alpha'],
            "cues": [
                (125.45, 132.32, 'For new point x star.'),
                (132.94, 139.8, 'Only kernel evaluations.')
            ],
        },
        {
            "id": 'experiment', "start": 140.43, "end": 156.06,
            "slide": ['Experiment', 'Sine with noise'],
            "cues": [
                (140.95, 147.2, 'Fit and vary lambda and gamma.'),
                (147.72, 155.54, 'Plot fitted curve and error.')
            ],
        },
        {
            "id": 'computational', "start": 156.06, "end": 172.65,
            "slide": ['Computational considerations', 'Cost and memory'],
            "cues": [
                (156.72, 164.02, 'O(n^2) memory, O(n^3) solve.'),
                (164.69, 171.99, 'Dual versus primal.')
            ],
        },
        {
            "id": 'summary', "start": 172.65, "end": 185.56,
            "slide": ['Summary', 'Key idea'],
            "cues": [
                (173.17, 178.85, 'Regularized regression in implicit space.'),
                (179.36, 185.05, 'Kernels avoid explicit features.')
            ],
        },
    ],
}

VIDEOS = [VIDEO]
