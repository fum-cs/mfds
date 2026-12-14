# Practical 4: PCA, LDA, and Image Compression with the SVD

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook in three parts: **PCA by hand** on a small matrix, **LDA against PCA** on two overlapping groups, and **image compression** with the truncated SVD. The three parts share one idea: a few orthogonal directions carry most of the information, and the question is which directions and how many.

### Related pages

* [Low-rank matrix approximation](../linear-algebra/Low-Rank-Matrix-Approximation.ipynb)
* [PCA, Part 1](../linear-algebra/PCA-Part1.ipynb)
* [PCA, Part 2](../linear-algebra/PCA-Part2.ipynb)
* [Linear discriminant analysis](../linear-algebra/LDA.ipynb)
* [SVD for image compression](../high-dimensional-spaces/SVD-Image-Compression.ipynb)

## Data

Parts 1 and 2 use small synthetic data that you make with a fixed seed. Part 3 uses one grayscale photograph and, at the end, its colour version.

---

## Part 1: PCA by hand and with NumPy

1. Build a data matrix $\mathbf{X}$ with `n = 200` rows and `d = 4` columns from a fixed seed, as in the appendix of the image compression page.
2. Center the columns to get $\mathbf{Z}$. Compute the covariance matrix $\mathbf{C} = \frac{1}{n}\mathbf{Z}^T\mathbf{Z}$.
3. Compute the eigenvalues and eigenvectors of $\mathbf{C}$ with `np.linalg.eigh`, sorted in decreasing order. Report the fraction of variance of each component and the cumulative fraction.
4. Repeat the same steps with the SVD of $\mathbf{Z}$. Check with numbers that the right singular vectors and the principal directions agree up to sign, and that $\lambda_i = \sigma_i^2/n$.
5. Repeat with `sklearn.decomposition.PCA` on `X`. Compare `explained_variance_ratio_` with your values.
6. Project the data on the first two components and reconstruct it from those two. Report the relative reconstruction error, and compare it with the number of components that reaches 95% of the variance.

**Question:** with the same data, do you get the same principal directions by the two routes? What changes if you forget to center?

---

## Part 2: LDA and PCA on two groups

1. Make two Gaussian groups of 200 points each, both elongated along the same diagonal, with centres displaced in a nearly perpendicular direction. Use the data set of the LDA page as a model.
2. Run PCA and take the first component. Project both groups on it and draw a histogram of the two classes.
3. Run two-class LDA. Give the within-class scatter $\mathbf{S}_W$, the between-class scatter $\mathbf{S}_B$, and the direction that solves the generalized eigenvalue problem. Project on it and draw the histogram again.
4. Classify with the nearest projected mean in both cases. Report the test accuracy of PCA and of LDA.
5. Change the distance between the centres from small to large. Plot both accuracies against that distance.
6. Rotate the elongation of the groups by 45 degrees and repeat. In which case does PCA fail and LDA still work?

**Question:** why can the direction of largest variance be a bad direction for classification? Answer with the two histograms.

---

## Part 3: Compression of one image

1. Load one grayscale photograph and scale it to `[0, 1]`. Report its shape and the number of stored pixel values.
2. Write `compress_svd(image, k)` with the reduced SVD, and rebuild the rank-$k$ approximation.
3. For `k = 5, 20, 50, 100`, show the reconstruction and report the relative Frobenius error.
4. Check the Eckart–Young identity: compare $\|A-A_k\|_F$ with $\sqrt{\sum_{i>k}\sigma_i^2}$ and $\|A-A_k\|_2$ with $\sigma_{k+1}$.
5. Make the table of `k`, storage ratio $k(m+n+1)/mn$, relative error and retained energy. Find the largest `k` for which the model is still smaller than the image.
6. Compress the colour version channel by channel with `k = 5, 20, 50`. Report the storage ratio and the error, and compare with the grayscale result.
7. (Optional) Repeat with blocks of `32×32` pixels and explain the change in the error.

**Question:** the error of the rank-$k$ model comes from the tail of the singular value spectrum. Which image in your experiments has the faster decaying spectrum, and why?

---

## Report questions

1. In Part 1, at which `k` does the cumulative variance pass 95%? What is the reconstruction error at that `k`?
2. In Part 2, what is the accuracy of PCA and of LDA at the smallest centre distance? Give both numbers.
3. In Part 3, what is the compression factor at `k = 20`? Is the file smaller in bytes? Say why or why not.
4. Which quantity did you have to compute twice to be sure of the result, and how did the two values differ?

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 30% | Correct eigen and SVD route, matching numbers, comparison with `sklearn` |
| Part 2 | 30% | Correct scatters, both projections and histograms, accuracy curve |
| Part 3 | 30% | Reconstructions, Eckart–Young check, storage table, colour part |
| Report | 10% | Short numeric answers |

## Practical notes

* Set `np.random.seed` or `random_state` everywhere, so that the tables can be checked.
* Use `np.linalg.eigh` for symmetric matrices, not `np.linalg.eig`.
* In Part 3, keep the same image and the same `k` values for every run, and print the shape once.
