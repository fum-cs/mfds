# Practical 2: Counting Clusterings and Behaving in Many Dimensions

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

## What you build

One notebook that measures three things together: the **size of the search space** in clustering, the **geometry of high-dimensional space**, and the **effect of dimension on kNN and k-means**. The aim is to see which numbers stay stable as the dimension grows and which do not.

### Related pages

* [Exhaustive clustering](../high-dimensional-spaces/Exhaustive-Clustering.ipynb)
* [High-dimensional spaces](../high-dimensional-spaces/High-Dimensional-Spaces.md)
* [High-dimensional data, part 1](../high-dimensional-spaces/High-Dimensional-Data-Part1.ipynb)
* [High-dimensional data, part 2](../high-dimensional-spaces/High-Dimensional-Data-Part2.ipynb)

---

## Part 1: Exhaustive search over clusterings

1. Write a recursive function that produces every clustering of `n` points into `k = 2` clusters (each partition once, not each labelling).
2. Compare the number of partitions with the Stirling number of the second kind, `S(n, 2) = 2^(n-1) - 1`. Make a table for `n = 2, ..., 12`.
3. For `n = 8` one-dimensional points, compute the WCSS of every partition and find the best one.
4. Run `KMeans` on the same set with 100 different initialisations. How many start points end in a local minimum?
5. Repeat for `k = 3` with `n = 8`. How much does the run time grow?
6. Plot the counting cost against `n` and say from which `n` exhaustive search is hopeless.

**Question:** k-means lowers the cost at every step, so why does it not always reach the global optimum?

---

## Part 2: Three facts of high-dimensional geometry

For `d = 2, 5, 10, 50, 100, 500, 1000`, compute these three quantities and plot them:

1. **The thin shell:** the volume of the outer shell down to radius `0.9R`, divided by the volume of the ball.
2. **Distances look alike:** for 500 random points in the unit cube, the ratio `max/min` of the pairwise distances. Report the mean and the standard deviation over several runs.
3. **Directions are nearly perpendicular:** the angle between two random unit vectors. Show the angle distribution for `d = 2` and `d = 1000` in two panels.

Then write one paragraph: which quantity stays stable as `d` grows, and which changes fast? Give numbers.

---

## Part 3: kNN and k-means in many dimensions

1. Make blobs with `n = 1000` and `d` from 2 to 200, two classes with close centres. Report the test accuracy of kNN with `k = 5` for each `d`.
2. On the same data, run `KMeans` with `k = 2` and compute the final WCSS divided by the WCSS of the true partition. Plot the ratio against `d`.
3. Try one cure: reduce to the first 10 PCA components before kNN and k-means. Does the accuracy come back?
4. Fix `d` (for example 100) and grow `n` from 100 to 5000. Does more data fix the problem?

**Question:** for this synthetic data, what does dimension reduction bring back, and what does it not? Show it with a curve.

---

## Report questions

1. For `n = 10` and `k = 2`, how many partitions are there? Compare this with the number of labellings, `2^n`.
2. In Part 2, what was the `max/min` ratio at `d = 1000`? Compare it with `d = 2`.
3. In Part 3, at which `d` did the kNN accuracy start to fall? Did PCA recover it?
4. In one sentence: in these experiments, which number does the "curse of dimensionality" break?

## Marking

| Part | Weight | What is marked |
|---|---|---|
| Part 1 | 35% | Correct count, Stirling table, global optimum, comparison with k-means |
| Part 2 | 30% | Three correct plots, a number per `d`, short reading |
| Part 3 | 25% | Accuracy and WCSS curves, PCA test, larger-`n` test |
| Report | 10% | Short numeric answers |

## Practical notes

* Use `itertools` or recursion to count partitions; do not build the list of all partitions for `n > 12`.
* In Part 2, compute the pairwise distances with `scipy.spatial.distance.pdist`, not a double loop.
* Repeat every experiment with several `random_state` values and average; one run is not evidence.
