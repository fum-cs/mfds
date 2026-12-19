# Nearest-Centroid Classification and Voronoi Diagrams

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="#lang-fa">فارسی</a>
</div>

This appendix supplies two geometric ideas used in the
[Learning Vector Quantization lesson](Learning-Vector-Quantization.ipynb):
the **Nearest Class Mean (NCM) classifier** and the **Voronoi diagram**.
It assumes familiarity with vectors, Euclidean distance, class labels, and
k-nearest neighbours. Section 3 shows that one diagram — the Voronoi
diagram — is simultaneously the decision boundary of three classifiers:
NCM, 1-NN, and the equal-covariance Bayesian rule in Bayesian decision theory in SML course.

## 1. From class means to a classifier

Suppose the labelled training set contains $K$ classes,
$C_1,\ldots,C_K$. Let $N_k$ be the number of training observations in class
$k$. The arithmetic mean of class $k$ is

$$
\mu_k = \frac{1}{N_k}\sum_{i:y_i=k}x_i.
$$

The **Nearest Class Mean (NCM)** classifier represents each class by this
single vector and classifies a new observation $x$ by

$$
\widehat y(x)=\arg\min_{k=1,\ldots,K}\|x-\mu_k\|_2.
$$

The rule is supervised: labels are needed to calculate the class means.
Prediction, however, requires only distances to the $K$ stored means.

NCM is not the same as k-NN. k-NN compares a new point with individual
training observations and votes among the nearest labelled observations.
NCM compresses each class to one representative before prediction. This makes
it fast and compact, but it can lose important information when a class has
several modes or a non-convex shape.

## 2. Why the NCM boundary is a hyperplane

Consider two classes with means $\mu_a$ and $\mu_b$. A point is equally
distant from the two means when

$$
\|x-\mu_a\|_2^2=\|x-\mu_b\|_2^2.
$$

Expand both squared norms:

$$
x^Tx-2\mu_a^Tx+\mu_a^T\mu_a
=
x^Tx-2\mu_b^Tx+\mu_b^T\mu_b.
$$

The common $x^Tx$ terms cancel, leaving

$$
2(\mu_b-\mu_a)^Tx
=
\|\mu_b\|_2^2-\|\mu_a\|_2^2.
$$

This is the equation of a **hyperplane**. Its normal vector is
$\mu_b-\mu_a$, so the boundary is perpendicular to the line joining the two
class means. In two dimensions it is a straight line: the perpendicular
bisector of the segment joining the means.

Thus, with one prototype per class and ordinary Euclidean distance, NCM has
linear pairwise decision boundaries. This is a useful baseline against which
to understand the more flexible boundaries produced by multiple prototypes.

The same perpendicular bisector shows up three times in this course and the SML course: as the
NCM boundary between two class means (above), as the decision boundary of
1-NN between two training points, and as the Bayesian boundary between two
Gaussians with equal covariance matrices and equal priors (both in
Section 3). Whenever a classifier compares two representatives with
ordinary Euclidean distance, its boundary is a piece of this same
hyperplane.

## 3. Voronoi cells: the geometry of nearest prototypes

Let $m_1,\ldots,m_M$ be any finite set of prototype locations in
$\mathbb R^d$. The **Voronoi cell** of prototype $m_j$ is

$$
V_j=\{x:\|x-m_j\|_2\leq\|x-m_\ell\|_2
\text{ for every }\ell\}.
$$

In words, $V_j$ contains all points for which $m_j$ is a nearest prototype.
The collection of these cells is a **Voronoi diagram**. The boundary between
two cells consists of points equidistant from their two prototypes, and is
therefore part of a perpendicular-bisector hyperplane.

### An example

![A Voronoi diagram of sites and their cells](img/voronoi-diagram.jpeg)

*A Voronoi diagram: every point inside a cell is closer to that cell's site
than to any other site. Image: Francesco Bellelli.*

Three properties follow directly from the definition and are worth
remembering when reading any Voronoi figure:

1. Every cell is a convex polygon (or an unbounded convex region), and a
   cell can even be empty when its site is never the nearest one.
2. Every edge lies on the perpendicular bisector of the two sites whose
   cells it separates — exactly the hyperplane derived in Section 2.
3. Every vertex is equidistant from at least three sites; it is the
   circumcentre of the corresponding Delaunay triangle (Section 5).

### Class regions from labelled prototypes

For a classification problem, attach a class label $c_j$ to each prototype.
The predicted class region is the union of all Voronoi cells whose prototypes
have that label:

$$
\mathcal R_k=\bigcup_{j:c_j=k}V_j.
$$

This gives a direct geometric interpretation of a nearest-prototype
classifier. With one prototype per class, the regions are the NCM regions.
With several prototypes per class, each class can own several separated
Voronoi cells. The resulting class boundary is **piecewise linear**; with
enough well-placed prototypes it can approximate a much more complicated
boundary, but it is not literally a smooth curved boundary.

### The same cells in three classifiers

- **NCM** (Section 1): one site per class, so each class owns a single cell
  — the class region derived in Section 2.
- **1-NN**: every training observation is a site carrying its own label. The
  decision boundary of the 1-NN classifier is *exactly* the Voronoi diagram
  of the training set, and its class regions are the unions $\mathcal R_k$
  with one site per observation instead of one per class. k-NN with $k>1$ no
  longer coincides with the diagram: it votes among the $k$ nearest sites.
- **Bayes with equal covariance and equal priors**: for two Gaussian classes
  the boundary is $\mathbf{w}^T(\mathbf{x}-\mathbf{x}_0)=0$ with
  $\mathbf{w}=\mu_1-\mu_2$ and $\mathbf{x}_0=\tfrac12(\mu_1+\mu_2)$ — the
  perpendicular bisector of the two means, i.e. the single edge of the
  two-cell diagram whose sites are the means.

Ties can occur on cell boundaries. A practical implementation resolves them
using a deterministic rule such as the first minimum returned by NumPy's
argmin function.

## 4. Where these diagrams appear

Voronoi diagrams are a standard tool of computational geometry and appear
far outside this course: nearest-neighbour search and motion planning in
computer graphics, trade-area and facility-location analysis in geography,
mesh generation, models of cell growth in biology, galaxy distributions in
astronomy, and the soap bubbles of a foam, which settle into a
Voronoi-like partition. In this course they show up as the decision
boundaries of 1-NN and NCM (Section 3), as the cells that k-means and LVQ
move (Sections 6 and 7), and as the grouping step of superpixel
segmentation:

![Superpixels on an image](img/super-pixels.jpg)

*Superpixels group the pixels of an image into cells around seed points —
the same partition, applied to pixels instead of to points.*

## 5. Delaunay triangulation: the dual picture

Two sites share a Voronoi edge exactly when they are connected in the
**Delaunay triangulation** of the sites. Each Voronoi vertex is the
circumcentre of one Delaunay triangle, and no other site lies inside that
circumcircle; equivalently, the triangulation maximises the minimum angle of
all triangles, which keeps them well shaped. The triangulation therefore
records which cells touch each other — the neighbourhood structure of the
diagram — often without computing the cells themselves.

![A Voronoi diagram and its dual Delaunay triangulation](img/voronoi_delaunay.jpeg)

*The Voronoi diagram and the Delaunay triangulation of the same sites are
dual to each other.*

### Examples:

![](img/Ferdowsi-tri.jpg)

![](img/example2.png)

[Source](https://www.gorillasun.de/blog/delaunay-triangulation-and-voronoi-diagrams/)

## 6. Lloyd's relaxation: when prototypes become centroids

Lloyd's algorithm (also called Voronoi iteration) starts from any set of
sites and repeats three steps until nothing moves much:

1. compute the Voronoi diagram of the current sites;
2. move every site to the centroid of its own cell;
3. repeat.

![One iteration of Lloyd's algorithm](img/lloyds_algorithm.jpeg)

*One iteration: form the cells, then move each site to the centre of mass of
its cell.*

![30 iterations of Lloyd's algorithm](img/lloyds_algorithm-iterations.gif)

*From random sites to a centroidal diagram: 30 iterations. Image:
Francesco Bellelli.*

When the iteration stops, each site is the centroid of its own cell — a
**centroidal Voronoi tessellation**, in which the cells are as even as the
data allow. With the sites drawn from labelled data and the iteration run
independently inside each class, this is exactly the **class-wise K-means**
of the comparison table: it chooses several prototypes per class, but never
asks whether a prototype helps to separate that class from its competitors.
The next section changes that.

## 7. Where LVQ enters

NCM fixes each prototype at its class mean. Class-wise K-means replaces one
mean by several centres per class, but each class is clustered independently.
Neither placement rule explicitly asks whether a prototype is useful for
separating that class from its competitors.

LVQ changes the **locations** of labelled prototypes using supervised
feedback:

- if the nearest prototype has the correct class, move it towards the
  observation;
- if it has the wrong class, move it away from the observation.

The prediction rule remains nearest-prototype classification. Consequently,
the Voronoi cells are still the geometric building blocks; LVQ changes their
sites and therefore changes the cell boundaries.

This distinction is important: LVQ does not replace the Voronoi classifier
with a different prediction rule. It learns a more classification-oriented
set of prototype locations.

## 8. Comparison

| Method | Stored representatives | How locations are chosen |
|---|---:|---|
| k-NN | All training observations | No prototype fitting; use neighbours at prediction |
| Nearest Class Mean | One mean per class | Arithmetic mean of each labelled class |
| Class-wise K-means | Several per class | Unsupervised clustering within each class |
| LVQ1 | Several per class | Label-aware attraction and repulsion updates |

The comparison in the LVQ lesson uses the same labelled training data and
Euclidean distance, so the effect of changing the prototype-placement rule
can be seen directly.

## Exercises

1. For two prototype locations in the plane, derive the equation of their
   perpendicular-bisector boundary and verify that its midpoint is equidistant
   from both.
2. Place three prototypes at $(0,0)$, $(4,0)$, and $(2,3)$. Sketch their
   Voronoi cells. Label the first two sites as class A and the third as class B.
   Which parts of the diagram form the two class regions?
3. Explain why one mean per class can fail when one class has two well-separated
   clusters.
4. Move one prototype while keeping all other sites fixed. Which Voronoi
   boundaries can change?
5. Explain why LVQ changes the Voronoi diagram even though its prediction rule
   is still nearest-prototype classification.
6. Draw five labelled points per class in the plane. Sketch both the 1-NN
   boundary and the NCM boundary of the same set. Where do they coincide, and
   where can 1-NN cut a class region into pieces that the single NCM cell
   cannot?
7. Two Gaussian classes have the same covariance matrix $\Sigma$ and equal
   priors. Show that their Bayesian boundary is
   $\mathbf{w}^T(\mathbf{x}-\mathbf{x}_0)=0$ with
   $\mathbf{w}=\mu_1-\mu_2$ and $\mathbf{x}_0=\tfrac12(\mu_1+\mu_2)$, and
   conclude that the rule coincides with NCM on the two means.
8. *(optional, needs `scipy`)* Generate 100 uniform random points in the unit
   square, run ten iterations of Lloyd's algorithm with
   `scipy.spatial.Voronoi`, and plot the sites at the start, after one
   iteration and after ten. Report the ratio of the largest to the smallest
   cell area at each stage.

## Figures

All six figures were copied from the data-mining course notebook
`Voronoi-Diagrams-and-Classification2Clustering.ipynb`. Credits as given
there: the Voronoi and Lloyd diagrams by Francesco Bellelli, the
Voronoi–Delaunay pair from Wikipedia (Delaunay triangulation), and the
superpixel image from the superpixel segmentation example. The two GIFs
were resized and colour-reduced for this site; the animation frames are
unchanged.
