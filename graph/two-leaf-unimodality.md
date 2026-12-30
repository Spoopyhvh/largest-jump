# Unimodality with two leaves and one cycle

*Research note · 29 December 2026 · AI-generated proof draft*

**Theorem.** For every finite connected simple graph with exactly one cycle and exactly two leaves, the connected zero forcing polynomial is unimodal.

This settles the two-leaf case of the unimodality question in [Mukherjee and Ray, Problem 6.6, p. 23](https://arxiv.org/pdf/2611.10985v4#page=23). The question for arbitrary numbers of leaves remains outside this result. The separate [extrema note](unicyclic-extrema.md) concerns simultaneous coefficientwise comparisons between graphs.

## 1. Choices on the cycle and paths

A blue vertex with exactly one white neighbor may turn that neighbor blue. A connected zero forcing set induces a connected subgraph and, when colored blue initially, allows all vertices to become blue. If $z_i$ counts such sets of size $i$ on $n$ vertices, use the polynomial
$$
 Z(t)=\sum_{i=0}^n z_i t^{n-i}.
$$
Its exponent counts omitted vertices. Reversing the coefficients preserves unimodality, meaning that they first weakly increase and then weakly decrease.

Let $c$ be the cycle length. Each component after removing the cycle edges is a tree rooted at a cycle vertex. Each nontrivial tree contributes a leaf. There are exactly two possibilities.

* Two distinct cycle vertices carry paths of lengths $p,q$ in edges.
* One cycle vertex starts a possibly empty stem leading to a fork with two paths of lengths $p,q$.

Indeed each branching into two or more children requires at least that many descendant leaves. We take $1\le p\le q$.

Any connected forcing set contains at least two cycle vertices. Otherwise, at the moment the first cycle vertex is blue, both its cycle neighbors remain white and no other attached tree contains a blue vertex. By connectivity, the selected cycle vertices form the entire cycle or one arc. The selected vertices of each pendant path form a prefix from its attachment point. Write
$$
 H_m=1+t+\cdots+t^m,\qquad
 C=1+\sum_{j=1}^{c-2}(c-j)t^j .
$$
The polynomial $C$ counts arcs containing a prescribed cycle vertex by the number of omitted vertices, including the full cycle. For a gap of $j>0$ omitted vertices there are $c-j$ arcs containing that vertex.

<!-- page -->

## 2. A single fork

The fork must be selected with at least one of the two path prefixes nonempty. Otherwise the fork could never force either first child. Connectivity then requires the stem and its cycle root. Conversely, all such choices force. If the cycle is incomplete, an endpoint of the chosen arc other than the root can force through the entire gap. The paths can then be finished, because the fork has at most one missing child. Thus
$$
 Z(t)=C(t)\big(H_p(t)H_q(t)-t^{p+q}\big).
$$

This product is log-concave with no internal zeros. Here log-concavity for a nonnegative sequence $f$ means $f_i^2\ge f_{i-1}f_{i+1}$. Both $C$ and the $H_m$ have this property by inspection. Deleting the last coefficient of a positive log-concave sequence preserves the property.

For completeness, convolution also preserves log-concavity for sequences positive on an interval and zero elsewhere. The matrix with entries $f_{j-i}$, indexed by nonnegative integers $i,j$, has nonnegative two-row, two-column minors. Indeed the two factors in a minor's positive product have indices between those of the negative product, with the same sum. The inequality follows from the decreasing successive ratios on the positive interval, or immediately if an outer factor is zero. Matrix multiplication gives convolution, and each such minor of a product is the sum over increasing pairs of intermediate indices of the products of the corresponding minors, by expanding the determinant. These sums are finite here. Adjacent minors give log-concavity, and the positive support remains an interval. Decreasing successive ratios imply unimodality.

## 3. Two distinct attachment points

Write $u,v$ for the two roots. Let $a,b$ be the numbers of intervening cycle vertices along the two routes between them, so $a+b=c-2$. For each path, choose how many vertices to omit from the far end, between zero and its length. Call a path empty when all its off-cycle vertices are omitted, regardless of the status of its root.

If neither path is empty, both roots are required. Every possible arc then forces, since neither root has an omitted first child. The polynomial counting the choices of cycle gap is
$$
 A=1+T_a+T_b,\qquad T_r=\sum_{j=1}^r(r+1-j)t^j.
$$

<!-- page -->

If exactly one path is empty, only the root of the nonempty one is required. The gap polynomial is $C$. Indeed when both roots are selected, an endpoint other than the root of the empty path can force through the gap. When the latter root lies in the gap, force inward from the two ends until that root is the last white cycle vertex, then finish the paths.

If both paths are empty, denote the gap polynomial by $D$. We need just
$$
 D_0=1,\qquad D_1\le c,\qquad D_j\le D_{j-1}\quad(j\ge2),
$$
where subscripts denote coefficients. To prove the last inequality orient the cycle and shorten a valid gap by making its first vertex blue. The selected set stays connected. Any superset of a forcing set still forces by following the same moves and skipping targets already blue. The shortened gap is nonempty, so its oriented start determines the deleted vertex uniquely. This proves injectivity.

Consequently
$$
 Z=H_{p-1}H_{q-1}A+
 (t^p H_{q-1}+t^q H_{p-1})C+t^{p+q}D. \tag{1}
$$
Both $A_j$ and $C_j$ decrease weakly for $j\ge1$, and the first step of $C$ satisfies $C_1-C_0=c-2=A_1$.

## 4. One change of sign

Extend each sequence by zero outside its support. Write $\Delta F_h=F_h-F_{h-1}$ and set $B=H_{p-1}A$, $r=p+q$. Multiplication of (1) by $1-t$ gives
$$
 \Delta Z_h=B_h-B_{h-q}+C_{h-p}+C_{h-q}
              -2C_{h-r}+\Delta D_{h-r}. \tag{2}
$$

For $0\le h<q$ the right side is nonnegative. For $q\le h<r$ it becomes
$$
 B_h+C_{h-p}+\left(C_{h-q}-\sum_{j=0}^{h-q}A_j\right). \tag{3}
$$
At $h=q$ this equals $B_q+C_{q-p}\ge0$. The first term decreases weakly for $h\ge q$ since $B_{h+1}-B_h=A_{h+1}-A_{h+1-p}\le0$. The parenthesis decreases weakly because $\Delta C_j\le A_j$ for $j\ge1$.

<!-- page -->

The middle term of (3) also decreases weakly, except possibly in passing from $h=q$ to $q+1$ when $p=q$. The starting value of (3) is nonnegative, so the exception cannot create a rise after a strict fall of $Z$.

At $h=r$, use $\Delta B_h=A_h-A_{h-p}$, $A_0=C_0=D_0=1$ and (2) to get
$$
 \Delta Z_r-\Delta Z_{r-1}
 \le -A_p+\Delta C_q+\Delta C_p.
$$
For $p\ge2$ this is nonpositive. For $p=1$ the preceding index $r-1=q$ still has $\Delta Z_q\ge0$.

At the following index the same subtraction gives
$$
\begin{aligned}
 \Delta Z_{r+1}-\Delta Z_r
 &\le A_1-A_{p+1}+\Delta C_{q+1}+\Delta C_{p+1}
       -2\Delta C_1+D_1-2\\
 &\le 0,
\end{aligned}
$$
using $\Delta C_1=A_1=c-2$ and $D_1\le c$.

Finally $\Delta Z_h\le0$ for $h\ge r+2$. To see this, fix the number $s\le r$ of omitted path vertices on the two paths, specifying each path separately. The remaining gap polynomial is one of $A,C,D$. Its coefficient at $h-s\ge2$ is no larger than its preceding coefficient. Summing over the choices proves the assertion. There can therefore be no positive first difference after a negative one. This proves the theorem. $\square$

## Scope and verification

The cycle decomposition specializes the rooted approach described in the [TrureTuring dossier](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/). The proof above uses only the coloring rule. It establishes unimodality for exactly two leaves and makes no general log-concavity claim.

[The verification script](verify_unimodality.py) checks all 230 two-leaf graphs up to 11 vertices, including 130 forks and 100 graphs with distinct roots. It determines $D$ by testing the cycle arcs directly, then compares the formulas with enumeration of all 265,562 nonempty blue sets. Every coefficient and unimodality check passed. The finite checks supplement the proof.

This AI-generated note has not received external peer review or formal verification. No publication priority is claimed.
