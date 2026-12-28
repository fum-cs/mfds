# Kernel Regression: Kernel Ridge Regression (03-kernel-regression-en)

## Scene `title` (0.0–13.31 s)

**Slide text**

- Kernel Regression: Kernel Ridge Regression
- Regularized regression in feature space

**English subtitles**

- `001.3–006.7` Kernel Ridge Regression in feature space.
- `007.3–012.6` Derivation and regularization.

## Scene `motivation` (13.31–29.68 s)

**Slide text**

- Motivation
- Nonlinear regression

**English subtitles**

- `014.0–021.2` Linear models cannot capture nonlinear patterns.
- `021.8–029.0` Map to a feature space.

## Scene `featuremodel` (29.68–47.16 s)

**Slide text**

- Feature-space model
- f(x)=w^T phi(x)

**English subtitles**

- `030.4–038.1` Linear in feature space.
- `038.8–046.5` Primal needs explicit phi.

## Scene `dual` (47.16–67.65 s)

**Slide text**

- Dual representation
- Weights as combination

**English subtitles**

- `048.0–057.0` w is a combination of training points.
- `057.8–066.8` Prediction uses kernel evaluations.

## Scene `kernelmatrix` (67.65–82.73 s)

**Slide text**

- Kernel matrix
- K alpha = y-hat

**English subtitles**

- `068.2–074.9` K entries are kernel evaluations.
- `075.5–082.1` Training predictions are K alpha.

## Scene `unregularized` (82.73–103.26 s)

**Slide text**

- Unregularized solution
- alpha = K^{-1} y

**English subtitles**

- `083.4–091.6` Least squares gives alpha = K inverse y.
- `092.3–102.6` Exact interpolation under invertibility.

## Scene `krr` (103.26–124.83 s)

**Slide text**

- Kernel Ridge Regression
- alpha = (K+lambda I)^-1 y

**English subtitles**

- `104.0–112.6` Regularized objective.
- `113.3–124.1` Lambda controls smoothness.

## Scene `prediction` (124.83–140.43 s)

**Slide text**

- Prediction
- k_star^T alpha

**English subtitles**

- `125.5–132.3` For new point x star.
- `132.9–139.8` Only kernel evaluations.

## Scene `experiment` (140.43–156.06 s)

**Slide text**

- Experiment
- Sine with noise

**English subtitles**

- `140.9–147.2` Fit and vary lambda and gamma.
- `147.7–155.5` Plot fitted curve and error.

## Scene `computational` (156.06–172.65 s)

**Slide text**

- Computational considerations
- Cost and memory

**English subtitles**

- `156.7–164.0` O(n^2) memory, O(n^3) solve.
- `164.7–172.0` Dual versus primal.

## Scene `summary` (172.65–185.56 s)

**Slide text**

- Summary
- Key idea

**English subtitles**

- `173.2–178.8` Regularized regression in implicit space.
- `179.4–185.1` Kernels avoid explicit features.

