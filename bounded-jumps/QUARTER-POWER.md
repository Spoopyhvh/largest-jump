# The quarter-power exponent in every dimension

## The rate of convergence for the largest adjacent jump

Research note · 29 December 2026 · AI-generated proof draft for review

**Theorem Q.** Fix an integer $d\ge2$. Among permutations of $1,\ldots,n$ having no increasing subsequence of length $d+1$, choose one uniformly. Let $J_n$ be the largest absolute difference of neighboring entries. With $G_d$ the distribution function of Schubr [S, Theorem 1.5], put

$$D_n=\sup_{m\in\mathbb Z,\ m\ge1}\left|\Pr(J_n\le m)-G_d\left(\frac{m}{\sqrt{2dn}}\right)\right|.$$

There are positive constants $c,C$ depending only on $d$ such that for all sufficiently large $n$,

$$c n^{-1/4}(\log n)^{-C}\le D_n\le C n^{-1/4}(\log n)^7. \tag{Q}$$

In particular the exponent asked for in [Schubr, edition 4, Question 3](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22) is $\theta_d=1/4$. The same exponent holds for real thresholds.

**Why a quarter power?** In a pair of words encoding the permutation, the heights of a walk typically vary on the scale $\sqrt n$. Matching equal letters across the two words therefore looks ahead or behind by about $\sqrt n$ positions. Random counts over this distance fluctuate on the smaller scale $n^{1/4}$.

Two distinct effects must be separated. Where two colors are close to exchanging order, their shifts are nearly the same. A common time shift of a bridge has a small effect away from its endpoints. For the two extreme colors, the shifts have opposite signs. The process that measures a jump then lacks a piece of Gaussian noise. Restoring that noise increases the expected maximum by a measurable amount. We prove the increase even after accounting for all order restrictions.

**Dependencies.** The upper bound is Theorem W of the companion note [W]. For the lower bound we use [B] for the word model and walk kernels, [W] for the stopped ends, [M] for an elementary coupling of shuffled words to bridges and [G] for a local Gaussian estimate. These four proofs are included. A separate, entirely discrete approach to the lower bound for $d=2$ is given in [D]. The present proof does not rely on [D].

<!-- page -->

### 1. The laws being compared

Use the complemented permutation $\sigma$ and canonical words $P,Q$ of [B, §2]. For a color $a$ write $P_a(i),Q_a(i)$ for prefix counts, and use a hat to subtract $i/d$. Thus $H_i^a=P_a(i)-Q_a(i)$. At integer times $H_i$ has coordinate sum zero. In a step of the walk first add a unit in the color of $P$ and then subtract a unit in the color of $Q$. Strict ordering of the coordinates at both full and intermediate steps defines the chamber. The width is the first coordinate minus the last.

Write $\mathbb P$ for the canonical law. Each pair has weight $d^{-2n}/Z_n$, where $Z_n\asymp n^{-p/2}$ and $p=d^2-1$ by [B, (10)]. Call an error negligible if it is $O_A(n^{-A})$ for every fixed $A$. In exponents below, factors bounded by a fixed power of $\ell=\log n$ can be included in $n^{o(1)}$. Decimal exponents specify exact rational numbers.

Use the cuts and eligible ends of [W, §§4–5], stopping the sequence of scales earlier. Namely, use the largest scale $a=2^j\lceil n^{2/3}\rceil\le n^{0.999}$. At this scale

$$w=\sqrt a/\ell,\quad W=\sqrt a\,\ell,\quad B=100d\lceil n^{1/4}\ell^2\rceil.$$

All those cuts and the preceding estimates are valid since $a<n/\ell^8$ for sufficiently large $n$. Except with negligible $\mathbb P$ probability both cuts succeed and their pair is eligible. Write $e$ for these two word segments, $s,u$ for their lengths, $h,k$ for their terminal heights, $q=n-s-u$. Then $q\sim n$, both heights have gaps greater than $w$ and all coordinates read in the two ends are bounded by $W$.

For a fixed $e$ give the middle words independent uniform letters, multiply their law by $\alpha_e=d^{-2(s+u)}/Z_n$, and retain walks taking $h$ to $k$. Sum over $e$. Denote this base measure by $\mu$. Its mass is at most $1/Z_n$, since the stopping rules give disjoint end events. Two restrictions of it are central here.

- Retaining canonical pairs gives $\mathbb P$ up to the negligible omitted mass.
- Requiring strict chamber order in the middle alone gives the ideal measure $\nu$ of [W, §5]. Its mass at the ends $e$ is $\alpha_e T_\infty^q(h,k)$.

Write $\nu^+$ for the same middle restriction after translating by $+B\delta$, with staircase $\delta=(d-1,\ldots,0)$. It contains $\nu$ and all regular canonical pairs considered here. It has bounded mass by [W, (W3)–(W4)].

<!-- page -->

### 2. A reference distribution and the required precision

Let $M$ be the maximum width in the ideal middle including all half-steps. Our reference variable is $dM$. The two estimates to be proved below are

$$\sum_e|\mathbb P(e)-\nu(e)|\le n^{-0.27}, \tag{1}$$

$$\int M\,d\nu-\mathbb E_{\mathbb P}(J_n/d)\ge n^{1/4}\ell^{-C}. \tag{2}$$

Here $\mathbb P(e)$ includes all canonical completions of eligible ends. The distinction between comparing the masses of the ends and comparing every individual middle word is important. The bound (W4) in [W] alone loses too much at our scale.

To see why (1) suffices for the reference distribution, fix an integer $m$ between $\sqrt n/\ell$ and $\sqrt n\,\ell$. Take $L=\lfloor m/d\rfloor+1$. The conditional chance under $\nu$ of $dM\le m$ is exactly the statistic $f_j$ in [W, §6] at width $L$. The telescoping argument through this index, [W, (W6)], gives

$$|\mathbb E_{\mathbb P} f_j-F(n/(d^2 L^2))|\le n^{-0.2505+o(1)},$$

since $B\ell^3\sqrt a/n=n^{-0.2505+o(1)}$ and the initial-scale term is smaller. Rounding costs $O(1/m)$ by the derivative bound in [W, §1]. Applying (1), and then the monotonicity and tail arguments of [W, §8], yields

$$\sup_{m\ge1}|\nu(dM\le m)-G_d(m/\sqrt{2dn})|\le n^{-0.2505+o(1)} \tag{3}$$

for integer thresholds. In this tail argument $\nu$ has mass $1+O(n^{-0.27})$ by (1). Moreover the mass of $dM>\sqrt n\,\ell$ is negligible by unrestricted concentration, since the starting coordinates are bounded by $W=o(\sqrt n)$ and $\sum_e\alpha_e$ is polynomially bounded.

Summing the tail differences for the two integer variables $dM$ and $J_n$ up to $\lceil\sqrt n\,\ell\rceil$, and using this last tail estimate for the positive remainder, gives from (2) and (3)

$$d n^{1/4}\ell^{-C}\le O(1)+O(\sqrt n\,\ell)\bigl(D_n+n^{-0.2505+o(1)}\bigr).$$

The $O(1)$ includes threshold zero. The mass correction $\nu(\Omega)-1=O(n^{-0.27})$ for each tail is absorbed in the displayed error. This implies (Q), after increasing $C$. In particular no numerical evidence about the decay exponent is required.

<!-- page -->

### 3. Interior blocks and their endpoints

Partition the $q$ middle steps into blocks. Put

$$b=\lfloor n^{0.8}\rfloor,\quad r=\lceil n^{0.68}\rceil,\quad A=\sqrt b\,\ell^2,\quad a_0=\sqrt r\,\ell^2.$$

Choose an offset uniformly from $0,\ldots,b-1$, independently given the ends. Use first length $b$ plus the offset, then lengths $b$, combining a final remainder with the preceding full block. Each length $l$ lies in $[b,2b]$. A block has time interval $[0,l]$ in local coordinates. Its trimmed interval is $I=[r,l-r]$. There are $O(n^{0.2})$ blocks.

The data we fix consist of $e$, the partition and the counts of each letter of $P,Q$ in each block. This fixes every endpoint. Under $\mu$ conditional on these data, the two words of each block are independent uniform shuffles, independently across blocks. No chamber or canonical test is imposed in this conditioning.

We may use the following concentration bounds throughout at a cost of negligible mass. All coordinates of $H$ have modulus at most $\sqrt n\,\ell$. Every count on an interval of length $j\ge1$ in either full word differs from $j/d$ by at most $\sqrt j\,\ell$. Every interval of length $\lceil\ell^3\rceil$ in $P$ contains every color. These follow from Hoeffding and union bounds for the full independent words, since $\mu$ is the restriction of that law divided by $Z_n$. We may increase fixed constants in these bounds. We separately exclude windows of length $\lceil n^{1/4}\ell^2\rceil$ in $P$ missing a given ordered pair of distinct consecutive colors. By testing disjoint pairs of slots as in [W, §4], this also costs negligible mass. On lengths comparable to $\sqrt n\,\ell$ one may use the sharper tolerance $\lceil n^{1/4}\ell^2\rceil$, which also follows from the displayed count estimates for large $n$.

Call the data good when all of the following hold.

- All endpoint coordinates have modulus at most $\sqrt n\,\ell$, and the counts in each block are within $\sqrt l\,\ell$ of $l/d$.
- Every successive gap at every endpoint is greater than $a_0$.
- At each left endpoint at most one successive gap is at most $A$.

A block with such a gap is called near, and its gap will be called the selected gap. The others are far blocks. In either case every gap greater than $A$ at the start stays greater than $A/2$ throughout with negligible exceptions. Over either end strip of length $2r$ every gap stays greater than $a_0/2$. This follows from concentration on the corresponding intervals. For these two block assertions separately, conditional on the fixed good data, the exceptions also have negligible probability by [M] and Gaussian tails.

<!-- page -->

### 4. How often can an order constraint matter?

Under $\nu^+$ conditional on eligible ends, consider a fixed middle time $i$, and put $t=\min(i,q-i)$. For one or two distinct gap indices with thresholds $1\le z_j\le 2A$, the probability that all these gaps of the translated path are at most $z_j$ is bounded by

$$\ell^{C}\prod_j(z_j/w)^3+\text{a negligible error}. \tag{4}$$

To prove this, [B, (6)] and the divided-difference estimate of [W, §2] imply, for every $v\ge1$ and ordered endpoints,

$$T_\infty^v(x,y)\le C v^{-p/2}\Delta(x)\Delta(y).$$

With (W1) at the full bridge length, the conditional mass at $z$ at time $i$ is at most $C t^{-p/2}\Delta(z)^2$ when $t\ge1$. Also $z$ is within $\sqrt t\,\ell$ per coordinate of the nearer endpoint except with negligible probability. To see this, use unrestricted concentration from the nearer side and divide by the full bridge kernel, at least $c n^{-p/2}$. Reversal preserves the two half-step rule.

For $t\le w^2/(16\ell^2)$ the chosen gaps cannot be this small outside that exception, including at $t=0$. Otherwise all coordinates lie within $U=C\sqrt t\,\ell^3$ of zero. On a fixed sum layer the $d-1$ integer gaps determine the point. For $j_0$ specified gaps there are at most $(2U)^{d-1-j_0}\prod_j z_j$ points, and the squared Vandermonde is at most $(2U)^{d(d-1)-2j_0}\prod_j z_j^2$. Combining proves (4).

In applying (4) to the original $H$ one adds $B$ to the thresholds. This is harmless for thresholds at least $a_0$, since $B=o(a_0)$. A union bound over endpoints therefore shows that the $\nu^+$ mass of bad data is at most

$$n^{0.2+o(1)}\big((a_0/w)^3+(A/w)^6\big)\le n^{-0.2785+o(1)}. \tag{5}$$

The same bound holds under $\nu$ and $\mathbb P$, up to negligible exceptions. In particular discarding bad data costs at most $n^{0.2215+o(1)}$ in first moments of variables bounded by $O(\sqrt n\,\ell^C)$ outside negligible tails.

For a near block let $x,y$ denote its endpoint vectors, and $g,g'$ the selected gap at these endpoints. We will use the integrated bound

$$\int_{\mathrm{good}}\sum_{\mathrm{near}}\left(1+\frac b{gg'}\right)d\nu^+\le n^{-0.0985+o(1)}. \tag{6}$$

Indeed $g\le A$ and $g'\le A+4\sqrt l\,\ell\le1.5A$ by the block totals, so adding $B$ keeps the thresholds below $2A$. Use $1/(gg')\le (g^{-2}+(g')^{-2})/2$ and sum (4) over dyadic gap ranges from $a_0$ to $2A$ at each endpoint. This costs at most $n^{0.2+o(1)}(A/w)^3$ over all blocks.

<!-- page -->

### 5. Approximating a shuffled block

Fix good data. For a block of length $l$, let $P_c(t)$ and $Q_c(t)$ in local formulas denote the counts of color $c$ from the start of that block, each centered by subtracting $t/d$, with linear interpolation. These local processes have deterministic linear interpolations of their endpoint totals as their means. Denote their Gaussian approximations, with the same means, by $p_c(t),q_c(t)$. The centered random parts are independent vector bridges for the two words, with covariance

$$\big(\min(s,t)-st/l\big)\Sigma,\qquad \Sigma_{ac}=d^{-1}\mathbf 1_{\{a=c\}}-d^{-2}.$$

By [M] they can be coupled independently on all blocks with uniform error $O(b^{1/4}\ell^2)$ outside negligible conditional probability. Put $E=n^{0.2}\ell^{10}$. We use the extra logarithms to absorb fixed factors and the errors from changing positions. All such couplings are made before applying any order tests.

Suppose the block is near with selected colors $j,j+1$. Put $z=dx_j$ and on $I$ form

$$Y(t)=g+p_j(t)-p_{j+1}(t)-q_j(t+z)+q_{j+1}(t+z).$$

Here $z$ can have either sign. All shifted times lie inside the block since $|z|\le d\sqrt n\,\ell=o(r)$. Write $Y_0$ for the process with shift zero. It is a scalar bridge on $[0,l]$ from $g$ to $g'$ with variance rate $4/d$.

For a fixed threshold $v$ with $|v|\le2B$, the probability that $\min_{[0,l]}Y_0$ belongs to an interval of length $\eta$ around $v$ is at most $C\eta\ell^2/\sqrt b$ when $\eta\le2B$. Indeed for $z_0<\min(g,g')$ reflection of Brownian motion at $z_0$ and division by the free transition density give

$$\Pr(\min Y_0>z_0)=1-\exp\left(-\frac{2(g-z_0)(g'-z_0)}{(4/d)l}\right). \tag{7}$$

Differentiate, using $g,g'\le2A$. The omitted edge strips are above $a_0/2$ with negligible exceptions, by bridge concentration and the endpoint bounds. Thus minima on $I$ have the same threshold probabilities up to negligible errors in this range.

<!-- page -->

### 6. A common shift at an ordering boundary

There are two comparisons of $Y$ and $Y_0$ that serve different purposes.

**A comparison in distribution.** On $I$ the law of $Y$ can be coupled to the law of $Y_0$ so their uniform distance is $o(E)$ outside negligible probability. For a scalar standard bridge on $[0,l]$ translated in time by $z$, the variance of the left endpoint on $I$ is $(r+z)(l-r-z)/l$. The right endpoint conditional on the left has mean equal to the left value times $(r-z)/(l-r-z)$ and variance $(l-2r)(r-z)/(l-r-z)$. Use identical standard normals for these two samples with shifts $z$ and zero, then identical residual bridges between them. Each square root changes by $O(|z|/\sqrt r)$ and the regression factor changes by $O(|z|/l)$. The linear word means add $O(|z|\ell/\sqrt b)$. Since $|z|/\sqrt r=O(n^{0.16}\ell)$, this proves the assertion for the $Q$ contrast, leaving the $P$ contrast unchanged. The same calculation will be used in [G].

**A comparison on the original sample.** With the original common $p,q$ the uniform difference is bounded by $B/4$ except with negligible probability. Indeed the centered bridge increments over intervals of length at most $d\sqrt n\,\ell$ are $O_d(n^{1/4}\ell^{3/2})$ with such exceptions by reflection and a union bound. Linear drifts are smaller. The same holds for the word counts themselves under the coupling.

Define $L_i,U_i$ in each near block $i$ by the tests $\min_I Y>E$ and $\min_I Y>-E$, respectively. Let $C_i$ be strict chamber order for the actual unshifted middle word steps in the block, including half-steps, and $O_i$ that order after translation by $B\delta$. In far blocks set $L_i=U_i$ always true. Their order tests fail only with negligible probability. Conditional on the data, in a near block we have

$$|\Pr(U_i)-\Pr(C_i)|+|\Pr(L_i)-\Pr(C_i)|\le n^{-0.2+o(1)}, \tag{8}$$

$$\Pr(U_i\triangle C_i)+\Pr(L_i\triangle C_i)\le n^{-0.15+o(1)}. \tag{9}$$

For (8) use the comparison in distribution and (7) at distance $O(E)$. The unshifted word test differs from positivity of $Y_0$ only in this error range or on negligible events. The half-step can change a gap by at most one. For (9) use the original coupling and (7) at distance $O(B)$. In particular $U_i$ implies $O_i$ outside negligible probability. Also

$$p_i^+=\Pr(O_i)\ge c\min(1,gg'/b) \tag{10}$$

by (7), since both gaps exceed $a_0$ and errors of order $n^{-0.2+o(1)}$ are smaller than $a_0^2/b\ge n^{-0.12}$.

<!-- page -->

### 7. The exact color conditions behind the block tests

We show on good data that, up to negligible $\mu$ mass,

$$\bigcap_i L_i\ \subseteq\ \{\text{canonical}\}\ \subseteq\ \bigcap_i U_i. \tag{11}$$

Here inclusions refer to the coupled space of words and bridges. Apply the full-word concentration estimates of §3. These estimates are needed only after integrating over the data.

Use global uncentered counts again in the following identity. At position $i$ with assigned color $c$ put $v=\sigma_i$ by rank matching. Define

$$R_a(i)=P_a(i)-Q_a(v).$$

We have $R_c(i)=0$. A witness of color $c-1$ exists precisely when $R_{c-1}(i)>0$, if $c>1$. An inversion from an earlier entry of color $a>c$ exists precisely when $R_a(i)>0$. This follows since the first $P_a(i)$ images of that color are the first $P_a(i)$ occurrences in $Q$. Consequently [B, §2] gives exactly the tests

$$R_{c-1}(i)>0\quad(c>1),\qquad R_a(i)\le0\quad(a>c). \tag{12}$$

By (3) of [B] the height and balance bounds imply $|v-i|<10d\sqrt n\,\ell$, and

$$|v-i-dH_i^c|=O_d(n^{1/4}\ell^{3/2}). \tag{13}$$

Thus $R_a(i)-R_c(i)$ differs from $H_i^a-H_i^c$ by $O_d(n^{1/4}\ell^{3/2})$. In a block all tests (12) are automatic whenever the relevant gap is large. This covers the edge strips, the far blocks and, under the lower tests, all comparisons involving a gap greater than $A$ at the start. To justify the last statement, a selected gap can go below zero by at most $B$ under the lower test, by the original-sample comparison of §6. All other gaps are above $A/2$.

Both inherited ends satisfy (12) at positions farther than $10d\sqrt n\,\ell$ from a cut. Indeed their rank matches are unchanged in the corresponding regular extension by [B, §5]. For a right end, write $R_a$ as the difference of suffix counts in reverse order, using equal total counts. Closer to the cuts the gaps are at least $w-O_d(n^{1/4}\ell^{3/2})$, so (12) holds there as well.

<!-- page -->

### 8. Comparing masses after conditioning on the counts

It remains to check the selected pair in the trimmed interval of a near block. If $c=j$ or $j+1$ and $t$ is the local time of the global position $i$, then $|H_i^c-x_j|=O(A)$ by concentration and the selected gap bound. By (13), $|v-i-z|=O(A)$. Replacing $v$ by $i+z$ in the difference of the two $Q$ counts costs $O(\sqrt A\,\ell)$ since their deterministic linear terms cancel. The bridge coupling then gives

$$R_j(i)-R_{j+1}(i)=Y(t)+o(E). \tag{14}$$

This proves sufficiency of the lower tests. For necessity, if $Y(t)\le-E$ at some real $t\in I$, there is an occurrence of $j+1$ within $\lceil\ell^3\rceil+2$ slots still in $I$. The change in $Y$ over that distance is $o(E)$, by the word coupling and bounded increments of the words. Equation (14) violates (12) there. This completes (11).

**Integration over the block data.** Conditional on fixed good data, the events in each of the three products $\bigcap L_i,\bigcap U_i,\bigcap C_i$ are independent across blocks. In replacing one product by another, telescope one block at a time. Each unchanged factor has probability at most $p_i^+$ plus a negligible quantity. The lower bound (10), and its trivial counterpart on far blocks, allow all such additions to be absorbed into a factor $1+o(1)$ in the product. Thus (8) bounds the difference of the two product probabilities by

$$n^{-0.2+o(1)}\left(\prod_i p_i^+\right)\sum_{\mathrm{near}}\left(1+\frac b{gg'}\right)+\text{a negligible error}.$$

Indeed changing one factor leaves a product missing only its own $p_i^+$, and (10) bounds its reciprocal. Integrating the product $\prod_i p_i^+$ against the base data measure gives exactly the translated chamber measure on the data. By (6) the total cost on good data is at most $n^{-0.2985+o(1)}$. This argument bounds the integral of the absolute conditional differences, so it also bounds their sum after collecting by the ends. Equations (5) and (11), including the negligible omitted canonical pairs, now prove (1).

In later first-moment comparisons we need to retain some information about the interior words as well. Equation (9) will be used for that purpose. Its weaker exponent is sufficient because a word-dependent change within one block can be bounded on the much smaller scale $\sqrt b$.

<!-- page -->

### 9. A statistic on the trimmed intervals

For a far block write $m_x=x_1-x_d$ and let $h_1=dx_1$, $h_2=-dx_d$. Both are nonnegative by ordering and zero sum. With the centered local Gaussian processes of §5 form

$$S_i(t)=m_x+p_1(t)-p_d(t)-q_1(t+h_1)+q_d(t-h_2),\qquad t\in I.$$

For a near block instead use $S_i(t)=H^1(t)-H^d(t)$, taking the actual heights with linear interpolation and the local time origin at the block start. Put $V=\max_{i,t\in I} S_i(t)$, where the maximum uses integer times in the corresponding trimmed intervals. This notation refers to a maximum over all blocks and their trimmed slots.

We first show, with all integrals involving $V$ restricted to good data,

$$\mathbb E_{\mathbb P}(J_n/d)\le \int V\,d\mathbb P +n^{0.23}. \tag{15}$$

Gaussian couplings are included in the integral. Bounds on rare exceptions may always be used for first moments here. Word statistics are polynomially bounded, and the Gaussian processes have polynomial second moments by reflection and the fixed data bounds. The base measure has polynomial mass. Cauchy–Schwarz thus preserves negligibility. On good data, $V$ lies between $0$ and $C\sqrt n\,\ell^2$ with negligible exceptions. Indeed the endpoint widths are at least $(d-1)a_0$ and the motion up to the first trimmed time, including the shifts, is smaller than $a_0/2$ with negligible exceptions.

For a far block and a global position $j$ at local time $t\in I$ of color $c$, (13) gives $|\sigma_j-j-dx_c|=O(\sqrt b\,\ell^2)$. Rank matching yields

$$\frac{\sigma_j-j}{d}=x_c+p_c(t)-q_c(t+dx_c)+o(E). \tag{16}$$

In fact subtract the centered $Q$ count at the image from the centered $P$ count at $j$, and replace the image time by $t+dx_c$ using concentration over the error interval. The same estimate holds at the next position with its own color and with the same $t$ on the right side, by bounded one-slot changes and the coupling. All arguments lie within this block even at the endpoints of $I$.

The $d$ expressions on the right side of (16) without the errors are strictly ordered since their offsets $x_c$ have gaps greater than $A$ and the variation is $O(\sqrt b\,\ell)=o(A)$. Hence the jump divided by $d$ is at most $S_i(t)+O(E)$. In a near block, (13) and the outer order $H+B\delta$ give the upper bound $S_i(t)+O_d(B)$. By (6), the mass of having any near block is at most $n^{-0.0985+o(1)}$ on good canonical data, so this larger error contributes only $n^{0.1515+o(1)}$.

<!-- page -->

### 10. Removing the block boundaries and order tests

**Trimming.** Choose the first position of a maximizing jump before drawing the independent offset. That position is farther than $2b$ from the cuts on the middle side with negligible exceptions. Indeed, within the two ends and within $2b+2$ additional slots, heights are bounded by $W+O(\sqrt b\,\ell)$, so the jumps are $O_d(W+\sqrt b\,\ell)$ by (13). But $J_n\le n^{0.4998}$ has negligible probability. By [B, §2] this would bound all displacements by $(d-1)n^{0.4998}$ and hence every $|H_i^c|$ by the same number. The latter follows by counting rank matches crossing the cut at $i$ in either direction. For independent words, confining even one coordinate to this interval has negligible probability. On each disjoint run of length $\lceil C_d n^{0.9996}\rceil$ the increment must have modulus at most $2(d-1)n^{0.4998}$. The maximum-atom bound from [B, §4] gives chance at most $1/2$ for large $C_d$ here too. For one coordinate the increment is a difference of two independent binomial counts, so the atom bound follows directly from the binomial bound. There are order $n^{0.0004}$ independent runs.

For a fixed maximizing position this far inside, the offset puts it outside all trimmed sets with probability $O(r/b)$. On that event move to the closest trimmed integer time, at distance at most $2r$. The original jump divided by $d$ is at most the width there plus $O_d(B+\sqrt r\,\ell)$ by (13), outer order and concentration. At a far block this width differs from $S_i$ by $O_d(B)$ by the shift estimate. Thus the boundary error in expectation is

$$O_d((r/b)(B+\sqrt r\,\ell))=n^{0.22+o(1)}.$$

The bad-data contribution is covered by (5). Combining with §9 proves (15).

**Order tests.** We next prove

$$\int_{\mathrm{good}} V\,d\mathbb P\le\int_{\mathrm{good}} V\,d\nu+n^{0.23}. \tag{17}$$

Replace the canonical restriction by $\bigcap U_i$ using (11) and nonnegativity up to negligible errors. Telescope changes to $C_i$ as in §8. For a near block being changed, condition on all other blocks and replace its candidate maximum in $V$ temporarily by the fixed width $m_x$. Then $V$ with this replacement is independent of this block's words and bridges. On any single block the change costs at most $O(A)$ outside negligible probability. In far blocks both tests agree outside negligible probability, so no such estimate is needed there.

<!-- page -->

### 11. Restoring a missing part of the Gaussian variation

For the temporary statistic the probability difference (8) applies. For the error made using it, multiply the bound $O(A)$ by the probability of the symmetric difference (9). Formally one may clip the overall statistic to $[0,\sqrt n\,\ell^3]$ before telescoping, since the clipped tails are negligible. The changed block is independent of the unchanged tests conditional on the data. By (6) and (10) the total error is at most

$$n^{-0.0985+o(1)}\left(n^{0.5-0.2}+n^{0.4-0.15}\right)\le n^{0.21}.$$

This proves (17), with room to spare.

Now retain only good data and impose the order tests $C_i$ only in near blocks. Call the resulting measure $\lambda$. It differs from $\nu$ on good data by negligible mass, since far blocks already have large gaps. Given the data under $\lambda$, all far-block shuffles and Gaussian bridges have their original, independent laws. Conditioning on the near blocks does not change them.

In each far block add to $S_i$ the noise

$$R_i(t)=\frac{W_i(t+h_1)-W_i(t-h_2)}{d},$$

where the $W_i$ are independent standard centered Brownian bridges over their respective blocks, independent of everything else. Leave near blocks unchanged. Write $V^+$ for the new maximum. The following comparison is Lemma G1 of [G] applied with its block length equal to $l$.

$$\int V^+\,d\lambda\le\int M\,d\nu+n^{0.21}. \tag{18}$$

Indeed $-q_1^\circ+W_i/d$ and $q_d^\circ-W_i/d$, with the circle denoting removal of the affine means, are independent bridges of variance rate $1/d$. The negative correlation of the two original color counts is exactly canceled. Removing their separate time shifts by the endpoint coupling of §6 gives an unshifted Gaussian width in distribution with expected uniform error at most $O(n^{0.16}\ell^3)$ simultaneously over the blocks. These unshifted Gaussian widths have the original joint law given the data and the near blocks. Take expectations with that law before returning to the original Gaussian copies coupled to the words. By [M] their maximum together with the unchanged near-block candidates differs in expectation from the corresponding word maximum by $O(b^{1/4}\ell^2)$ up to negligible tails. That trimmed word maximum is at most $M$ on the ideal chamber. Reimposing the far-block tests has negligible cost. Dropping the good-data restriction on the nonnegative ideal maximum proves (18).

The key remaining point is that the gain in passing from $V$ to $V^+$ is strictly positive on the required scale. This is why it matters that both extreme colors were shifted in §9.

<!-- page -->

### 12. A block with enough room to win

Condition on the data and all original processes before adding the $W_i$. By Jensen's inequality the conditional expectation of $V^+-V$ is nonnegative. Suppose some far block wins with a maximizing slot $\tau$, with $w_*=h_1+h_2$ between two fixed positive multiples of $\sqrt n$, and with $\tau'=\tau+w_*$ or $\tau-w_*$ in its trimmed set satisfying

$$S_i(\tau)-S_i(\tau')\le C_0\sqrt{w_*\log\log n}. \tag{19}$$

Then Lemma G2 of [G] gives conditional gain at least $c n^{1/4}\ell^{-C}$. The reason is that the difference of the two added increments has variance $2w_*/d^2$, as their intervals are disjoint and their bridge corrections cancel. We will prove that such a win has $\lambda$ mass bounded below by a positive constant.

Fix eligible ends $e$ and a partition. Consider any one of the order $n/b$ blocks whose start occurs between $q/3$ and $q/2$ in the middle. Let $s_1,s_2$ be the numbers of middle steps before and after this block. Both exceed $n/4$ for all large $n$. Choose a sufficiently small fixed $\epsilon>0$ depending on $d$. Allow the starting point $x$ to range over zero-sum integer points with

$$\epsilon\sqrt n\le m_x\le2\epsilon\sqrt n,\qquad
x_j-x_{j+1}\ge\epsilon\sqrt n/(2d)\quad(1\le j<d).$$

This region contains at least $c n^{(d-1)/2}$ points, since in the first $d-1$ coordinates its rescaling contains a fixed open box. Require all the counts of the chosen block to be within $C_1\sqrt l$ of $l/d$. This has unrestricted probability at least $1/2$ by choosing $C_1$ large. It fixes an endpoint $y$ close to $x$ with $|m_y-m_x|\le4C_1\sqrt l$. Put

$$L=m_x+\lceil K\sqrt b\rceil,\qquad K>10C_1+10.$$

Require that both outside portions of the middle stay in the strictly ordered region of width less than $L$, including half-steps. The heights $h,k$ of the original cuts are well inside this region because $W=o(\sqrt n)$. All successive gaps of $x,y$ are at least a fixed positive multiple of $\sqrt n$. In particular the chosen block is far.

<!-- page -->

### 13. Counting the opportunities

With this choice of $L$, each product of sines $\psi_L(x),\psi_L(y)$ in [B, §6] is bounded below by $c\sqrt{b/n}$. Only the factor corresponding to the first and last coordinates can be close to zero. That difference is at distance of order $\sqrt b$ from $L$. For the end heights $\psi_L(h)\ge c n^{-D/2}\Delta(h)$ and likewise for $k$, where $D=d(d-1)/2$.

By choosing $\epsilon$ small enough, $s_1/L^2$ and $s_2/L^2$ are uniformly large so the relative error in [B, (8)] is at most $1/2$. Also both ratios are bounded above by constants depending on $\epsilon$, so the eigenvalue factors are bounded below by positive constants. Thus the weight of the two outside portions is at least

$$T_L^{s_1}(h,x)T_L^{s_2}(y,k)
\ge c n^{-(d-1)-D}\Delta(h)\Delta(k)\, b/n. \tag{20}$$

Summing over $x$ and the allowed block counts with their unrestricted probabilities gives at least

$$c\,T_\infty^q(h,k)\, b/n,$$

by (W1), since $p=2D+d-1$. Requiring ordinary chamber order in the chosen block as well costs only a negligible error, by its large starting gaps and concentration. This calculation therefore holds under the ideal measure with the conditional factor $c b/n$ for each eligible $e$.

Sum over the indicated blocks, over the partition and over the ends with weights $\alpha_e$. The mass of $\nu$ tends to one by (1). The sum of the masses of the opportunities in §12 is consequently bounded below by a positive constant. We may impose good data in all of them, since counting a bad path up to $O(n^{0.2})$ times costs $o(1)$ by (5). We may also pass to $\lambda$, dropping the negligible far-block failures. These opportunities are allowed to overlap. Their high-maximum refinements below are disjoint.

For every outside block the candidate $S_j$ on its trimmed set is at most $L+O_d(B)$ on these opportunities, except for negligible mass. Indeed near blocks use the unshifted widths themselves, and the far-block shifts change the width by at most $O_d(B)$ by concentration and the coupling. Since $B=o(\sqrt b)$, every outside candidate is at most $m_x+(K+2)\sqrt b$ for large $n$. More explicitly, keep the good data and the restrictions on $x$ and the counts in the chosen block, the two outside width restrictions and the bounds just obtained on all outside candidates. This is the event used in §14. There is no test on the shuffles or Gaussian bridges inside the chosen block under $\lambda$. The concentration estimates above bound the mass discarded in reaching this event and are not imposed as extra conditions.

<!-- page -->

### 14. Conclusion and scope

In the chosen block, $w_*=d m_x$ lies between fixed positive multiples of $\sqrt n$ and $|m_y-m_x|\le4C_1\sqrt l$. Lemma G3 of [G], with required level $m_x+(K+3)\sqrt l$, gives a probability bounded below by a fixed positive number that the block exceeds that level and its maximizing slot satisfies (19). This holds uniformly conditional on the data and the outside processes, since the chosen block is far. The constants may be small but are independent of $n$.

It follows from §13 that the sum of the masses of these refined events is bounded below by a positive constant. They are disjoint for distinct blocks of a given partition since each makes its own block strictly larger than all the others. Thus the conditional gain from §12 applies on mass bounded away from zero. Integrating yields

$$\int (V^+-V)\,d\lambda\ge c n^{1/4}\ell^{-C}.$$

Combining (15), (17), the negligible cost of the far-block orders, and (18) now proves (2), since $n^{0.23}=o(n^{1/4}\ell^{-C})$ for every fixed $C$. The argument of §2 proves (Q). $\square$

**Scope.** The result determines the exponent for every fixed $d$. The companion note [Sharp order of the critical-window error](SHARP-RATE.md) removes the logarithmic factors in (Q). A limiting constant and uniformity in growing $d$ remain outside these results. The estimates use no numerical asymptotic fits.

**References and included proofs**

[S] Scott Schubr. [Permutations with bounded jumps and no long increasing subsequence](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22), edition 4, 25 December 2026. See Theorem 1.5, Corollary 1.6 and §10, Question 3.

[B] [Bounded jumps beyond the critical window](PAPER.md). Encoding, local bounds, chamber kernels and enumeration.

[W] [A rate in the critical window](WINDOW-RATE.md). Kernel estimates, stopped ends and the matching upper bound up to logarithms.

[M] [A Gaussian bridge for a uniformly shuffled multiset](MULTISET.md). Elementary conditional coupling with quantitative errors.

[G] [Gaussian bridge estimates for two shifted coordinates](GAUSSIAN.md). Coupling, strict gain and local oscillations.

[D] [A quarter-power gap for 123-avoiding permutations](DYCK-GAP.md). An independent approach to the lower bound for two colors.

**Provenance.** The proof was developed and checked by AI assistants. It is a research draft with no external peer review, formal proof verification or claim of publication priority.

