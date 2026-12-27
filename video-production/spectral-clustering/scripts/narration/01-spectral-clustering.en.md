# English narration script — Video 1: Spectral Clustering: From Graphs to Eigenvectors

- **Video:** 1
- **Title:** Spectral Clustering: From Graphs to Eigenvectors
- **Language:** English
- **Total duration:** 6:02 (362 s)
- **Use:** complete spoken script for future voice-over; not a transcription of slide text or subtitles.

Timings are approximate and follow the silent video's final scene timeline. Each block gives the scene number, scene id, on-screen title, and approximate start and end time. The script does not depend on subtitle line length or subtitle display duration.

## Scene 1 — `title` — Spectral Clustering: From Graphs to Eigenvectors

**Approx. time:** 0:00–0:24 (0.0–24.26 s, 24.26 s)

Spectral clustering represents local relationships as a weighted graph and uses eigenvectors of a graph Laplacian to construct a representation in which groups can become easier to separate. In this video we build this idea from the ground up: graph construction, the Laplacian, its eigenvectors, graph cuts, the relaxation to an eigenproblem, the practical algorithm, an experiment, sensitivity, and an image application.

## Scene 2 — `motivation` — Motivation: K-means fails on rings

**Approx. time:** 0:24–0:53 (24.26–53.16 s, 28.899999999999995 s)

K-means partitions the plane into convex cells, so it cannot recover a ring. On three concentric rings with 450 points, K-means on the raw coordinates gives an Adjusted Rand Index close to zero. More iterations or better initialization cannot fix this, because the objective itself relies on Euclidean distance. The missing ingredient is a notion of closeness that follows the data. Spectral clustering changes the representation before clustering: it builds a graph of local relationships.

## Scene 3 — `graph` — Similarity graph construction

**Approx. time:** 0:53–1:22 (53.16–82.22 s, 29.060000000000002 s)

Each observation becomes a vertex. Similar observations are connected by weighted edges. We consider three constructions: fully connected, epsilon-neighbourhood, and symmetric k-nearest-neighbour. In the kNN graph, an edge is kept if either endpoint considers the other among its k nearest neighbours. This union rule adapts to local density. Weights use a Gaussian similarity with scale c. Graph construction is a modelling decision, not neutral preprocessing.

## Scene 4 — `laplacian` — Adjacency, degree, Laplacian

**Approx. time:** 1:22–1:52 (82.22–112.32 s, 30.099999999999994 s)

The weighted adjacency matrix W holds the edge weights. The degree matrix G is diagonal with row sums. The unnormalized Laplacian is L equals G minus W. Because row sums of L are zero, L times the constant vector is zero. The key identity: f transpose L f equals half the sum over edges of w_ij times (f_i minus f_j)^2. This measures how much f varies across strong edges. Strongly connected vertices should receive similar values.

## Scene 5 — `eigenvectors` — Eigenvectors and components

**Approx. time:** 1:52–2:21 (112.32–140.62 s, 28.30000000000001 s)

The Laplacian is positive semi-definite. The number of zero eigenvalues equals the number of connected components. For a connected graph, zero is simple, and the second eigenvector is the least-varying nontrivial direction. It can reveal a two-way split with a small cut. On three disconnected blobs, K-means on the three null eigenvectors recovers them exactly. Eigenvectors are defined only up to rotation, which is why we cluster rows rather than threshold one coordinate.

## Scene 6 — `cuts` — Graph cuts and normalization

**Approx. time:** 2:21–2:48 (140.62–167.8 s, 27.180000000000007 s)

A cut is the total weight of edges between two sets. Mincut is degenerate: isolating a single outlier costs almost nothing. Normalization fixes this. Volume of a set is the sum of degrees in it. Normalized cut divides the cut by the volumes of both sides, so a side is expensive to isolate only if it carries much weight. On a small graph, mincut isolates the outlier, while normalized cut prefers a balanced split.

## Scene 7 — `relaxation` — From cuts to eigenproblem

**Approx. time:** 2:48–3:29 (167.8–209.3 s, 41.5 s)

We encode a two-way partition as a vector constant on each side. The Laplacian quadratic form sees only the cut. Relaxing the discrete constraint gives an eigenproblem. For ratio cut, the solution is the second eigenvector of L. For normalized cut, we get the generalized problem L f equals lambda G f, which becomes an ordinary eigenproblem for the symmetric normalized Laplacian L_sym, with f equals G inverse square root times y. The degree normalization is forced by the volume normalization, not a heuristic.

## Scene 8 — `algorithm` — The NJW algorithm

**Approx. time:** 3:29–4:01 (209.3–240.8 s, 31.5 s)

The Ng-Jordan-Weiss algorithm: build the weighted graph; compute the degree matrix; compute the symmetric normalized Laplacian; compute the eigenvectors for the smallest eigenvalues; form matrix Y; normalize every row of Y to unit length; run K-means on the rows; assign labels to original observations. K-means is applied to the embedding, not to the original coordinates. Unnormalized, Shi-Malik, and Ng-Jordan-Weiss variants differ in Laplacian and embedding normalization.

## Scene 9 — `rings` — Three concentric rings experiment

**Approx. time:** 4:01–4:31 (240.8–271.38 s, 30.579999999999984 s)

Return to the three rings: 450 points, 150 per ring, radii 1, 2.8 and 5, Gaussian noise 0.25, symmetric kNN with k equals 10. The graph is connected. The second and third eigenvectors are nearly piecewise constant on the rings. The spectrum shows no pronounced gap, so K cannot be read from eigenvalues alone. Using two embedding coordinates gives ARI 0.78; using three gives 1.00. The embedding dimension and the number of clusters are separate choices.

## Scene 10 — `sensitivity` — Sensitivity to graph construction

**Approx. time:** 4:31–4:59 (271.38–299.04 s, 27.660000000000025 s)

The graph is the model. With k too small, the graph breaks into islands and eigenvectors describe fragments, not rings. With k too large, locality weakens and the graph becomes almost complete. The kernel scale c matters too: the useful range of k depends on c. A sensible default sets c to the median squared distance to the k-th neighbour. Graph construction, k, c, K and the number of eigenvectors are all modelling decisions.

## Scene 11 — `image` — Application: image segmentation

**Approx. time:** 4:59–5:34 (299.04–333.51 s, 34.46999999999997 s)

Image segmentation: each pixel becomes a vertex, with features combining position and colour. A kNN graph is built in this feature space. Spectral clustering partitions the graph into image regions. On a stained tissue micrograph, K-means on raw features scatters labels, while spectral clustering separates brown stained tissue from pale stroma. The third segment is a bright edge strip, an artifact of requesting three segments for an image with two tissues. Position encourages spatial coherence; colour distinguishes tissues.

## Scene 12 — `summary` — Summary

**Approx. time:** 5:34–6:02 (333.51–362.09 s, 28.579999999999984 s)

Spectral clustering changes the representation before clustering. The pipeline is: data to similarity graph to graph Laplacian to eigenvectors to embedding to K-means. Three lessons: the graph defines similarity; the Laplacian eigenvectors expose community structure; spectral clustering can reveal non-convex clusters, but results depend on graph construction and embedding choices. Nystrom approximates large graphs; it works when the spectrum decays and fails otherwise.

