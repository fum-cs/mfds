# Practical 6: Eigenfaces — Dimensionality Reduction, PCA and LDA for Classification

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook in two parts on real faces, starting from the *Eigenfaces* example of the PCA page. **Part 1** measures how the number of dimensions changes the accuracy of an 8-class face classifier and finds the best `k`. **Part 2** compares PCA and LDA **at the same `k`**: for every `k` up to `C - 1 = 7` both give a `k`-dimensional representation, and only the projector changes — same split, same nearest-mean rule.

### Related pages

* [PCA, Part 1 — the Eigenfaces example](../linear-algebra/PCA-Part1.ipynb)
* [PCA, Part 2](../linear-algebra/PCA-Part2.ipynb)
* [Linear discriminant analysis](../linear-algebra/LDA.ipynb)
* [Nearest-centroid classification and Voronoi diagrams](../high-dimensional-spaces/Appendix-Nearest-Centroid-and-Voronoi.md)
* [kNN classification and evaluation](../high-dimensional-spaces/kNN-Classification-Evaluation.ipynb)

## Data

`fetch_lfw_people(min_faces_per_person=60)` from scikit-learn (Labeled Faces in the Wild): 1348 grayscale faces of 8 people, each image 62×47 = 2914 pixels. The first download is about 200 MB. All 8 classes are used; they are unbalanced — George W Bush has several times as many images as Junichiro Koizumi. No other data set may be used.

---

## Part 1: The effect of dimensionality reduction on classification

1. Load the data set as in the Eigenfaces section of the PCA page. Print the number of images per class and the shape of `data`, and show one sample image of each of the 8 people.
2. Split into train and test with `stratify`, `test_size=0.3` and `random_state=42`. Baseline: fit a nearest-centroid classifier on the raw 2914 pixels and report the test accuracy.
3. Fit `PCA` on the **training set only**. Draw the cumulative explained variance and report the number of components `k` that reaches 95% of the variance.
4. For `k = 2, 5, 10, 20, 50, 100, 150`, transform train and test, classify with the same nearest-mean rule, and build one table with `k`, retained variance and test accuracy. Plot accuracy against `k` and mark the best value `k*` on the plot.
5. Show the first 15 eigenfaces. Reconstruct one test image at `k*` and report the relative reconstruction error $\|x-\hat{x}\|/\|x\|$.

**Question:** the retained variance grows with `k`, but the accuracy stops growing. What does the extra variance after the plateau consist of, and why does it not help the classifier?

---

## Part 2: PCA against LDA at the same k

Every step uses the same split as Part 1 and the same nearest-projected-mean rule; only the projector changes. With 8 classes, LDA can produce up to `C - 1 = 7` directions, so both methods can be compared for `k = 1, …, 7`.

1. **How many directions?** Fit eight-class LDA on the raw 2914 pixels (default `svd` solver). Report `rank(S_W)` next to `n_train` and `d = 2914`, and say why `np.linalg.inv(S_W)` is useless here. How many discriminant directions can LDA give, and why?
2. **Same k, two projectors.** For `k = 1, …, 7` compute the test accuracy of PCA-k and of LDA-k (`n_components=k`). One table with both columns, and both curves in one figure — add the PCA curve up to `k = 150` in grey for context. For which `k` does LDA win, and by how much?
3. **The same picture at k = 2.** Draw the test set in the PCA-2 plane and in the LDA-2 plane side by side, 8 colours, one subplot per method. Add Fisher's ratio $J(\mathbf{w}) = \mathbf{w}^T\mathbf{S}_B\mathbf{w} / \mathbf{w}^T\mathbf{S}_W\mathbf{w}$ (with $\mathbf{w}$ normalized) for PC1 and for LDA-1 to the table of step 2. Which representation separates the classes, and do the Fisher ratios agree with the picture?
4. **At the best k of Part 1.** One table with three test accuracies at `k*`: PCA(`k*`) alone, PCA(`k*`) → LDA(7) — the classical *Fisherfaces* pipeline — and LDA(7) on the raw pixels. Which wins at `k*`, and by how much?

**Question:** at the same `k`, what did the labels buy? Answer with the curves of step 2 and the picture of step 3. Then: why does the LDA curve stop at 7 while PCA continues, and what does the PCA → LDA pipeline of step 4 fix?

---

## Report questions

1. What is the baseline accuracy on the raw pixels, and what are `k*` and the `k` of 95% variance? Are they the same?
2. At `k = 2`: give the two accuracies (PCA-2, LDA-2) and the two Fisher ratios. Which direction is the better separator?
3. At `k*`: give the three accuracies (PCA alone, PCA → LDA, LDA alone). Which wins, and by how much?

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 45% | Correct split and baseline, variance curve, accuracy-vs-`k` table and plot with `k*`, eigenfaces, reconstruction error |
| Part 2 | 45% | Rank argument, same-`k` table and curves, the two `k = 2` scatter plots, Fisher ratios, the three accuracies at `k*` |
| Report | 10% | Short numeric answers |

## Submission

Submit **one Jupyter notebook** (`.ipynb`) on the virtual campus `vu.um.ac.ir`. The deadline is announced on that site. The notebook must run end-to-end from the fixed seeds and contain every table and figure asked above; no other file is accepted.

## Practical notes

* Fit PCA on the training set only and then `transform` the test set. Fitting on all the data leaks the test set into the components and the accuracy becomes meaningless.
* LDA gives at most `n_classes - 1 = 7` directions; asking for more is an error. Its default `svd` solver works when `d > n` — that is why $\mathbf{S}_W$ must never be inverted by hand. `shrinkage='auto'` is the alternative.
* Keep `random_state=42` for the split and for `PCA(svd_solver='randomized')`, so the tables can be checked.
* Images are 62×47: reshape with `.reshape(62, 47)` and display with `cmap='gray'`.
* The classes are unbalanced; say what that does to the baseline accuracy when you interpret the numbers.
