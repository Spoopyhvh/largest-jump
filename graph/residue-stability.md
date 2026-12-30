# Eventual residue stability for connected zero forcing on trees with up to 33 leaves

*Research note · 29 December 2026 · AI-generated proof draft with a finite certificate*

## Statement

A blue vertex may color its unique white neighbor. A connected zero forcing set induces a connected subgraph and can color the entire graph by this rule. Let $Z_T(x)$ count these initial sets by size. For fixed $n,p$, partially order the distinct polynomials of $n$-vertex trees with $p$ leaves by coefficientwise comparison. A polynomial is maximal if no other polynomial strictly dominates it. Let $M(n,p)$ count the distinct maximal polynomials. This counts pairwise incomparable maximal elements, irrespective of how many trees realize the same polynomial.

**Theorem.** For every fixed integer $5\le p\le33$,
$$
M(n+p,p)=M(n,p)
$$
for all sufficiently large $n$. The threshold may depend on $p$.

This is a bounded-leaf result for [Mukherjee and Ray, Conjecture 6.4, version 4, p. 23](https://arxiv.org/pdf/2611.10985v4#page=23). Their treatment of five leaves gives the first case directly. We prove the result for $6\le p\le33$. There is no upper bound on the order of the trees in the conclusion.

We use the profile method of [Mukherjee and Ray, Theorem 5.7](https://arxiv.org/pdf/2611.10985v4#page=17), [He, §3](https://worldresearchstate.com/research/papers/WRS-P011929/v/1/), and [Schubr, §§2–3](https://research.luminaryoddities.org/LO-2026-0810/v/1/read). Schubr proves eventual comparison for unequal numbers of groups and leaves the general residue question open. We give the needed reduction below. The additional argument treats equal numbers of groups by reading coefficient signs from the two ends and bounding the intervening sums with elementary spline estimates.

## 1. A finite family on each residue class

The smallest subtree containing all branch vertices (degree at least three) is the core. All its vertices must be initially blue. Indeed an omitted branch vertex could be approached from just one direction because the initial set is connected. On first becoming blue it would still face at least two entirely white branches. Connectivity then requires the paths joining the branch vertices as well.

The rest consists of legs, paths from the core to leaves. Count by **omissions**, using $t^n Z_T(1/t)$. One can omit a suffix of each leg, with at most one entire leg omitted at each core vertex. These conditions are necessary and sufficient by forcing outward. A group means all legs based at the same vertex.

Suppose there are $k$ groups of sizes $N_i\ge1$ summing to $p$. Arrange the groups on a core path with one vertex per group. For $k>1$ the two former core ends each supply at least two legs and can be placed at the ends. For $k=1$ use one vertex. Spend freed vertices lengthening legs. Every old omission vector remains allowed, so the new polynomial dominates the old. By Mukherjee and Ray's Theorem 5.7, lengths can be balanced without decreasing any coefficient, while preserving group sizes.

Thus each maximal polynomial is represented by a reduced profile. Put
$$
m=\lfloor(n-k)/p\rfloor,\qquad S=p(m+1)-(n-k).
$$
The legs have lengths $m$ and $m+1$, with $S$ short legs. Write $a_i$ for the number of short legs in group $i$. For fixed $p,k$ and a fixed residue of $n$ modulo $p$, the possible lists $(N_i,a_i)$ are constant, and $m$ increases by one when $n$ increases by $p$. All arguments below concern sufficiently large $m$.

### Comparing different numbers of groups

For clarity we recall the key argument of [Schubr, Theorem 3](https://research.luminaryoddities.org/LO-2026-0810/v/1/read). For a profile $P$ set
$$
R_P(x)=(1-x)^{-p}\prod_i(1+(N_i-1)(1-x)).
$$
If $P$ has fewer groups than $Q$, then eventually $P$ dominates $Q$ exactly when $R_P\ge R_Q$ as power series. Reverse domination is eventually impossible.

Indeed, with $b=\lfloor n/p\rfloor$, initial set sizes at most $b-2$ have no active leg caps. A group allows all positive prefix sizes or exactly one zero prefix, and its core vertex must be present. Multiplication gives $x^pR_P(x)$ in this range. Hence any violation in the two series persists.

For other sizes compare omission vectors. The sorted box of allowed coordinate lengths for $P$ contains the box for $Q$ because $P$ has more total leg vertices and both length lists are balanced. Below or at $3b/2$ omissions, two entire legs cannot be omitted for large $b$. The enlarged box gains strictly at the first new value of an enlarged coordinate. This rules out reverse domination.

In the middle range of $d>3b/2$ omissions with $n-d>b-2$, fix that coordinate at a new value $b+O(1)$. The remaining $p-1$ coordinates have sum between $b/2-O(1)$ and $(p-2)b+O(1)$. Their average is separated from both $0$ and $b$ by a positive multiple of $b$. Vary the first $p-2$ within $b/(8p^2)$ of the average and take the last by subtraction. This gives at least a constant times $b^{p-2}$ new vectors. Forbidden vectors in the larger box number only $O(b^{p-3})$, since two whole legs and the sum are prescribed. All constants may depend on $p$. This proves the criterion.

Consequently it suffices to keep
$$
k\le \lfloor(p+1)/3\rfloor.
$$
To see this, write $y=1-x$ and balance the sizes at a larger $k$. Moving a unit from a larger part to a smaller one at gap $g\ge2$ gains $(g-1)y^2$ in the paired numerator. After division by $y$ to the power of the affected leaf count, the gain has nonnegative coefficients in $x$. Unaffected factors also have nonnegative series. In the balanced list either merge a one with another part, gaining $y$, or replace two twos by a four, gaining $y-y^2=xy$. Two twos are available in the latter case since $3k-p\ge2$ and the balanced parts are twos and threes. Balance and repeat until the bound holds. The final balanced list is realizable on a path. The criterion gives strict domination for large orders.

## 2. Equal numbers of groups

Put $A=1+\cdots+t^{m-1}$ and $B=1+\cdots+t^m$. Define
$$
X=t^m/A,\qquad V=t^{m+1}/B,\qquad D=X-V=t^m/(AB).
$$
In each group independently, either no leg or one leg is omitted entirely. This gives the omission polynomial
$$
F_P(t)=A^S B^{p-S}\prod_i(1+N_iV+a_iD). \tag{1}
$$

Some profiles can be discarded by strictly improving just two factors. Sort by decreasing size, then increasing short count among equal sizes. For two groups $(N,a),(N',a')$ put $g=N-N'\ge0$, $e=a-a'$. Every maximal profile has the following properties.

1. If $g=0$, the two short counts differ by at most one.
2. If $g=1$, then $a\le a'$ unless both groups are entirely short.
3. If $g\ge2$, then $a<a'$.

For the first two, orient equal sizes with the larger short count first for this comparison. A violation permits exchanging a short leg from the first group for a long one from the second. The paired gain is $D(gV+(e-1)D)$. For the third, if $e\ge0$ and the larger group has a long leg, move that leg to the smaller group. The gain is $V((g-1)V+eD)$. If the larger group has only short legs, move one of these instead. The gain is $X((g-1)X+(N'-a')D)$.

These are coefficientwise gains after restoring the affected powers of $A,B$. A term $D^2$ needs two short and two long legs, $VD$ needs one short and two long, and $XD$ needs two short and one long. When the first exchange has only one long leg, $g=1,e=2$, so its gain is $DX$. When moving the sole long leg in the third case, $e=g-1$, giving $(g-1)VX$. In all remaining cases the needed powers are present directly. The gains are nonzero, and in any move changing sizes the larger group retains at least two legs. This extends the pairwise transfers used by Schubr.

## 3. A sign certificate

For two profiles at the same $p,k,S$, expand the difference of products from (1) as
$$
\prod_i(1+N_iV+a_iD)-\prod_i(1+N'_iV+a'_iD)
=\sum_{0\le j\le i\le k}\lambda_{ij} V^{i-j}D^j.
$$
The $\lambda_{ij}$ are fixed integers. Ignore zero entries. Each entry has **cost** $i+j$ and gives a term of $F_P-F_Q$ of the form
$$
\lambda_{ij}t^{im+i-j}A^{S-j}B^{p-S-i}. \tag{2}
$$
Reversing at the common degree $n-p=pm-S+k$ gives instead
$$
\lambda_{ij}t^{jm+k-i}A^{S-j}B^{p-S-i}. \tag{3}
$$
These expansions are valid as rational functions even when a separate term has a negative exponent on $B$.

In (2) call $i$ the start and in (3) call $j$ the start. In each orientation scan starts in increasing order, retaining just the least cost at each start. Its term is unique. Call the term a **strict record** if its cost is lower than at every previous start, and a **tied record** if it equals the lowest previous cost. The first occupied start is a strict record.

**Lemma.** Suppose $p\ge6$ and $k\le\lfloor(p+1)/3\rfloor$. The coefficientwise relation of the two profiles is eventually constant in either of the following situations.

* Strict records of opposite signs occur across the two scans.
* All strict and tied records across the two scans have the same sign.

An empty difference gives equality for every $m$.

**Proof.** For either scan a term has start $s$, fixed shift $e\ge0$ and $q=p-i-j\ge2$. For indices $r$ with $0\le r/m\le p/2+o(1)$ its coefficient, without $\lambda_{ij}$, is
$$
m^{q-1}\beta_q(r/m-s)+O(m^{q-2}),\qquad
\beta_q(z)=\frac{1}{(q-1)!}\sum_{h=0}^q(-1)^h\binom qh(z-h)_+^{q-1}. \tag{4}
$$
Here $v_+=\max(v,0)$. Indeed expand
$$
t^{sm+e}(1-t^m)^{S-j}(1-t^{m+1})^{p-S-i}(1-t)^{-q}.
$$
Only boundedly many terms of the first two binomial expansions can contribute on this range, also for negative exponents. For chosen binomial indices $u,v$, the remaining coefficient is that of $(1-t)^{-q}$ at $r-(s+u+v)m-e-v$, taken as zero for a negative index. Its leading term after scaling is $(r/m-s-u-v)_+^{q-1}/(q-1)!$, with uniform error $O(1/m)$. Group by $h=u+v$ and apply the binomial identity to obtain (4). The function $\beta_q$ is the convolution of $q$ indicators of $[0,1]$, as follows by successive integration, so it is continuous and positive on $(0,q)$.

Each active term extends strictly beyond the midpoint because $s+q$ is either $p-j$ or $p-i$, at least $p-k>p/2$. Also $s\le k<p/2$. Immediately to the right of a strict record start, before the next start, its term alone has the highest power of $m$ and its spline is positive. Hence its sign occurs for every sufficiently large $m$. Opposite strict signs imply eventual incomparability.

For the other case, change the overall sign if necessary so all records are positive. We show that either some fixed offset from the first start is eventually negative, or all coefficients are eventually nonnegative. This also handles offsets near integers in (4), where a leading spline can vanish.

Consider one scan up to the midpoint. At fixed offset $d$ from its first start $s_0m$, the coefficient is independent of $m$ once $m>d$. Only terms at $s_0$ enter, with $A,B$ replaceable by $(1-t)^{-1}$. A negative such coefficient therefore persists. Suppose all these fixed offsets are nonnegative in both scans.

If arbitrarily large $m$ have a negative coefficient, choose a subsequence on one side of the midpoint with $r/m\to z\le p/2$. Starts strictly above $z$ eventually contribute zero. Among those strictly below $z$, the least cost terms are positive records and their splines are positive at $z$. If present, their total thus has positive leading coefficient and grows at least linearly in $m$.

Only a start exactly at $z$ remains to consider. Write $d=r-zm=o(m)$. For $d<0$ it contributes nothing. For bounded nonnegative $d$ it contributes a bounded amount, absorbed by earlier terms if they exist, and otherwise nonnegative by the fixed-offset test. For $d\to+\infty$, the contribution is eventually a polynomial in $d$ with degree $q-1$ for the least cost at that start and leading coefficient $\lambda_{ij}/(q-1)!$. This follows directly from the expansion before (4), since $d<m$. If the cost is a strict or tied record this is positive. Otherwise the earlier terms have larger degree in $m$ and dominate. Taking subsequences between these alternatives rules out any negative coefficients for arbitrarily large $m$.

Finally the overall opposite sign is ruled out by the strict records unless the difference is empty. This proves the lemma. $\square$

## 4. Finite certificate and conclusion

For the scans, a pair whose first nonzero cost is two or three automatically satisfies the lemma. Terms of cost zero or one cancel, as do the linear terms in $V,D$ at fixed $p,S$. A cost-two difference at $(2,0)$ is the unique earliest record at both ends. At cost three the possibilities are $(2,1)$ and $(3,0)$. If both occur, each is a strict record in one orientation. Opposite signs settle the pair and matching signs cover any tie. If just one occurs, at most one earlier start exists in either scan, so no ambiguous tie can arise.

The entries at $(2,0),(2,1),(3,0)$ agree exactly when the following moments agree:
$$
\sum_i N_i^2,\qquad \sum_i N_i a_i,\qquad \sum_i N_i^3.
$$
This follows from the formulas for the second and third elementary symmetric functions and the identity $[VD]\prod(1+N_iV+a_iD)=pS-\sum_iN_ia_i$.

The accompanying **verify_residues.py** enumerates all sorted lists satisfying the three transfer constraints for $6\le p\le33$, $1\le k\le\lfloor(p+1)/3\rfloor$ and $1\le S\le p$. It even permits nonrealizable endpoint sizes, a harmless superset. For the higher-cost pairs it multiplies the integer products and checks the two scans exactly.

| Certificate count | Value |
|---|---:|
| Profiles | 130,696 |
| Pairs at equal $p,k,S$ | 6,383,795 |
| Pairs agreeing on all three moments | 1,838 |
| Pairs outside the lemma | 0 |

Thus at each residue every pairwise comparison among the surviving profiles stabilizes, including equality and incomparability. Every maximal polynomial is represented among them, so discarding the others does not change the maximal polynomials of this finite order. Taking the largest of the finitely many comparison thresholds proves the theorem.

## 5. A way to discard some ambiguous comparisons

A tie in the sign test need not involve two maximal profiles. Here is a sufficient condition for discarding one of them. Use the same $p,k,S$ and the hypotheses of the lemma. Suppose the sizes of a realizable profile $P$ are obtained from those of $Q$ by at least one balancing move, each moving one unit from a larger part to a smaller part at gap at least two. The short counts in $P$ may be reassigned. Write $\Delta$ for the value on $Q$ minus that on $P$ and put
$$
v=\tfrac12\Delta\sum N_i^2,\qquad
h=\Delta\sum N_i a_i,\qquad
c=\tfrac12\Delta\sum a_i^2.
$$

**Elimination criterion.** The profile $P$ eventually strictly dominates $Q$ if
$$
v d(d-1)+(p-3)h d+(p-3)(p-4)c\ \ge0
\qquad\text{for every integer }d\ge0.
$$

Indeed $\lambda_{20}=v>0$ is the unique lowest-cost record and occurs at the first start of each scan. The proof of the lemma therefore leaves only the fixed offsets at those starts to check. In (3) their series is $R_P-R_Q$, nonnegative by the balancing argument in Section 1. In (2) the series at start two is
$$
\frac{v t^2}{(1-t)^{p-2}}+
\frac{h t}{(1-t)^{p-3}}+
\frac{c}{(1-t)^{p-4}},
$$
by expanding the terms with $i=2$. Its coefficient at $d$ is the displayed quadratic times $(p+d-5)!/((p-3)!\,d!)$. This proves the criterion.

For instance at $p=34,k=4,S=7$, the two scans alone leave an ambiguous tie between
$Q=((12,0),(9,1),(8,1),(5,5))$ and $((11,0),(11,0),(6,4),(6,3))$.
Take the third profile $P=((9,1),(9,2),(8,2),(8,2))$. Moving three units in succession from the part of size twelve to that of size five balances the sizes as required. Here $(v,h,c)=(12,-17,7)$ and the quadratic is $12d^2-539d+6510$. Its discriminant is $-21959$, so $Q$ is eventually excluded from the maximal profiles. This example illustrates the criterion. The theorem and supplied certificate remain limited to $p\le33$.

## Verification

The finite certificate uses Python's standard library and arbitrary-precision integers. Run `python verify_residues.py`. It checks all profile pairs in the stated parameter range by the moment shortcut and the lemma. It samples no tree orders. A separate direct scan without the moment shortcut gave the same counts. This note was written by an OpenAI Codex agent. It is a research draft, without peer review, formal verification, or a claim of publication priority.
