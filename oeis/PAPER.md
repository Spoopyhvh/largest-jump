# Marked piles and the continued fraction for involutions avoiding 4321 and 4231

*Research note · 29 December 2026 · AI-generated draft for independent review*

**Abstract.** Barnabei, Castronuovo and Silimbani gave a continued fraction for these involutions by length and descents. Their §9 asks for a combinatorial proof. We decompose a path between consecutive horizontal steps, group its open levels into piles, and mark some piles. The number of marks changes by at most one. First returns in the resulting weighted walk give their full bivariate fraction. The construction also tracks fixed points. For every positive real choice of the two statistic weights, the length generating function has infinitely many positive real poles in its meromorphic continuation and hence is not D-finite.

## 1. Statement and starting point

Let $I_n$ consist of permutations $\pi$ of $\{1,\ldots,n\}$ satisfying $\pi^2=\mathrm{id}$ that have no subsequence in relative order $4321$ or $4231$. Put

$$
F(x,y,z)=\sum_{n\ge0}\ \sum_{\pi\in I_n}
 x^n y^{\operatorname{des}(\pi)} z^{\operatorname{fix}(\pi)} .
$$

Here a descent is an index $i$ with $\pi(i)>\pi(i+1)$ and a fixed point has $\pi(i)=i$. In [BCS, Lemma 3.10 and Theorem 8.3](https://arxiv.org/html/2609.39952v1#S8), these objects correspond to nonnegative Motzkin paths from height zero to zero. Each step costs $x$. A horizontal step $H$ is a fixed point. Each adjacent pair $UD,UH,HD$ contributes one descent. The additional restriction is that between successive horizontal steps there are at least as many down steps as the height of the earlier horizontal step.

For completeness, draw each transposition as an arc and write $U,D$ at its left and right ends. Nested arcs give $4321$. Without nesting, arcs close in the order they opened, so the entries of each of the three step types form an increasing subsequence. This excludes $4321$ and determines the matching uniquely from the path. Comparing adjacent entries gives the three descent types above.

In an occurrence of $4231$, the first position must be a left endpoint. Otherwise all three subsequent entries in the occurrence would be right endpoints and would have to increase. Similarly the last position is a right endpoint. Neither middle position can be a left or right endpoint by the same monotonicity. Both are fixed points under the arc starting at the first position. Conversely any arc covering two fixed points gives $4231$ together with them. The arcs open at a horizontal step must therefore all close before the next horizontal step. Since they close in order, this is exactly the required down-step condition.

Let $C$ count Dyck paths by length and peaks $UD$. Splitting at the first return gives

$$
C=1+x^2 C(C-1+y),\qquad
s=xC,\qquad c=x(C-1+y).
$$

In particular $c=yx/(1-xs)$ and $s=x+xs c$. We also use

$$
R=\frac1{1-s^2},\qquad P=s^2 R,\qquad
\rho=\frac{sx}{1-sx},\qquad q=\frac{y x^2}{(1-xs)^2}.
$$

All these series have nonnegative coefficients. An individual step of the following walk can carry a whole generating series as its weight.

**Theorem 1.** The total weight of walks from $*$ to $*$, including the empty walk, is $Q=1+zxF(x,y,z)$ on the state set $*,0,1,2,\ldots$ with the following transitions. Multiply **every** listed weight by $z$.

| Source | Destinations in order | Weights before multiplying by $z$ |
|:---|:---|:---|
| $*$ | $*,0,1$ | $s,\ cP,\ csR$ |
| $0$ | $*,0,1$ | $c,\ cP,\ csR$ |
| $m\ge1$ | $m-1,m,m+1$ | $y sR^2 q^m\,(s,\ 1+s^2,\ s)$ |

For $z=1$ this yields exactly [BCS, Theorem 8.18](https://arxiv.org/html/2609.39952v1#S8). The proof below derives the weights directly from path decompositions. The continued fraction then comes from the weighted-path construction of [Flajolet](https://doi.org/10.1016/0012-365X(80)90050-3).

## 2. Cut a block at two canonical places

Append a final horizontal step at height zero to each complete path. It creates no descent. Imagine an initial horizontal step of weight one at height zero. Each block consists of the $U,D$ steps from one horizontal step to the next, followed by the new $H$. Count each block's final $H$ with weight $x$ for now, restoring $z$ once per block at the end. The empty sequence of blocks accounts for the extra $1$ in $Q$.

Use $u$ to mark the current height. Write

$$
p=p(u)=\sum_{k\ge1}(su)^k,\qquad r=1+p .
$$

A **pile** consists of a nonempty consecutive group of open levels, with each level carrying an $s$ decoration. The term $p^h$ represents $h$ ordered piles. We build prefixes as sums of such terms, starting with $1$ for height zero. We will show that the extension by a block takes this form back into itself. The grouping arises in the decomposition, so there is no extra choice of how to group an already counted prefix.

### The required down steps

From height $i>0$, cut just after the $i$-th down step. The part before this cut has a unique expression $(U^*D)^i$, where each star allows an arbitrary number of up steps. No ordering of these steps can go below zero. The height at the cut is the number of up steps produced. Call each factor $U^*D$ a row, one per input level.

Each row has base weight $sx$, using the input decoration and its down step. Each up step carries $xu$. A nonempty run of ups contributes a peak. The very first row contributes $y$ even for an empty run, because it then begins with $HD$.

For an ordinary pile, rows producing no ups have total weight $\rho$. If there is at least one up, the first up and its row cost $ysx^2u$, with arbitrary empty rows before it and after the last up. For every further up, either continue the current row or start another nonempty row after any number of empty rows. The weight per further up is

$$
u\left(x+\frac{ysx^2}{1-sx}\right)=su .
$$

Thus the total weight of an ordinary pile after this cut is

$$
L=L(u)=\rho+q p(u).
$$

For the first pile the initial row is already paid for with weight $ysx$. Each up, including the first, has the same two options just described. Allowing trailing empty rows gives $y\rho r(u)$. Consequently $h\ge1$ input piles give $y\rho r L^{h-1}$ at the first cut.

### The minimum of the remaining path

The remaining $U,D$ path starts at some height $j$ and has no further restriction except nonnegativity. If its minimum is $k$, its first descent to $k$ consists of $j-k$ factors of the form Dyck path followed by $D$. Each costs $s$. The $k$ retained levels contribute $u^k$. The corresponding operation on $u^j$ is therefore

$$
\operatorname{cut}(u^j)=\sum_{k=0}^j u^k s^{j-k}.
$$

From the minimum onward there is a Dyck path, followed by zero or more factors $U$ then a Dyck path, and finally $H$. This is the unique decomposition at the last exits from successive levels. With no new level the weight is $s$. With $\ell\ge1$ new levels, the last Dyck path, if empty, creates $UH$. The resulting weight is $c(su)^\ell$. Altogether the factor for the suffix is

$$
g(u)=s+c p(u).
$$

Write $T_h$ for the output of a block on $p^h$. Then $T_0=g$. For $h\ge1$, the cut splits the ordered output of the rows into retained and discarded levels. We have $r(s)=R$, $p(s)=P$ and $L(s)=\rho+qP=P$. Cutting inside the first group, including both endpoints, gives $rR$. If a later group is the last group with a retained level, it contributes $q p R$ because at least one level of that group is retained. Earlier ordinary groups contribute $L$ and later ones contribute $P$. Hence

$$
T_h= y\rho\,g\,Rr
\left[P^{h-1}+q p\sum_{i=0}^{h-2} L^i P^{h-2-i}\right].
$$

Use $\rho g=sL$, which follows from $\rho c=sq$, and separate the two choices in $L=\rho+q p$ in the first term. This gives

$$
\boxed{\displaystyle
T_h= y s R r\left[
\rho P^{h-1}+q p\sum_{i=0}^{h-1} L^i P^{h-1-i}
\right] .}
\tag{1}
$$

All expressions are positive sums of products of pile weights and series independent of $u$. This proves the claimed closure under extension. Each empty sum is zero.

## 3. Marking piles gives nearest-neighbor steps

For each pile of size $j$, add a second $s$ decoration to each of its levels, with an option to leave the first level without this second decoration and mark the pile instead. A mark costs $t$. Thus one pile now has weight

$$
\sum_{j\ge1}(s^{2j}+t s^{2j-1})=P+sRt .
$$

We distinguish no piles (state $*$) from a positive number of piles with no marks (state $0$). With $m>0$ marks we record just $m$. The marked weights of $r$ and $L$ are $R(1+st)$ and $P+q sR t$ respectively.

For zero piles the output $g=s+cp$ gives the first row of the table. For $h\ge1$ consider (1). Its first summand gives

$$
c P^h(1+P+sRt),
$$

because $ysR\rho=cP$. This accounts for all unmarked inputs, of weight $P^h$, with the three destinations in the second row.

In the second summand, distinguish the **rightmost marked input pile**. Piles to its left may be marked or unmarked, and those to its right are unmarked. Each input mark gains a factor $q$. At the distinguished pile the extra factor $1+s/t$ allows the mark to be kept or removed. Indeed,

$$
q(P+sRt)=(1+s/t)\,q sR t .
$$

The factor from $r$ also allows one new mark. Explicitly the marked second summand is

$$
ysR^2(1+st)(1+s/t)
\sum_{m=1}^h \binom{h}{m}P^{h-m}(q sRt)^m .
$$

Its output always has at least one pile by the explicit $p$ in (1). For $m$ input marks the three possible changes $-1,0,1$ therefore have weights $ysR^2q^m(s,1+s^2,s)$, including when the last mark disappears.

This computation gives the table for every $h$ separately. By additivity it also gives the table after every number of blocks. A prefix returns to height zero exactly when it has no piles. Restoring $z$ per block proves Theorem 1. In particular the marks are an auxiliary way to count prefixes. A return to $*$ has no leftover marks or decorations.

## 4. First returns recover the fraction

Take $z=1$ for comparison with BCS. Write $a_m=ysR^2q^m$ for $m\ge1$ and let $E_m$ count walks from $m$ to $m$ staying at or above $m$. A loop or an up step, an excursion and a down step gives

$$
E_m=\frac{1}{1-a_m(1+s^2)-a_m a_{m+1}s^2 E_{m+1}}.
$$

Let $\Phi_m=1/(R^2 E_m)$. Then

$$
\Phi_m=(1-s^2)^2-ys(1+s^2)q^m
-\frac{y^2s^4q^{2m+1}}{\Phi_{m+1}}.
$$

From either lower state the weight of reaching $0$ in one step or via $1$ with an excursion is

$$
A=cP+csR\,E_1 a_1 s.
$$

A first return to $*$ either costs $s$ directly, or reaches $0$, repeats such excursions, and takes the edge of weight $c$. Thus

$$
Q=\frac{1}{1-s-cA/(1-A)}.
$$

Put $b=s-c=(1-y)x$, $\sigma=1-bs$ and $\xi=c/(1-c-A)$. Since $c\sigma=ys$ and $q=ys^2/\sigma^2$, we obtain

$$
\xi=\frac{ys(1-s^2)}
{\sigma(1-s^2)-ys-y^2s^4 q/\Phi_1},\qquad
F(x,y,1)=\frac1x\left(\frac{1+\xi}{1-b(1+\xi)}-1\right).
$$

The equation for $s$ gives $xs^2-(1+(1-y)x^2)s+x=0$ with $s(0)=0$. This is precisely the series denoted $u_0$ in BCS. All infinite sums above are coefficientwise finite because each block has positive length.

## 5. Poles for every positive choice of weights

**Theorem 2.** For every fixed real $y,z>0$, $F(x,y,z)$ extends meromorphically to $|x|<\alpha=(1+\sqrt y)^{-1}$ and has infinitely many poles in $(0,\alpha)$. It is not D-finite in $x$. The multivariate series is therefore not D-finite either.

**Proof.** The quadratic for $s$ has discriminant

$$
\left(1-(1+\sqrt y)^2 x^2\right)
\left(1-(1-\sqrt y)^2 x^2\right).
$$

Its small root is analytic for $|x|<\alpha$, increasing to $1$ on the positive radius. There $q=yx^2/(1-xs)^2$ increases to $1$. Nonnegative coefficients show that on every smaller closed disk $|s|$ and $|q|$ are bounded strictly below $1$.

At height $m\ge1$, let

$$
w_m=zysR^2 q^m,\qquad U_m=s w_m,\qquad L_m=(1+s^2)w_m .
$$

These give the weights of either adjacent move and of the loop respectively. Fix $r<\alpha$. Take $K$ sufficiently large that on $|x|\le r$ the absolute row sums $|L_m|+2|U_m|$ are at most $1/2$ for $m>K$. The generating function $h$ of walks from $K+1$ to their first hit of $K$ is analytic on $|x|<r$ by uniform convergence, since the contributions from walks of length $j$ are bounded by $2^{-j}$ in absolute sum. In particular $0\le h(x)\le1$ for $0\le x\le r$.

Consider the tridiagonal matrix $M$ indexed by $0,\ldots,K$ with entries

$$
\begin{aligned}
M_{00}&=\frac{1-zs}{1-zb}-zcP,& M_{01}&=-zcsR,\\
M_{mm}&=1-L_m\quad(1\le m<K),&
M_{KK}&=1-L_K-U_K h,\\
M_{m,m-1}&=-U_m\quad(1\le m\le K),&
M_{m,m+1}&=-U_m\quad(1\le m<K).
\end{aligned}
$$

This is an exact finite matrix. Its last diagonal includes every excursion above $K$. To see the relation to $Q$, let $d_j$ generate first hits of $j-1$ from $j$. Then $d_{K+1}=h$ and

$$
d_j=\frac{U_j}{1-L_j-U_j d_{j+1}}.
$$

Eliminating from the last row upward gives $(M^{-1})_{00}=[(1-zs)/(1-zb)-A_z]^{-1}$ where $A_z=zcP+zcsR\,d_1$. The same two lower states as in §4 now give

$$
Q=\frac{1-A_z}{1-zs-(1-zb)A_z}
=\frac{1}{1-zb}+\frac{zc}{(1-zb)^2}(M^{-1})_{00}.
\tag{2}
$$

The matrix is the identity at $x=0$. Its inverse is meromorphic on the smaller disk by the determinant formula, even if $1-zb$ has an isolated zero. Equation (2) holds near zero and furnishes meromorphic continuation. As $r$ varies these continuations agree by uniqueness.

Choose $x_0\in(0,\alpha)$ so that $1-zb$ does not vanish on $[x_0,\alpha)$. There is at most one zero to avoid. For real $x$ in that interval both members of every off-diagonal pair are strictly negative. A positive diagonal similarity makes $M$ symmetric by replacing the pair $-a,-d$ with $-\sqrt{ad}$ in both positions. Its eigenvalues are real and vary continuously with $x$.

At $x_0$ the number of negative eigenvalues is bounded independently of large $K$. Indeed, choose $J$ with $L_m(x_0)+2U_m(x_0)\le1/2$ for $m\ge J$. The principal submatrix on $J,\ldots,K$ is strictly diagonally dominant with positive diagonal, including the correction $U_K h$. Its eigenvalues are positive, as is seen by using a largest component of an eigenvector in the corresponding row. After symmetrizing, this gives a positive subspace of codimension $J$, so at most $J$ eigenvalues are negative.

Conversely, each fixed $L_m$ tends to infinity as $x\uparrow\alpha$. For any integer $N>0$ choose $x_1\in(x_0,\alpha)$ so that $1-L_m(x_1)<0$ at the first $N+J$ odd indices. Choose $r>x_1$ smaller than $\alpha$ and take $K$ larger than all those indices and large enough for the tail bound. These nonadjacent coordinates span a negative definite subspace at $x_1$. Thus the negative eigenvalue count rises by at least $N$.

At every singular point in $[x_0,x_1]$ the nullspace has dimension one. The first coordinate determines the whole null vector by the row recurrence and cannot be zero for a nonzero vector. Hence at most one eigenvalue can cross zero at a time, giving at least $N$ distinct singular points. Each is a genuine pole. Indeed, for the symmetrized matrix the adjugate at such a point is a nonzero constant times $vv^\mathsf{T}$ for a null vector $v$. The $00$ cofactor is nonzero because $v_0\ne0$, and diagonal similarity preserves the $00$ inverse entry. The factor multiplying that entry in (2) is finite and nonzero throughout the interval.

As $N$ is arbitrary, there are infinitely many poles. At any pole of a meromorphic solution of a nontrivial polynomial-coefficient linear differential equation, the leading coefficient must vanish, since the highest derivative has strictly highest pole order. A nonzero polynomial cannot vanish at all these points. A multivariate D-finite series would satisfy such an equation in $x$ that stays nontrivial at generic positive values of the other variables. This is also impossible. $\square$

The positivity hypothesis matters. With $y=0$ only the increasing involution remains at each length, giving $1/(1-zx)$. With $z=0$ the eligible paths are Dyck paths and the answer is $C$.

## 6. Checks and prior work

The companion file [verify.py](verify.py) enumerates involutions directly through length 10 and compares the joint descent and fixed-point counts with a separate dynamic program on the original paths. The path program matches all 33 terms displayed in [OEIS A399659](https://oeis.org/A399659). It also agrees with both the marked walk and the published bivariate continued fraction through length 40 at the 42 integer weights $y=0,\ldots,41$, with $z=1$.

For each tested $y$ the program also compares the paths and the marked walk at $z=123^{40}+1$. This integer packs all fixed-point counts into separate digits. Both sides have nonnegative coefficients in $z$ and their common total at $z=1$ is bounded by $3^{40}41^{40}$, so there are no carries. The 42 values of $y$ suffice because every occurrence of $y$ in the series construction costs at least one power of $x$, and the extra $H$ brings the tested degree in $x$ to 41. These are finite checks. The proofs above do not depend on them.

The source is M. Barnabei, N. Castronuovo and M. Silimbani, [*Involutions avoiding 4321 and another pattern of length four*](https://arxiv.org/abs/2609.39952), 2026. The combinatorial-proof request is in [§9](https://arxiv.org/html/2609.39952v1#S9) and the D-finiteness question is 8.17. The original continued fraction is theirs.

For the specialization $y=z=1$, [Left to Solve](https://lefttosolve.com/p/oeis-a399659) records a previous Lean-accepted non-P-recursiveness proof, with statement review pending in the record consulted. We do not claim priority for this case. The present arguments give a positive weighted-path derivation of the bivariate fraction and a pole theorem for arbitrary positive descent and fixed-point weights. This draft was generated and checked computationally by AI agents. It has not been refereed or formally verified.
