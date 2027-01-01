# Markov Chains, Random Walks, and PageRank

A graph is a static description of relationships. A **random walk** turns it into a stochastic process: a token moves from one vertex to another according to a transition rule. This gives a bridge from graph theory to probability, linear algebra, and ranking.

The main ideas in this section are:

- a **Markov chain**, whose next state depends on the current state;
- the **stationary distribution**, a probability distribution unchanged by one transition;
- a random walk on a graph and its relation to vertex degrees;
- **PageRank**, which modifies a web walk to handle dangling pages and guarantee a unique ranking.

The matrix viewpoint connects this material to matrix multiplication and eigenvectors. It also prepares the ground for Markov chain Monte Carlo (MCMC), which is mentioned briefly at the end.

## 1. Markov chains and transition matrices

A discrete-time Markov chain is a sequence of random states $X_0,X_1,\ldots$ satisfying the Markov property

$$
\Pr(X_{t+1}=j\mid X_t=i,X_{t-1},\ldots,X_0)
=\Pr(X_{t+1}=j\mid X_t=i).
$$

The current state contains all the information from the past that is needed to describe the next step. For a finite state space, transition probabilities are stored in a matrix $P$. We use the **row-stochastic convention**:

$$
P_{ij}=\Pr(X_{t+1}=j\mid X_t=i),\qquad
P_{ij}\geq 0,\qquad \sum_jP_{ij}=1.
$$

If $p_t$ is a row vector whose entries give the state probabilities at time $t$, then

$$
p_{t+1}=p_tP,\qquad p_t=p_0P^t.
$$

A probability vector $\pi$ is **stationary** if

$$
\pi=\pi P.
$$

Thus a stationary distribution is a left eigenvector of $P$ associated with eigenvalue one, normalised so its entries sum to one.

## 2. Random walks on undirected graphs

Let $G$ be an undirected graph with adjacency matrix $A$ and degree matrix $D=\operatorname{diag}(d_1,\ldots,d_n)$. Assume first that there are no isolated vertices. A simple random walk at vertex $i$ chooses one of its neighbours uniformly. Its transition matrix is

$$
P=D^{-1}A,\qquad P_{ij}=\frac{A_{ij}}{d_i}.
$$

For a connected undirected graph, the stationary distribution is proportional to vertex degree:

$$
\pi_i=\frac{d_i}{2m},\qquad m=|E|.
$$

To verify this, use symmetry of $A$:

$$
(\pi P)_j
=\sum_i\frac{d_i}{2m}\frac{A_{ij}}{d_i}
=\frac{1}{2m}\sum_iA_{ij}
=\frac{d_j}{2m}
=\pi_j.
$$

The walk therefore spends, in the long run, a fraction of time at a vertex proportional to its degree, provided the chain is irreducible and aperiodic so that the distribution from an arbitrary starting state converges to $\pi$.

**Example: a path with three vertices.** For $1-2-3$,

$$
P=\begin{pmatrix}
0&1&0\\
1/2&0&1/2\\
0&1&0
\end{pmatrix}.
$$

Starting at vertex 1, the walk moves to 2, then to either 1 or 3, and continues alternating between the two sides and the middle. Its stationary distribution is $(1/4,1/2,1/4)$, but the distribution at each time does not converge to it from a point mass: the chain has period two. This distinction is important: a stationary distribution can exist even when ordinary iteration does not converge.

If the graph has isolated vertices, $D^{-1}$ is undefined for their rows. One must specify a convention, such as adding self-loops at isolated vertices or defining their transition rows separately.

## 3. Directed graphs and dangling nodes

For a directed graph, a random walk follows outgoing edges. If a vertex has out-degree zero, it is a **dangling node** and its transition row cannot be normalised by its out-degree. PageRank handles such rows explicitly, usually by replacing them with a probability distribution over all vertices (uniformly, in the basic model).

The distinction between in-degree and out-degree is essential: the transition probability from $i$ to $j$ is determined by the outgoing links of $i$, not the incoming links of $j$.

## 4. PageRank: teleportation

A web surfer may reach a page with no outgoing link or become trapped in a periodic part of the graph. PageRank adds **teleportation**: with probability $\alpha$ the surfer jumps to a page selected from a prescribed probability vector $v$; with probability $1-\alpha$ the surfer follows the graph transition matrix $P$.

After dangling rows have been replaced by $v$, the Google matrix in our row-stochastic convention is

$$
\widetilde P=(1-\alpha)P+\alpha\boldsymbol{1}v,
$$

where $\boldsymbol{1}$ is a column vector of ones and $v$ is a row probability vector. The PageRank vector satisfies

$$
\pi=\pi\widetilde P
= (1-\alpha)\pi P+\alpha v.
$$

Equivalently,

$$
\pi\big[I-(1-\alpha)P\big]=\alpha v.
$$

This equation can be solved as a linear system, but for large graphs it is usually solved by **power iteration**:

$$
\pi^{(t+1)}=(1-\alpha)\pi^{(t)}P+\alpha v.
$$

When $0<\alpha<1$ and every teleportation probability is positive, every state can be reached with positive probability and self-transition is possible. The resulting chain is irreducible and aperiodic, so it has a unique stationary distribution and power iteration converges to it.

The parameter $\alpha$ is often called the teleportation or damping probability. A common illustrative value is $0.15$. A non-uniform $v$ gives **personalised PageRank**, which biases the ranking toward a selected set of pages or vertices.

## 5. The spectral connection

For an undirected graph, the random-walk matrix is related to the random-walk Laplacian

$$
L_{rw}=I-D^{-1}A=I-P.
$$

Consequently, if $\lambda$ is an eigenvalue of $P$, then $1-\lambda$ is an eigenvalue of $L_{rw}$. Eigenvalues describe aspects of both graph structure and random-walk dynamics. In particular, eigenvalues near one can indicate slow mixing, while small nonzero Laplacian eigenvalues are related to bottlenecks and graph partitioning.

Care is needed when stating convergence bounds. For a general directed transition matrix, eigenvalues alone do not automatically give a simple bound on convergence in the ordinary $\ell_1$ norm; non-normal matrices may exhibit transient behaviour. The cleanest spectral statements arise under additional assumptions, for example for reversible chains in an appropriate weighted inner product.

## 6. A brief connection to Markov chain Monte Carlo

Markov chains are also used to generate samples from a target probability distribution. In **Markov chain Monte Carlo**, we design a transition rule whose stationary distribution is the distribution we want to sample. The Metropolis–Hastings method is a central example: it proposes a move and accepts it with a probability chosen to make the target distribution stationary.

This is conceptually related to random walks on graphs, but the objectives differ. PageRank seeks a ranking distribution on vertices; MCMC seeks samples from a specified target distribution. Detailed MCMC algorithms are beyond the main scope of this graph introduction.

## Exercises

1. Verify that every row of the transition matrix for the three-vertex path sums to one, and verify its stationary distribution.
2. Starting from vertex 1 in the three-vertex path, compute $p_1,p_2,p_3$. Explain why these distributions do not converge, although a stationary distribution exists.
3. For a connected undirected graph, verify algebraically that $\pi_i=d_i/(2m)$ is stationary.
4. Explain why a directed vertex with out-degree zero causes a problem for a random walk and how PageRank resolves it.
5. Starting from the PageRank iteration, derive the linear-system equation for $\pi$ using the row-vector convention.
6. Explain the difference between the goals of PageRank and MCMC.

## References

- T. Hastie, R. Tibshirani, J. Friedman, *The Elements of Statistical Learning*, 2nd ed., §14.10 (PageRank) and §8.6 (MCMC).
- M. J. Zaki and W. Meira Jr., *Data Mining and Machine Learning: Fundamental Concepts and Algorithms*, 2nd ed., chapters on Markov chains and graph mining.
- A. Blum, J. Hopcroft, R. Kannan, *Foundations of Data Science*, chapters on random walks and Markov chains.
