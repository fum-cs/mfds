# English narration script — Video 3: Kernel Regression: Kernel Ridge Regression

- **Video:** 3
- **Title:** Kernel Regression: Kernel Ridge Regression
- **Language:** English
- **Total duration:** 3:06 (186 s)

Timings follow the final scene timeline.

## Scene 1 — `title` — Kernel Regression: Kernel Ridge Regression

**Approx. time:** 0:00–0:13 (0.0–13.31 s, 13.31 s)

Kernel Ridge Regression performs regularized regression in an implicit feature space. We derive the dual solution and show how regularization controls complexity. This video completes the kernel methods sequence.

## Scene 2 — `motivation` — Motivation

**Approx. time:** 0:13–0:30 (13.31–29.68 s, 16.369999999999997 s)

Linear regression assumes a linear relationship. Real data is often nonlinear. We map inputs to a feature space where the relationship becomes linear. The model is f of x equals w transpose phi of x. The challenge is that phi may be high or infinite dimensional.

## Scene 3 — `featuremodel` — Feature-space model

**Approx. time:** 0:30–0:47 (29.68–47.16 s, 17.479999999999997 s)

In feature space, linear regression minimizes the sum of squared errors between y i and w transpose phi of x i. The primal solution needs phi explicitly. We instead use the dual formulation, which expresses w as a linear combination of the training feature vectors.

## Scene 4 — `dual` — Dual representation

**Approx. time:** 0:47–1:08 (47.16–67.65 s, 20.49000000000001 s)

Because the solution lies in the span of the training points, w equals the sum of alpha i phi of x i. Then f of x equals the sum of alpha i times the inner product phi of x i transpose phi of x, which is the sum of alpha i K of x i and x. The prediction is a weighted sum of kernel similarities to training points.

## Scene 5 — `kernelmatrix` — Kernel matrix

**Approx. time:** 1:08–1:23 (67.65–82.73 s, 15.079999999999998 s)

Define the kernel matrix K with entries K of x i x j. Training predictions are K alpha. The matrix has size n by n. K alpha gives the vector of fitted values. This links the coefficients to the data through kernel evaluations only.

## Scene 6 — `unregularized` — Unregularized solution

**Approx. time:** 1:23–1:43 (82.73–103.26 s, 20.53 s)

The unregularized least squares objective is the norm of y minus K alpha squared. For an invertible K, the solution is alpha equals K inverse y. This interpolates the training data exactly. If K is singular, use the pseudoinverse. Exact interpolation holds only under invertibility and without regularization.

## Scene 7 — `krr` — Kernel Ridge Regression

**Approx. time:** 1:43–2:05 (103.26–124.83 s, 21.569999999999993 s)

Unregularized solutions can overfit and be ill-conditioned. Kernel Ridge Regression adds a penalty lambda alpha transpose K alpha. The objective is the norm of y minus K alpha squared plus lambda alpha transpose K alpha. Differentiating gives alpha equals K plus lambda I inverse y. Lambda controls smoothness and numerical stability.

## Scene 8 — `prediction` — Prediction

**Approx. time:** 2:05–2:20 (124.83–140.43 s, 15.600000000000009 s)

For a new point x star, form the vector k star of kernel evaluations between x star and each training point. The prediction is k star transpose alpha. Only kernel evaluations are needed; no explicit feature vector is constructed.

## Scene 9 — `experiment` — Experiment

**Approx. time:** 2:20–2:36 (140.43–156.06 s, 15.629999999999995 s)

We use a sine function with noise. We fit kernel ridge regression with an RBF kernel. We vary the regularization lambda and the kernel gamma. We plot the fitted curve against the true function and report test error. Random seeds ensure reproducibility.

## Scene 10 — `computational` — Computational considerations

**Approx. time:** 2:36–2:53 (156.06–172.65 s, 16.590000000000003 s)

Kernel methods build an n by n kernel matrix, costing O of n squared memory and O of n cubed to solve. The dual formulation is necessary for nonlinear kernels. Primal is preferred when n is large and d is small. Kernel methods become expensive as n grows.

## Scene 11 — `summary` — Summary

**Approx. time:** 2:53–3:06 (172.65–185.56 s, 12.909999999999997 s)

Kernel Ridge Regression uses kernel evaluations to perform regularized regression in an implicit feature space. It avoids explicit feature vectors while controlling complexity through regularization.

