# Practical 5: Spectral Clustering, Random Graphs, PageRank and Kernels

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook in four short parts that use the last chapters of the course: **a graph as data** (spectral clustering), **a random graph** (phase transition), **a random walk on a graph** (PageRank), and **a kernel** as an inner product in a larger space (kernel ridge regression). Each part is one page of the book turned into a measurement.

### Related pages

* [Spectral clustering](../high-dimensional-spaces/Spectral-Clustering.ipynb)
* [Erdős–Rényi random graphs](../random-graphs/Erdos-Renyi.ipynb)
* [Giant component and phase transition](../random-graphs/Phase-Transition.ipynb)
* [Markov chains and PageRank](../random-graphs/Markov-Chains-and-PageRank.md)
* [The kernel trick](../learning/Kernel-Trick.md)

---

## Part 1: Two moons, k-means and spectral clustering

1. Make the two-moons data set with `n = 400` points and a small amount of noise.
2. Run `KMeans` with `k = 2` and report the adjusted Rand index against the true labels.
3. Build a similarity graph with a Gaussian kernel on the pairwise distances, with `k` nearest neighbours. Report the degree of each vertex.
4. Build the unnormalized Laplacian $L = D - W$ and the normalized one $L_{\text{sym}} = I - D^{-1/2}WD^{-1/2}$. Report the smallest eigenvalues of both.
5. Take the eigenvector of the second smallest eigenvalue, cluster it with `KMeans` on `k = 2` clusters, and report the adjusted Rand index.
6. Change the neighbourhood size from 5 to 50 and plot the adjusted Rand index against it. Where does the method break?

**Question:** why does k-means fail on this data set, and which quantity of the graph tells you that a cut exists?

---

## Part 2: The phase transition of a random graph

1. Write a function that builds $G(n,p)$ with `networkx` for `n = 1000` and a given `p`.
2. For `p` from `0.5/n` to `2/n` in small steps, compute the size of the largest connected component. Average over several runs.
3. Plot the fraction of the largest component against `n·p` and mark `n·p = 1`.
4. Report the largest component at `n·p = 0.8`, `1.0` and `1.2`. Compare with the theory for the supercritical case.
5. Find the `p` at which the graph becomes connected, and compare it with $\log n / n$.
6. (Optional) Repeat with `n = 4000`. Does the curve become sharper?

**Question:** the threshold is $1/n$ and not a constant. Which number in the branching process produces it?

---

## Part 3: PageRank by power iteration

1. Build a small directed graph of 6 pages, with one page that no page links to and one page with two outgoing links.
2. Write the transition matrix $P$ and the matrix of the random jump $\tilde P = (1-\alpha)P + \frac{\alpha}{n}\mathbf{1}\mathbf{1}^T$ with $\alpha = 0.15$.
3. Compute the PageRank vector by power iteration. Report the number of steps to reach a change below $10^{-10}$ in the $\ell_1$ norm.
4. Solve $\big(I - (1-\alpha)P\big)\pi = \frac{\alpha}{n}\mathbf{1}$ directly with `np.linalg.solve`, and compare the two answers.
5. Compare with `networkx.pagerank`. Report the largest difference.
6. Set $\alpha = 0$ and run again. What happens, and why does the jump vector matter?

**Question:** which page wins in your graph, and is that what you expected from the incoming links? Give the numbers.

---

## Part 4: Kernel ridge regression

1. Make a one-dimensional data set with `n = 100` points from a non-linear function plus noise.
2. Fit a linear model with ridge regression, then an RBF kernel ridge model with the closed form $(K+\lambda I)\alpha = y$.
3. Report the training and test error for both models.
4. Sweep $\sigma$ of the RBF kernel over a factor of 100 and plot the test error. Which $\sigma$ is too small, and which is too large?
5. Sweep $\lambda$ for the best $\sigma$ and plot the test error again.
6. Show the fitted curve for three cases: underfit, good fit, overfit.

**Question:** the kernel never builds the feature map $\phi$. What does the fitted curve tell you about the space in which the model is linear?

---

## Report questions

1. In Part 1, what are the two adjusted Rand indices for k-means and for spectral clustering?
2. In Part 2, what is the largest component at `n·p = 0.8` and at `n·p = 1.2`? Compare with the theory.
3. In Part 3, how many steps did power iteration need? Did the two methods agree?
4. In Part 4, which pair $(\sigma, \lambda)$ gave the smallest test error? Give the number and the error.

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 25% | Correct graph, both Laplacians, eigenvector clustering, ARI curve |
| Part 2 | 25% | Correct simulation, curve against `n·p`, comparison with theory |
| Part 3 | 25% | Correct matrices, power iteration, direct solve, comparison |
| Part 4 | 15% | Both models, the two sweeps, three fitted curves |
| Report | 10% | Short numeric answers |

## Practical notes

* Use `networkx.from_numpy_array` or an adjacency list; do not build the graph with nested loops for `n > 1000`.
* For repeated random graphs, fix the seed and average over at least 10 runs.
* In Part 4, scale the target to a reasonable range and use the same train/test split for every value of the parameters.
