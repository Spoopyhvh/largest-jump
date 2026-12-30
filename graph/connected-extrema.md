# When do connected graphs have a least or greatest connected zero forcing polynomial?

*Companion research note · 29 December 2026 · AI-generated draft for independent review*

[Mukherjee and Ray, Problem 6.7(2), p. 23](https://arxiv.org/pdf/2611.10985v4#page=23) asks about coefficientwise comparisons of connected zero forcing polynomials for graphs with the same order and number of leaves. We answer one precise version of that question. **Among all connected simple graphs with prescribed order and leaf count, when does a single graph minimize every coefficient? When does one maximize every coefficient?**

The connected hypothesis is important. A disconnected graph cannot be forced by a connected set. The underlying order compares polynomials by each coefficient simultaneously. No order is imposed on isomorphic copies or on graphs with identical polynomials.

## 1. The classification

For an initially blue vertex set, a move colors the unique white neighbor of a blue vertex. Let $z_j(G)$ count the $j$-element sets that induce a connected graph and can turn the entire graph blue. We write
$$
Z_G(x)=\sum_{j=0}^n z_j(G)x^j.
$$
A leaf is a vertex of degree one. A support is a vertex adjacent to a leaf.

**Theorem.** Fix $n\ge3$ and $p\ge0$ for which at least one connected simple graph of order $n$ with $p$ leaves exists. The following table gives the extrema for the full collection of all such graphs. A least or greatest element means a polynomial attained in that collection.

| Parameters | Least | Greatest |
|---|---|---|
| $p=0$ | Exactly for $n\le4$ | Exactly for $n\le4$ |
| $p=1$ | Exactly for $n=4$ | Exactly for $n\le5$ |
| $p\ge2$ and $n=p+1$ or $p+2$ | Yes | Yes |
| $p\ge2$ and $n\ge p+3$ | Exactly for $p=4$ | No |

For $p=4$ and $n\ge7$, the least polynomial is
$$
x^n+4x^{n-1}+4x^{n-2}.
$$
It is attained by taking a path on $n-4$ vertices and adding two leaves at each end. The proof below shows that this graph is the unique minimizer up to isomorphism.

The one-vertex and two-vertex connected graphs each give a singleton family, so they require no exceptions to the analysis.

### Preliminary observations

1. Omitting one vertex gives a forcing set. Hence $z_{n-1}$ counts the non-cut vertices. In particular $z_{n-1}\ge p$.
2. For two omitted vertices $a,b$ the other vertices force them exactly when some vertex outside the pair is adjacent to just one of them. After the first move the other white vertex is forced. Connectivity of the remaining graph is a separate requirement.
3. Two leaves at one support cannot both be initially white. At distinct supports one may omit one leaf per support simultaneously, leaving a connected forcing set.
4. Every leaf of a spanning tree is non-cut in the graph. A tree subgraph can be extended to a spanning tree without reducing its number of leaves, by repeatedly adding an edge to a new vertex. In particular a graph containing a cycle of length $c$ has at least $c$ non-cut vertices. To see the last assertion, at each cycle vertex which is a cut vertex, take a component after deletion not containing the rest of the cycle. Such a component contains a leaf of a spanning tree rooted at the deleted vertex, hence a non-cut vertex. These components are disjoint for distinct cycle vertices, and the other cycle vertices are themselves non-cut.

For the disjointness in observation 4, all routes from one such component to the cycle first meet its own attachment vertex. Also, if every non-cut vertex is a leaf, each of these components supplies a leaf whose support lies there or is its attachment vertex. Thus a graph with a cycle and $z_{n-1}=p$ has at least three distinct supports.

## 2. Two or more leaves

### One or two nonleaves

If $n=p+1$ the graph is the star. If $n=p+2$, the two nonleaves are adjacent and support $a,b\ge1$ leaves, $a+b=p$. When $p=2$ the graph is just a four-vertex path. For $p\ge3$,
$$
Z_G=x^n+p x^{n-1}+
\big(ab+\mathbf 1_{a=1}+\mathbf 1_{b=1}\big)x^{n-2}.
$$
Indeed with both supports chosen, one may omit at most one leaf on each side. If one support is absent, connectivity requires that all its leaves be absent as well. Its side must therefore have a single leaf, and the other support must have all its leaves present to force across. These polynomials differ in one coefficient only, so both extrema exist.

### No greatest polynomial for $n\ge p+3$

Any support is a cut vertex, so $z_{n-1}\le n-1$. Equality is attained with all leaves at one vertex of a cycle of length $n-p$. In every graph attaining equality there is only one support $u$. A connected forcing set of size $p$ would need at least $p-1$ leaves and $u$. This leaves no room for any other vertex. The last leaf and a nonleaf neighbor of $u$ are then both white, so forcing cannot start. Thus $z_p=0$ for every maximizer of $z_{n-1}$.

On the same cycle put $p-1$ leaves at $u$ and one at its neighbor $v$. Color $u$, the other cycle neighbor of $u$, and $p-2$ leaves at $u$. The cycle is forced around to $v$, then both remaining leaves are forced. This gives $z_p>0$, proving nonexistence.

### A necessary shape for a least polynomial

Trees of every prescribed order $n\ge p+3$ with $p\ge2$ leaves exist, for instance by subdividing a star, and have $z_{n-1}=p$. A least graph must meet this value.

Another comparison graph is obtained from a triangle by extending a path of length $n-p-3$ from one vertex and placing $p$ leaves at the far end, with length zero allowed. A connected forcing set needs at least two triangle vertices, since otherwise the two remaining cycle directions are blocked. It also needs at least $p-1$ leaves, and connectivity requires every off-cycle path vertex. Thus this graph has no forcing sets counted below degree $n-2$.

Consequently a least graph has $z_{n-3}=0$ and $z_{n-1}=p$. By observation 3 it has at most two supports. Observation 4 rules out any cycle. In a tree, deleting all leaves once leaves a tree on $n-p\ge3$ vertices whose endpoints are supports of the original tree. It must therefore be a path, with the two supports at its ends. Write $a,b$ for the leaf counts at the ends. If $a=1$, omit its leaf, its support and a leaf at the opposite end. The remaining core path has at least two vertices and stays connected to the selected leaves. Its two ends can force the omitted support and the omitted leaf at the opposite end. The omitted support then forces its own leaf. This contradicts $z_{n-3}=0$, and the same holds if $b=1$.

We have proved that $a,b\ge2$ is necessary. Both supports and the path between them must be chosen, so $z_{n-2}=ab\ge2(p-2)$. This already rules out $p=2,3$. For $p\ge5$, compare the tree consisting of a center with $p-1$ direct leaves and one leg of length $n-p\ge3$. Its coefficient at $n-2$ is $p$. One may omit the last two vertices of the leg, or its last vertex and one direct leaf. These exhaust the possibilities because the center is required, at most one direct leaf may be absent, and the chosen part of the leg is a prefix. Since $2(p-2)>p$, no least graph exists for $p\ge5$.

### Four leaves

The two-ended path with $a=b=2$ has the polynomial stated in the theorem. To prove leastness it suffices to show $z_{n-2}\ge4$ in every connected graph with four leaves and $n\ge7$.

If there is a non-cut nonleaf $v$, delete $v$ together with any one leaf. The deletion leaves a connected graph because $v$ is non-cut and cannot be a support. The vertex $v$ has at least two neighbors and at least one is distinct from the omitted leaf's support. This neighbor can force $v$, so all four choices count.

Otherwise all non-cut vertices are leaves. Three or more supports give at least five choices of leaves at distinct supports. With fewer supports, the cycle argument and the trimmed-tree argument above force a path between two supports. A $2+2$ distribution gives four pairs directly. For a $1+3$ distribution, the three pairs at distinct supports are supplemented by deleting the sole leaf and its support. The new endpoint forces the omitted support, which forces the leaf. This proves the lower bound and completes the $p\ge2$ cases.

## 3. One leaf

There must be a cycle, since a nontrivial tree has at least two leaves. By observation 4 the minimum of $z_{n-1}$ is at least three, attained by a triangle with a path appended. In fact equality forces this graph. Every cycle must be a triangle. Two distinct triangles sharing an edge would give a four-cycle. Two triangles meeting in just one vertex give a tree subgraph with four leaves by deleting the edge opposite their common vertex in each. For disjoint triangles, take a shortest connecting path and delete in each triangle the edge opposite the path's endpoint. This again gives four leaves. Thus equality implies a single triangle and only one appended path.

This minimizer has a connected forcing pair on the triangle. For $n\ge5$ a clique on $n-1$ vertices with one leaf added has no such pair. Only the leaf has degree at most two, and its edge cannot initiate forcing. This proves nonexistence of a least polynomial for $n\ge5$. For $n=4$ the triangle with one leaf is the only possibility.

### No greatest polynomial for $n\ge6$

Let $u$ be the support of the single leaf $w$. A connected set omitting $u$ and just one other vertex must omit $w$. Therefore
$$
z_{n-2}\le \binom{n-1}{2}+1.
$$
This is attained by joining $u$ to all vertices of a path on $n-2$ vertices and to $w$. If $u,w$ are omitted, the remaining path is connected and forces both. If $u$ is present, the remaining graph is connected. Any two path vertices have different neighborhoods outside that pair in a path of at least four vertices, so observation 2 applies. For a path vertex and the leaf, a path neighbor distinguishes them.

A greatest graph must attain this bound and also $z_{n-1}=n-1$, attained by a cycle with a single leaf. Suppose both equalities hold. Every vertex other than $u$ is non-cut, and $G-\{u,w\}$ is connected. The support $u$ must have degree at least three, since otherwise its only nonleaf neighbor would be a cut vertex.

Every degree-two vertex $a$ must be adjacent to $u$. Otherwise omitting its two neighbors would be allowed by the bound's equality yet isolate $a$. Let $b$ be its other neighbor. Two such vertices cannot share the same $b$, by observation 2. Nor can $b$ itself have degree two, as then $a,b$ would form a component of $G-\{u,w\}$ separate from the rest. Consequently the degree-two vertices inject into the remaining nonleaf vertices other than $u$, and there are at most $(n-2)/2$ of them.

The edge $uw$ cannot start forcing. Every other connected forcing pair needs an endpoint of degree two, giving at most $n-2$ such pairs. But a cycle of length $n-1$ with one leaf has $n-1$ connected forcing pairs, one for each cycle edge. This contradiction rules out a greatest polynomial.

### Order five

Delete the leaf $w$. In the remaining connected graph $H$ of order four, all vertices except possibly $u$ have degree at least two. If $u$ has degree one in $H$, its removal leaves a triangle. Otherwise $H$ is a four-cycle, a complete graph minus one edge, or a complete graph. The following is the full list, obtained by checking edges and pairs of omitted vertices using observation 2 and the rule for the initial force.

| $H$ and location of $u$ | $z_2$ | $z_3$ | $z_4$ |
|---|---:|---:|---:|
| Triangle with an appended vertex $u$ | 3 | 3 | 3 |
| Four-cycle | 4 | 6 | 4 |
| Complete minus an edge, $u$ of degree two | 2 | 6 | 4 |
| Complete minus an edge, $u$ of degree three | 4 | 6 | 4 |
| Complete | 0 | 4 | 4 |

The singleton coefficient is zero throughout, since the only possible starting vertex is the leaf and the graph contains a cycle. Thus the four-cycle with a leaf attains the greatest polynomial.

## 4. No leaves

For orders three and four the only graphs are a triangle at order three and a four-cycle, complete graph minus an edge, or complete graph at order four. At each order the complete graph gives a least polynomial and the cycle a greatest. At order four both noncomplete possibilities have $z_2=z_3=4$.

For $n\ge5$ two triangles joined by a path of length $n-5$, with length zero meaning identification of the two designated vertices, give $z_{n-1}=4<n$. Hence a least graph must have a cut vertex $v$. Choose two distinct components of $G-v$, and in each choose a leaf of a spanning tree of $G$ rooted at $v$. Omitting these two vertices leaves the rest of the spanning tree connected. Each omitted vertex has degree at least two in $G$, so it has a neighbor distinct from $v$ in its own component that can force it. Thus $z_{n-2}>0$, whereas the complete graph has $z_{n-2}=0$. No least graph exists.

For $n\ge6$ the wheel consisting of an $(n-1)$-cycle and one universal vertex attains $z_{n-2}=\binom n2$. Indeed any pair can be removed without disconnecting the remainder, and the two omitted vertices have different neighbors outside the pair, since the rim has length at least five. Any graph attaining this coefficient must have minimum degree at least three, as otherwise omitting both neighbors of a degree-two vertex isolates it. Thus $z_2=0$, below the value on a cycle. There is no greatest polynomial.

For $n=5$, the cycle has $z_2=5$ and the complete graph minus two disjoint edges has $z_3=8$ by observation 2. A contender must therefore have at least three vertices of degree two, since every forcing edge needs one such endpoint. With five degree-two vertices the graph is the cycle and $z_3=5$. With four, the remaining vertex has degree four by parity and is a cut vertex, so $z_4<5$. With exactly three degree-two vertices, at most one edge joins two of them, or fewer than five edges would be incident with them. If there is no such edge, each of the three has the same two neighbors, so a connected pair cannot force the other two. If there is one such edge, the two higher-degree vertices must be adjacent and each have degree three by degree counting. This graph is a five-cycle with a chord. Label the cycle $0,1,2,3,4,0$ with chord $02$. Omitting $\{0,2\}$, $\{0,3\}$ or $\{2,4\}$ disconnects the remainder, so at most seven pairs count. In particular the required value eight is impossible. This proves the theorem. $\square$

## Scope and reproducibility

The result treats the common lower and upper elements for connected graphs. It is one answer to the broader comparison program in Problem 6.7(2). It makes no claim to classify every pairwise comparison or to settle unimodality.

**verify_connected.py** independently tests the assertions from the coloring rule on one representative of every isomorphism class at small orders. With the option `--through 8`, it checked all 2,950,977 nonempty subsets of 12,111 connected graphs of orders three through eight, covering 32 families. Every case matched the theorem. The proof is by the preceding graph arguments.

This draft was produced by an OpenAI Codex agent with AI-assisted literature searches and verification. It has not been peer reviewed or formally verified. Publication priority has not been established.
