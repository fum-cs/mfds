# Graph Theory: An Introduction for Data Science

<div class="langswitch langswitch-ltr">
  <strong>English</strong> · <a href="../../fa/random-graphs/Introduction.md">فارسی</a>
</div>

## Why graphs?

Many data sets contain relationships, not just independent observations. People communicate, web pages link to one another, cities are joined by roads, papers cite earlier work, and atoms form bonds. A **graph** represents objects and their relationships: objects become **vertices** (nodes), and relationships become **edges** (links).

For example, in a social network, people may be vertices and friendships edges. In a molecular graph, atoms are vertices and chemical bonds are edges. Once data are represented as a graph, we can ask questions about connectivity, reachability, paths, groups, and the importance of individual vertices. Graphs are consequently a language for relational data and a foundation for network analysis, graph algorithms, and graph-based machine learning. For a systematic introduction to graph theory and networks, see {cite}`vanSteen2010GraphTheory;Newman2010Networks`.

## A motivating example: the bridges of Königsberg

The classical bridges of Königsberg problem asks whether one can walk through a city and cross each bridge exactly once. The key modelling step is to ignore the detailed geometry of the city: represent each land region by a vertex and each bridge by an edge. The question becomes a question about a graph rather than a map.

This illustrates a general principle: retain the information relevant to the question and abstract away details that do not affect the answer.

## Basic terminology

A graph is written as

$$
G=(V,E),
$$

where $V$ is the set of vertices and $E$ is the set of edges. In an undirected graph, an edge joining $u$ and $v$ is the unordered pair $\{u,v\}$, so $\{u,v\}=\{v,u\}$.

Consider

$$
V=\{a,b,c,d,e\},\qquad
E=\{\{a,b\},\{a,c\},\{b,c\},\{c,d\}\}.
$$

Vertices $a$ and $b$ are **adjacent**. The edge $\{a,b\}$ is **incident** to both endpoints. Vertex $e$ is **isolated**, since no edge touches it; vertex $d$ is a **leaf**, since its degree is one.

The **degree** $\deg(v)$ of a vertex is the number of incident edges. Here the degrees are $2,2,3,1,0$. For every finite undirected graph,

$$
\sum_{v\in V}\deg(v)=2|E|.
$$

This is the **handshaking lemma**: every edge contributes one to the degree of each of its two endpoints.

## Types of graphs

- **Undirected:** edges have no direction; $\{u,v\}=\{v,u\}$.
- **Directed (digraph):** an edge is an ordered pair $(u,v)$, directed from $u$ to $v$. In-degree counts incoming edges; out-degree counts outgoing edges.
- **Unweighted:** edges indicate whether a relationship exists.
- **Weighted:** edges carry numerical values such as distance, cost, capacity, or similarity.
- **Simple:** an undirected graph with no self-loops and no parallel edges.
- **Multigraph:** a graph that permits multiple edges between a pair of vertices; whether self-loops are allowed depends on the convention.
- **Complete:** every pair of distinct vertices is adjacent. A complete simple undirected graph on $n$ vertices has $n(n-1)/2$ edges.

A **self-loop** joins a vertex to itself. The appropriate graph type depends on the application. A simple graph may model whether two people are friends, while edge weights may be needed to represent the frequency or strength of their interactions.

## Walks, paths, cycles, and connectivity

A **walk** is a sequence of vertices with an edge between each consecutive pair; vertices and edges may repeat. A **trail** is a walk with no repeated edge. A **path** is a walk with no repeated vertex. A **cycle** is a closed path. The length of an unweighted walk is its number of edges; in a weighted graph, path length is usually the sum of its edge weights.

A vertex $v$ is **reachable** from $u$ if a path from $u$ to $v$ exists. An undirected graph is **connected** if every pair of vertices is connected by a path. Its maximal connected subgraphs are its **connected components**; an isolated vertex is a component by itself.

For directed graphs, direction matters. A digraph is **strongly connected** if every vertex can reach every other vertex following edge directions. It is **weakly connected** if it becomes connected when directions are ignored.

## Trees and spanning trees

A **tree** is a connected undirected graph with no cycles. A tree with $n$ vertices has exactly $n-1$ edges, and there is exactly one simple path between every pair of vertices.

A **spanning tree** of a connected graph contains every vertex and is itself a tree. A connected weighted graph may have several spanning trees. A **minimum spanning tree (MST)** is a spanning tree with minimum total edge weight. Kruskal's and Prim's algorithms find an MST; they do not solve the shortest-path problem.

## Graph representations

For vertices $v_1,\ldots,v_n$, three common representations are:

1. **Edge list:** store all edges, optionally with weights. It is compact for sparse graphs and convenient for processing every edge.
2. **Adjacency list:** for each vertex, store its neighbours and optionally edge weights. It is usually memory-efficient for sparse graphs and supports neighbour exploration.
3. **Adjacency matrix:** an $n\times n$ matrix $A$, where for a simple undirected graph $A_{ij}=1$ if $v_i$ and $v_j$ are adjacent and $0$ otherwise. It is symmetric and has a zero diagonal.

For weighted graphs, entries may store edge weights; a convention is needed for absent edges. For directed graphs, $A_{ij}$ represents an edge from $v_i$ to $v_j$, and the matrix need not be symmetric.

An adjacency matrix uses $O(n^2)$ storage, whereas an adjacency list uses $O(n+m)$ for $n$ vertices and $m$ edges. This matters because many real-world graphs are sparse, with far fewer than $n^2$ edges.

The adjacency matrix also connects graph theory to linear algebra. For a simple undirected graph, the degree vector is

$$
\boldsymbol d=A\boldsymbol 1,
$$

where $\boldsymbol 1$ is the all-ones vector. The entry $(A^k)_{ij}$ counts walks of length $k$ from $v_i$ to $v_j$. These facts will be useful for random walks and spectral methods.

## Basic graph algorithms

Graph algorithms usually explore vertices and edges. The following methods provide a practical foundation for the probabilistic topics later in this chapter.

### Breadth-first search (BFS)

**BFS** explores a graph in layers from a source: first the source, then its unvisited neighbours, then vertices at distance two, and so on. A **queue** (first in, first out) implements this order. In an unweighted graph, BFS finds shortest paths in number of edges from the source to every reachable vertex. With adjacency lists, its running time is $O(n+m)$.

### Depth-first search (DFS)

**DFS** follows one path as far as possible before backtracking. It can be implemented recursively or with an explicit **stack**. DFS is useful for reachability, finding connected components, detecting cycles, and constructing traversal trees. With adjacency lists, its running time is $O(n+m)$. Unlike BFS, DFS does not generally find shortest paths.

### Dijkstra's shortest-path algorithm

For a weighted graph with non-negative edge weights, **Dijkstra's algorithm** computes shortest-path distances from one source. It repeatedly selects the closest unprocessed vertex and relaxes its outgoing edges. With adjacency lists and a binary heap, a common complexity bound is $O((n+m)\log n)$. Dijkstra's algorithm is not valid for arbitrary negative edge weights.

### Minimum spanning trees: Kruskal and Prim

For a connected, undirected, weighted graph, **Kruskal's algorithm** sorts edges by weight and adds an edge if it does not create a cycle. A disjoint-set (union-find) structure makes cycle checks efficient. **Prim's algorithm** grows a tree from a starting vertex, repeatedly adding a minimum-weight edge that connects the current tree to a new vertex.

An MST minimises the total weight needed to connect all vertices. A shortest-path tree instead minimises distances from a chosen source; these are different optimisation problems.

### Topological sorting

A **topological ordering** of a directed graph places the source of every edge before its destination. Such an ordering exists exactly when the graph is a **directed acyclic graph (DAG)**. Topological sorting is useful for task scheduling and resolving dependencies.

## Graphs in data science

- **Recommendation:** users and items can be vertices in a bipartite graph, with interactions as edges.
- **Citation analysis:** papers are vertices and citations are directed edges.
- **Molecular learning:** atoms and bonds form a graph; graph models can predict molecular properties.
- **Images and spatial data:** pixels, regions, or locations can be vertices, with adjacency or similarity represented by edges.
- **Graph neural networks:** features are associated with vertices or edges, and information is propagated along graph connections.

Graph-based learning also appears in research on overlapping clusters and graph convolutional networks; see @Amintoosi2021Overlapping. This is an example of combining relational structure with learned representations.

## Chapter roadmap

We will use these foundations to study (1) graph definitions, representations, and algorithms; (2) the Erdős–Rényi models $G(n,p)$ and $G(n,m)$; (3) the emergence of a giant component and the phase transition; and (4) Markov chains, random walks, and PageRank. The goal is not to cover all of graph theory, but to develop the concepts needed for these models and their data-science applications.

## Exercises

1. Compute all degrees in the example graph and verify the handshaking lemma.
2. Draw a connected graph with five vertices and a cycle. Remove one edge while keeping it connected.
3. Give a weakly connected directed graph that is not strongly connected.
4. Compare adjacency-matrix and adjacency-list storage for $n=1000$ and $m=2000$.
5. Explain why BFS finds shortest paths in an unweighted graph but DFS does not guarantee them.
6. Give an example where an MST and a shortest-path tree from a chosen source differ.
7. Does a directed graph containing a directed cycle have a topological ordering? Explain.

For a more extensive treatment of graph terminology and network models, see {cite}`vanSteen2010GraphTheory;Newman2010Networks`. The algorithmic discussion is also covered in standard algorithm texts such as {cite}`Cormen2022IntroductionAlgorithms`. The data-science perspective is developed further in {cite}`zaki2020data`.
