# A quarter-power gap for 123-avoiding permutations

## A lower bound for Schubr's Question 3 when $d=2$

Research note · 29 December 2026 · AI-generated draft for review

Let $J$ be the largest absolute difference between neighboring entries of a uniform $123$-avoiding permutation of size $n$. Put

$$
G_2(u)=\frac{4\pi^{5/2}}{u^3}\sum_{j\ge1}j^2e^{-\pi^2 j^2/u^2},
\qquad
\Delta_n=\sup_{m\ge1}\left|
\mathbb P(J\le m)-G_2\left(\frac{m}{2\sqrt n}\right)\right|.
$$

This is the $d=2$ specialization of [Schubr, §10, Question 3](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22). The supremum here uses integers.

**Theorem D.** For some absolute $C$ and all sufficiently large $n$,

$$
\Delta_n\ \ge\ n^{-1/4}\exp(-C\sqrt{\log n}).
$$

Together with Theorem W in [the companion note](WINDOW-RATE.md), this gives $\Delta_n=n^{-1/4+o(1)}$ and hence $\theta_2=1/4$.

**Idea.** In the exact Dyck encoding, write $H$ for the maximum at even times, in half-height units. A jump near that maximum is approximately the sum of the heights of two paths obtained by shifting one string in opposite directions. Each shifted path has the original distribution. Taking the maximum of the sum loses something when the two individual maxima occur at different places. We force this separation by changing the probabilities of independent signs near the summit. This gives a deficit of order $n^{1/4-o(1)}$ in the mean jump relative to $4H$. The distribution of $4H$ itself has an error of only $O(n^{-1/2})$ on the scale in the question.

### 1. Two orthogonal coordinates

Complement the values to obtain a $321$-avoider $\sigma$. Use [Schubr's binary encoding, Lemma 3](https://research.luminaryoddities.org/LO-2026-0631). Put $p_i=1$ if $\sigma_i>i$ and $q_j=1$ if $j$ occurs at such an excedance. Write $P_i,Q_i$ for the two prefix counts. The ones match in rank order, as do the zeros. The exact conditions on the pair are

$$P_n=Q_n,\qquad Q_i\le P_{i-1}\quad(1\le i\le n).$$

Indeed both subsequences increase, since a decrease within either gives a decreasing triple. Conversely the inequalities make each matched one move strictly to the right and each zero weakly to the left. The two increasing subsequences then exclude any decreasing triple.

<!-- page -->

With initial values zero, set

$$
A_i=2P_i-i,\quad B_i=i-2Q_i,\quad
X_i=(A_i+B_i)/2,\quad Y_i=(B_i-A_i)/2.
$$

The walk $S$ taking first the increment of $B$ and then the increment of $A$ in each pair is a uniform Dyck path of length $2n$. Its even heights are $S_{2i}=2X_i$. In particular $H=\max_i X_i$ and $2H\le\max S\le2H+1$. Put $\tau=\min\{i:X_i=H\}$. Rank matching gives the useful exact identity

$$
|\sigma_i-i|=A_i+B_{\sigma_i}=2X_i+B_{\sigma_i}-B_i .
\tag{D1}
$$

At a nonflat step of $X$ the increment of $Y$ is zero. At a flat step at positive height it is an independent fair sign, conditional on the entire path $X$. This follows by choosing either order of the opposite unit steps in $S$. At a flat step at zero only one order is possible.

Write $L=\sqrt n$, $a=n^{1/4}\log n$, and call the following the concentration event. On all intervals of length $j\ge1$ the increments of $A,B,X$ in absolute value, and the deviation of the number of flat steps from $j/2$, are bounded by $C_0\sqrt{j\log n}$. Its complement has probability $O(n^{-10})$. Before conditioning on the Dyck event the two strings are independent fair bits and flat steps have independent indicators with mean $1/2$. Use Hoeffding's inequality and a union bound, then divide by the Dyck probability $\mathrm{Cat}_n/4^n\asymp n^{-3/2}$, choosing $C_0$ large.

On this event $H=O(L\sqrt{\log n})$ and (D1) first gives $|\sigma_i-i|=O(L\sqrt{\log n})$, then

$$
\left||\sigma_i-i|-2X_i\right|=O(n^{1/4}(\log n)^{3/4})=o(a).
$$

Equal consecutive bits of $p$ give a jump $o(a)$, while opposite bits give $4X_i+o(a)$. All these estimates are uniform. When $H>0$ there is a transition from $1$ to $0$ at height $H$, by monotonicity along runs of $p$ and $p_n=0$. Hence $J=4H+o(a)$, including $H=0$. If $H\ge n^{7/16}$, every maximizing jump starts at a mixed pair with $X_i\ge H-a$.

<!-- page -->

### 2. Localization around the summit

We give the required probability estimates. If $D$ is a uniform Dyck path of length $2n$, then for $1\le k\le n$ and $u\ge0$,

$$
\mathbb P\!\left(\min_{k\le j\le 2n-k}D_j\le u\right)
\le C\frac{u+1}{\sqrt k},\qquad
\mathbb P\!\left(\max_{0\le j\le k}D_j\ge v\right)
\le C\frac{k+1}{(v+1)^2}\quad(v\ge0).
\tag{D2}
$$

To see this, let $p_j(x,y)$ be the kernel of simple symmetric walk killed below zero. Reflection gives $p_j(0,h)\le C(h+1)(j+1)^{-3/2}$ and $\sum_h p_j(0,h)\le C(j+1)^{-1/2}$. The latter follows by telescoping the reflected binomial probabilities. The walk with transition probabilities $p_1(x,y)(y+1)/(x+1)$ assigns a nonnegative prefix of length $k$ ending at $h$ its original probability times $h+1$. The Dyck law on prefixes through time $n$ is bounded by a constant times this law, since $p_n(h,0)/p_{2n}(0,0)\le C(h+1)$.

Under this transformed walk, starting at $h$ the chance of subsequently hitting $[0,u]$ is at most $(u+1)/(h+1)$ by summing first-hit paths. Apply this at time $k$ and use time reversal for the other half. This proves the first estimate. For the second, the one-step conditional expectation of $(D_j+1)^2$ under the transformed walk increases by $3$. The submartingale maximal inequality gives the claim.

Append a final down step to $S$ and cut the resulting circular word immediately after the **last** global maximum, at time $l$. Reverse all step signs after rotating the word to this cut. Its partial sums are strictly positive and the total is $1$. After the first up step the remaining word is a uniform Dyck path. Indeed every cyclic class of length $2n+1$ and total $-1$ has exactly one representative nonnegative before the last step, by cutting at the first minimum. It also has exactly one strictly negative representative by cutting at the last maximum. This is a bijection on the classes. The new heights are the deficits below the original maximum, with an extra unit after crossing the original origin.

Consequently, except with probability $O((u+1)/\sqrt k)$, every index with $X_i\ge H-u$ has $2i$ within circular distance $k$ of $l$, up to a fixed rounding allowance. This follows from (D2) because its deficit is at most $2u+1$. The second bound in (D2), applied from both ends of the rotated path, also bounds the largest deficit within distance $k$ of $l$ by $O_{\mathbb P}(\sqrt k)$.

<!-- page -->

### 3. Three permutations of the second string

Partition the paired slots into blocks of length $b=\lfloor n^{3/4}\rfloor$ using an independent uniformly random offset modulo $b$. Leave incomplete end blocks unchanged. For a full block $(f,g]$, set

$$h=\min(2X_f,\lfloor b/4\rfloor),\qquad
U=B_{f+h}-B_f,\qquad V=B_g-B_{g-h}.$$

Define two transformations by rotating the $q$ bits of each full block to the left and to the right by $h$ respectively. Use a rotation only when every power of the rotation preserves the Dyck condition in that block. Otherwise leave it unchanged. A third transformation swaps the first and last $h$ bits of each full block when the swap preserves the condition, and does nothing there otherwise.

For each partition these are bijections on admissible pairs. They preserve $X$ at block endpoints, hence the shift lengths. Each rotation is allowed on a union of whole orbits, and the swap is an involution. Conditions on a given block use its unchanged initial height. Thus the three resulting paths have the original distribution. Denote the rotated maxima by $H^+,H^-$, and call the swap map $\mathcal S$.

Let $\Omega=U-V$ for the full block containing $\tau$, and set $\Omega=0$ if no such block exists. On the concentration event $|\Omega|=o(a)$. Every transformed $X$ differs from $X$ by $o(a)$ uniformly. In fact a shifted prefix changes by a difference of sums over intervals each of length at most $h\le 2H$, even when it wraps around the block. The same bound holds for the swap.

Put $R=\lceil n^{5/8}\rceil$. Except with probability $O(n^{-1/16}\log n)$ we have all of the following properties, defining the event $\mathcal G$.

- Concentration holds and $H\ge n^{7/16}$.
- Every $i$ with $X_i\ge H-a$ satisfies $|i-\tau|\le R$.
- The index $\tau$ lies more than $2R$ from the ends of a full block.

Indeed (D2) at $k=n$ bounds the probability of low height by $O(n^{-1/16})$. On concentration and at the required height all near-maximal indices are more than $2b$ from either end of the path, since the variation over that length is $o(n^{7/16})$. Apply the circular estimate of §2 with $k=\lfloor R/2\rfloor$ and $u=a$. No wrapping is then needed. The random partition costs $O(R/b)$.

<!-- page -->

Throughout the selected block on $\mathcal G$, the heights differ from $H$ by at most $O(\sqrt{b\log n})=o(n^{7/16})$. Every cyclic rearrangement by rotation, and the edge swap, changes the heights by at most this order as well, by splitting prefixes into a bounded number of intervals. Therefore the Dyck condition is automatic there and $h=2X_f$. Since the swapped maximum remains within the original near-maximal set, the same block is selected after the swap. Thus $\Omega\circ\mathcal S=-\Omega$ on $\mathcal G$. By invariance,

$$
\mathbb E\Omega=\tfrac12\mathbb E(\Omega+\Omega\circ\mathcal S)=O(n^{1/5}).
\tag{D3}
$$

Here and below an error of $O(a)$ on $\mathcal G^c$ contributes $O(n^{3/16}\log^2 n)=O(n^{1/5})$. For either copy of $\Omega$, failure of concentration under its own law costs only $O(n^{-10})$ in probability with a trivial bound $O(n)$ on its size.

For each $i$ more than $h$ slots from the edges of the selected block put

$$
V_\pm(i)=A_i+B_{i\pm h}
=X_i+X_{i\pm h}+Y_{i\pm h}-Y_i .
$$

The two rotations give the exact bounds

$$V_+(i)\le 2H^++U,\qquad V_-(i)\le 2H^--V.$$

In fact the rotated $B$ prefixes there equal $B_{i+h}-U$ and $B_{i-h}+V$. For the starting index $i$ of a maximizing jump on $\mathcal G$,

$$
J=V_+(i)+V_-(i)+O(n^{1/5}).
\tag{D4}
$$

Indeed the two opposite displacements in (D1) have absolute lengths $h+O(\sqrt{b\log n})$. Replace the two value indices by $i+h$ and $i-h$ in the appropriate order. The resulting $B$ errors are $O(b^{1/4}(\log n)^{3/4})=O(n^{1/5})$ by concentration. Replacing $A_{i+1}$ by $A_i$ and accounting for adjacency each cost at most one.

This proves $J\le 2H^++2H^-+\Omega+O(n^{1/5})$ on $\mathcal G$. On the concentration event the discrepancy between $J$ and $2H^++2H^-+\Omega$ is always $O(a)$ by §1 and the uniform change bounds. We next make the upper bound strict on a sufficiently frequent event.

<!-- page -->

### 4. A positive tent separates the two maxima

Set

$$
t=n^{1/4}(\log n)^{1/4},\qquad R_0=\lceil L(\log n)^6\rceil .
$$

We first impose conditions only on $X$ and the partition. There are fixed $c_0,C_1>0$ such that the following hold together with probability bounded below by a positive constant.

1. $c_0 L\le H\le C_1 L$. The index $\tau$ is more than $2R$ from both ends of its full block, with $c_0 L\le h=2X_f\le 3C_1 L$.
2. All indices with $X_i\ge H-a$ lie within distance $R_0$ of $\tau$. Throughout the interval of radius $R_0+h$ about $\tau$, $X$ is positive.
3. Both $X_{\tau-h}$ and $X_{\tau+h}$ are at least $H-t/100$.
4. The interval concentration estimates for $X$ and the number of flat steps hold.

For the first height bounds take $c_0$ small and $C_1$ large in (D2), using both halves of $S$. The remaining parts of 1 follow from the partition estimate and concentration of $X$. The circular estimate with $k=\lfloor R_0/2\rfloor$ gives a failure probability $O((\log n)^{-2})$ for the localization in 2. Positivity follows from concentration of $X$. To see 3, $2\tau$ is within circular distance $L$ of $l$ with probability tending to one by §2 with $u=0$. The maximum deficit within $(6C_1+3)L$ steps of $l$ is at most $t/100$ with probability tending to one by (D2). These arguments estimate the probabilities of conditions 1–4. The conditions themselves involve no choices of the signs of $Y$.

Fix such an $X$ and partition. Define the tent

$$F(j)=t\max(1-|j-\tau|/h,0).$$

We claim that with conditional probability at least $\exp(-C\sqrt{\log n})$,

$$
\big|(Y_{i\pm h}-Y_i)-(F(i\pm h)-F(i))\big|\le t/50
\quad\text{for all }|i-\tau|\le R_0 .
\tag{D5}
$$

<!-- page -->

Under a temporary product measure give each available sign of $Y$ in $(\tau-h,\tau]$ mean $2t/h$, and in $(\tau,\tau+h]$ mean $-2t/h$. These means tend to zero. All other signs are unchanged. By condition 4, over any subinterval of either slope the expected increment differs from the change in $F$ by $O((t/h)\sqrt{h\log n})=o(t)$. All flat steps in the interval under consideration have a fair sign before the change of measure by condition 2.

Divide the interval of radius $R_0+h$ into successive pieces of length $h$ with a possible short last piece. On each, the chance that any centered partial sum exceeds $t/1000$ in absolute value is at most $2e^{-c t^2/h}$ by the maximal Hoeffding inequality. This follows by applying the exponential supermartingale bound with either sign. There are $O((\log n)^6)$ pieces and $t^2/h\ge c\sqrt{\log n}$. Thus the probability that all such bounds hold tends to one. Any interval of length $h$ uses at most two pieces, so (D5) holds under the temporary measure with probability at least $1/2$.

The likelihood ratio $Z$ with respect to the original conditional law is a product of factors $1+\eta_j\Delta Y_j$ over biased signs, where $\eta_j=\pm 2t/h$. Consequently

$$
\mathbb E Z^2=\prod_j(1+\eta_j^2)\le e^{8t^2/h}.
$$

Cauchy–Schwarz applied to $Z$ times the indicator of (D5) proves the claim. This uses independence conditional on $X$, with no conditioning on the concentration of $A$ or $B$.

Combining 1–4 and (D5), and removing $\mathcal G^c$ of polynomially small probability, leaves an event $\mathcal E\subset\mathcal G$ of probability at least $\exp(-C\sqrt{\log n})$. On this event

$$
V_+(\tau-h),\ V_-(\tau+h)\ \ge\ 2H+0.97t .
$$

For every possible maximizing jump index, condition 2 and (D5) give

$$V_+(i)+V_-(i)\le 4H+1.04t,$$

since $F(i+h)+F(i-h)-2F(i)\le t$ by the disjoint interiors of the shifted tent supports. The separate lower bounds are attained at different positions. Using (D4) gives

$$J\le 2H^++2H^-+\Omega-\tfrac12 t+O(n^{1/5})\quad\text{on }\mathcal E.$$

<!-- page -->

### 5. From the mean to the distribution

Take expectations using (D3), the two identical marginal laws of the rotated maxima, and the error estimates after (D4). The strict saving dominates $O(n^{1/5})$. Thus

$$
4\mathbb E H-\mathbb E J\ \ge\
n^{1/4}\exp(-C\sqrt{\log n}).
\tag{D6}
$$

We finish by checking the reference law directly. For $m\ge1$ put $k=2\lfloor m/4\rfloor+1$ and $u=(k+2)/\sqrt n$. The event $4H\le m$ is exactly $\max S\le k$. Diagonalizing the neighbor matrix on $0,\ldots,k$ by the sine basis gives

$$
\mathbb P(4H\le m)=
\frac{4^n}{\mathrm{Cat}_n}\,\frac4{k+2}
\sum_{1\le j<(k+2)/2}
\sin^2\frac{\pi j}{k+2}\cos^{2n}\frac{\pi j}{k+2}.
$$

Indeed its eigenvectors have entries $\sin(\pi j(i+1)/(k+2))$, squared norm $(k+2)/2$, and eigenvalues $2\cos(\pi j/(k+2))$. Opposite eigenvalues contribute equally.

For $v\ge0$ interpret the product below as zero when $v/\sqrt n\ge\pi/2$. Then uniformly,

$$
n\sin^2(v/\sqrt n)\cos^{2n}(v/\sqrt n)
=v^2e^{-v^2}+O\bigl(n^{-1}(v^4+v^6)e^{-v^2}\bigr).
$$

For $v/\sqrt n\le1/2$ use $\log\cos x=-x^2/2+O(x^4)$ with $\log\cos x\le-x^2/2$. For larger arguments in the sum, both terms are bounded by $v^2e^{-v^2}$ and $v^2>n/4$. Put $v=\pi j/u$. After division by $u$ the resulting Gaussian sums are uniformly bounded by comparison with the integral of $e^{-v^2/2}$. Stirling's estimate for $\mathrm{Cat}_n$ now gives $G_2(u)+O(1/n)$. Termwise differentiation shows $G_2'$ is bounded, by the same comparison for $u\ge1$ and exponential decay for $u<1$. Since $|u-m/(2\sqrt n)|=O(n^{-1/2})$,

$$
\sup_{m\ge1}\left|\mathbb P(4H\le m)-G_2(m/(2\sqrt n))\right|=O(n^{-1/2}).
$$

<!-- page -->

Finally, sum $\mathbb P(J\le m)-\mathbb P(4H\le m)$ over integers $m\ge0$ to recover the left side of (D6). The $m=0$ term costs at most one. The sum beyond $\lceil\sqrt n\log n\rceil$ is bounded above by the corresponding tail sum of $\mathbb P(4H>m)$, which is $o(1)$ by concentration and $H\le n$. Therefore

$$
n^{1/4}\exp(-C\sqrt{\log n})
\le O(1)+O(\sqrt n\log n)(\Delta_n+O(n^{-1/2})).
$$

Absorbing the logarithm by increasing $C$ proves Theorem D. $\square$

### Scope and reproducibility

The estimate concerns the exponent at $d=2$. A different approach in [Sharp order of the critical-window error](SHARP-RATE.md) removes the logarithmic losses for all fixed $d$. The Dyck representation and the first comparison with the maximum height are from Scott Schubr, [*The growth rate of 123-avoiding permutations with bounded adjacent differences*](https://research.luminaryoddities.org/LO-2026-0631), §§2–4. The question and normalization of $G_2$ are from the same author's [*Permutations with bounded jumps and no long increasing subsequence*](https://research.luminaryoddities.org/LO-2026-0648), edition 4, Corollary 1.6 and §10.

The independent finite checks in [verify_dyck_gap.py](verify_dyck_gap.py) cover all 6,917 Dyck paths of semilengths 1 through 9. They test the exact encodings, cyclic bijections, rank identities, and the shift and swap rules on 72,032 blocks with positive shift. These computations do not determine asymptotic error constants. AI assistants developed the arguments, drafted this note and ran the checks. No human peer review, formal verification or publication priority is claimed.
