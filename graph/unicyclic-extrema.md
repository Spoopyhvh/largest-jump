# Connected zero forcing on graphs with one cycle

*Research note · 29 December 2026 · AI-generated draft for independent review*

## Question and result

Color a set of vertices blue. A blue vertex with exactly one white neighbor may turn that neighbor blue. A set is **connected zero forcing** if it induces a connected graph and these moves can color every vertex blue. Write $z_j(G)$ for the number of such sets of size $j$, and put
$$
Z_G(x)=\sum_{j=0}^n z_j(G)x^j.
$$
We order these polynomials coefficientwise. A greatest element dominates every other polynomial. A maximal element has no strictly larger polynomial in the family. A maximal polynomial need not dominate every other one.

The last part of [Mukherjee and Ray, Problem 6.6, p. 23](https://arxiv.org/pdf/2611.10985v4#page=23) asks about the existence of simultaneous coefficientwise extrema among connected simple unicyclic graphs of order $n$ with $p$ leaves. We give a classification for every feasible pair with $p>0$. A prior public [TrureTuring calculation and proof report](https://github.com/the-omega-institute/trureturing/issues/30379#issuecomment-6877469887) already gave a negative instance at $(n,p)=(5,2)$. Our contribution here is the general classification and the list of maximal one-leaf graphs. We make no priority claim.

**Theorem.** Let $p\ge1$ and $n\ge p+3$. Then the following table is exact, with uniqueness up to isomorphism in each positive case.

| Parameters | Least element | Greatest element |
|---|---|---|
| $p=1$, $4\le n\le6$ | Triangle with an attached path of length $n-3$ | $(n-1)$-cycle with one leaf |
| $p=1$, $n\ge7$ | Triangle with an attached path of length $n-3$ | None |
| $p\ge2$ | None | None |

Moreover, for $p=1$ the maximal polynomials correspond exactly to cycle lengths
$$
\min\{n-1,\lfloor n/2\rfloor+2\}\ \le c\le n-1.
$$
There are $\max\{1,\lceil n/2\rceil-2\}$ of them, all distinct.

These are precisely the feasible positive parameters, since a cycle uses at least three nonleaves and one can attach $p$ leaves to a cycle of length $n-p$.

## 1. Two observations

Let $c$ be the length of the unique cycle. Removing its edges leaves a rooted tree at each cycle vertex. Call a root occupied if its tree is nontrivial, and let $q$ be the number of occupied roots. Each occupied root has a leaf in its tree, so $1\le q\le\min(c,p)$.

* A connected zero forcing set must contain at least two cycle vertices. With none, a connected initial set lies in one attached tree. Once its root turns blue it still has two white cycle neighbors. The same obstruction holds if only one cycle vertex belongs to the set, since connectivity prevents any other attached tree from containing blue vertices.
* Omitting a single vertex leaves a zero forcing set, as any neighbor can color the missing vertex. The remaining set is connected exactly when the omitted vertex is a leaf or an unoccupied cycle vertex. Every other vertex is a cut vertex. Consequently
$$
z_{n-1}(G)=p+c-q. \tag{1}
$$

## 2. At least two leaves

**No greatest element.** By (1), $z_{n-1}\le n-1$. Equality requires $c=n-p$ and $q=1$, so all $p$ leaves must be adjacent to a single cycle vertex $u$. This graph attains equality. To force it, at most one of the $p$ leaves can be initially white, as two such leaves would permanently block their only neighbor from coloring either one. Together with the two-cycle-vertex requirement this gives $z_p=0$.

Keep the same cycle and move one leaf from $u$ to a cycle neighbor $v$. Let $w$ be the other cycle neighbor of $u$. Start with $u,w$ and $p-2$ of the leaves at $u$. This is a connected set of size $p$. From $w$ the force proceeds around the cycle away from $u$ to $v$. Now $u$ and $v$ can each color their remaining leaf. This works also on a triangle. Thus $z_p>0$ for the new graph. The unique maximizer of (1) cannot be greatest.

**A common comparison graph for lower bounds.** Take a triangle, extend a path of length $h=n-p-3$ from one cycle vertex, and attach $p$ leaves to the far end. For $h=0$ attach the leaves directly to the cycle vertex. Denote the graph by $B$. At least $p-1\ge1$ of its leaves must be initially blue. Connectivity to the two required cycle vertices then forces all $h$ off-cycle path vertices into the set. Consequently
$$
z_j(B)=0\qquad (j<n-2),
$$
since $2+h+(p-1)=n-2$.

**No least element for $p\ge3$.** The minimum of (1) is $p$. It is attained by occupying all three vertices of a triangle, distributing the $p$ leaves among them and subdividing a pendant edge as needed. Every minimizer must have $c=q\ge3$. Select one leaf from each of three distinct occupied roots' trees. Their neighbors are distinct. Omitting just these leaves leaves a connected graph, and their three neighbors can color them. Hence every minimizer of (1) has $z_{n-3}>0$, which exceeds the corresponding coefficient of $B$.

**No least element for $p=2$.** The minimum of (1) is $3$ and requires $c=3,q=2$. These graphs are triangles with a path of positive length at each of two roots. The unoccupied vertex and either occupied root form a connected zero forcing pair. The unoccupied vertex colors the third cycle vertex, and the two paths can then be forced outwards. Thus $z_2>0$, whereas $z_2(B)=0$ since $n\ge5$.

## 3. Exactly one leaf

With just one leaf the graph must consist of a cycle of length $c$ and a single path of length $L=n-c\ge1$ attached at a root $u$. Denote its polynomial by $P_c$. Every connected forcing set uses either the whole cycle or a contiguous arc of $j\ge2$ vertices. An arc avoiding $u$ uses no path vertices. An arc containing $u$ may include any initial segment of the path, including the empty one. Each such choice forces the graph. For a proper arc an endpoint other than $u$ can force into the gap. If $u$ is in the gap, forces from the two ends can cover the cycle up to $u$, whereupon the path is forced. The whole-cycle case is immediate.

Of the $c$ arcs with $2\le j<c$, exactly $j$ contain $u$. With $H_L=1+x+\cdots+x^L$ this gives
$$
P_c=\sum_{j=2}^{c-1}(c-j)x^j+
 H_L\left(\sum_{j=2}^{c-1} jx^j+x^c\right). \tag{2}
$$

**Least element.** For $2\le k<c$, arcs of size $k$ alone give at least $c$ choices. For $c\le k<n$, use the whole cycle and $k-c$ path vertices, or a $(c-1)$-vertex arc containing $u$ and $k-c+1$ path vertices. This again gives at least $c$ choices. For $c=3$, (2) yields exactly three choices at each $2\le k<n$. The triangle therefore gives the unique least polynomial.

**Example at seven vertices.** A six-cycle with one leaf has six forcing pairs. A five-cycle with a two-edge path has only five. Count sets of four instead and the order reverses. The five-cycle has ten and the six-cycle has nine.

The same two counts settle nonexistence for every $n\ge7$. A cycle of length $c$ gives exactly $c$ winning pairs. Only $c=n-1$ could win at every size. Its winning sets of four are the $n-1$ four-vertex arcs and three triples through the root with the leaf, giving $n+2$. With $c=n-2$, the two-edge path gives two more choices using just a cycle edge through the root and both path vertices. The total is $(n-2)+3+2=n+3$.

**Maximal elements.** Suppose $c\le n-2$, so $L\ge2$. Subtraction in (2) gives
$$
P_{c+1}-P_c=\sum_{j=2}^c x^j+
 H_{L-1}\left((c-1)x^c+x^{c+1}\right)
 -x^L\left(\sum_{j=2}^{c-1}jx^j+x^c\right). \tag{3}
$$
If $2c\le n+2$, equivalently $L+2\ge c$, no negative term occurs below degree $c$. At each degree from $c$ to $n-1$ the positive terms contribute $c$ and the subtraction costs at most $c-1$. Degree $n$ cancels. The coefficient at degree two increases, so $P_c$ is strictly dominated by $P_{c+1}$.

Now let $2c>n+2$ and take any $d>c$. Put $s=d-c$. At degree $k=c-1$, formula (2) gives a gain of $s$ from root-avoiding arcs when passing from $c$ to $d$. But the minimum allowed length of an arc containing $u$ increases from $k-L\ge2$ to $k-L+s$. Exactly $s$ lengths are lost, since $n-d\ge1$, and each lost length contributed at least two choices. Therefore $[x^{c-1}]P_d<[x^{c-1}]P_c$. Conversely $[x^2]P_d=d>c=[x^2]P_c$. Hence these two polynomials are incomparable. Shorter cycles can never dominate longer ones because of degree two.

The top length $n-1$ is always maximal. Together these comparisons give the claimed list and count. A greatest polynomial exists exactly when this finite list has one member, namely for $4\le n\le6$. This completes the proof. $\square$

## Scope and checks

This argument concerns the extrema question only. Problem 6.6 also asks about a general counting formula and unimodality. The classification does not assume either assertion.

With the option `--through 11`, the accompanying **verify.py** checks all 2,837 unlabelled unicyclic graphs with leaves on at most 11 vertices. It tests all 4,515,451 nonempty vertex sets directly from the coloring rule, covering 36 families. Every case matched the theorem. The proof above applies to every feasible order.

This note was drafted by an OpenAI Codex agent with AI-assisted research and computation. It has not been peer reviewed or formally verified.
