# Sharp order of the critical-window error

## An upper and lower bound within constant factors

Research note · 29 December 2026 · AI-generated proof draft for independent review

**Theorem A.** For each fixed integer $d\ge2$ let $J_n$ be the largest absolute adjacent jump in a uniform permutation of $1,\ldots,n$ with no increasing subsequence of length $d+1$. There are $0<c_d<C_d<\infty$ such that for all sufficiently large $n$,

$$c_d n^{-1/4}\le\sup_{m\ge1}\left|\Pr(J_n\le m)-G_d\left(\frac m{\sqrt{2dn}}\right)\right|\le C_d n^{-1/4}. \tag{A}$$

Here $G_d$ is the distribution function in [Schubr, ed. 4, Theorem 1.5](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=5). The supremum can use integers or real numbers. This strengthens the exponent statement in [Question 3 of the same paper](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22). It leaves open whether a limiting constant exists.

**Structure of the argument.** We use the companion proofs [B], [W] and [Q] listed at the end. The largest width $M$ in the middle of the two-word walk has a more accurate distribution than is needed here. This remains true under the actual permutation law. We show that a discrepancy between its threshold test and the jump test requires a visit close to the upper width boundary. A short interval containing that visit may have unusually large letter-count fluctuations. The cost of the fluctuations and the probabilities of approaching and leaving the boundary must be counted together. This avoids a logarithmic loss from bounding fluctuations everywhere at once.

The upper estimate is integrable in the threshold after rescaling. For the lower bound we use [F] to remove the logarithms from the first-moment gain of [Q]. Integrating the upper estimate in the distant tail then forces a discrepancy of the required size at a threshold of order at most $\sqrt n$.

**Notation.** As in [Q], put $\ell=\log n$, $p=d^2-1$, $D=d(d-1)/2$. In this note write $s=d-1$ for the dimension of a sum layer. Constants may depend on $d$. A negligible error is smaller than every fixed inverse power of $n$. Write $H$ for the difference of the two prefix count vectors and call $H^1-H^d$ the width even on a word pair that is not strictly ordered.

<!-- page -->

### 1. A more accurate reference law for the actual words

Take the eligible ends, middle and three measures $\mathbb P,\nu,\nu^+$ of [Q, §1]. Let $M$ always denote the maximum first-minus-last coordinate in the unshifted middle, including half-steps. On canonical pairs missing eligible cuts, a negligible event, set $M=0$. The middle length is $q\sim n$. We claim

$$\sup_m|\mathbb P(dM\le m)-G_d(m/\sqrt{2dn})|\le n^{-0.2505+o(1)} \tag{1}$$

for integer $m\ge1$. By [Q, (3)] this already holds for $\nu$. We explain the additional comparison in detail. It suffices to take $\sqrt n/\ell\le m\le\sqrt n\,\ell$, since the tails follow by monotonicity and [W, §8]. Write $L=m/d$.

Use the data and near and far blocks of [Q, §§3–8]. The extra restriction $M\le L$ factors by blocks conditional on the data. Intersect each of the lower, upper and ordinary order tests with the corresponding block restriction. In a far block the difference is negligible. In a near block of starting width $m_x$, the extra restriction is constant up to negligible probability when $|m_x-L|>A$, where $A=\sqrt b\,\ell^2$ and $b=\lfloor n^{0.8}\rfloor$. Indeed block fluctuations and the endpoint drift are $O(\sqrt b\,\ell)$ up to negligible exceptions. Hence [Q, (8)] still applies in these cases.

For near blocks with $|m_x-L|\le A$ use instead the larger symmetric-difference bound [Q, (9)]. Their integrated weight, including the inverse factors from [Q, (10)], is at most

$$\int_{\mathrm{good}}\sum_{\mathrm{near},\ |m_x-L|\le A}\left(1+\frac b{gg'}\right)d\nu^+
\le n^{0.2+o(1)}(A/w)^4=n^{-0.198+o(1)},$$

where $w=n^{0.4995+o(1)}$ is the separation scale in [Q] and $g,g'$ are the selected endpoint gaps. For $d=2$ the sum is empty since $g=m_x$ and $L\gg A$. For $d\ge3$ repeat the count in [Q, (4)] with one specified small gap and a width interval of length $O(A)$. Holding the other gaps fixed restricts one further gap to $O(A)$ choices, since the width is their sum. This gains $O(A/w)$ up to powers of $\ell$ at either endpoint. The right width is within $2A$ of $L$ by the block totals. Translation by $B\delta$ only shifts the width interval. Sum the dyadic bounds as in [Q, (6)].

<!-- page -->

### 2. A walk estimate at the upper boundary

The telescoping estimate of [Q, §8] thus costs at most $n^{-0.15-0.198+o(1)}$ on the exceptional near blocks. The other blocks cost at most $n^{-0.2985+o(1)}$ and bad data at most $n^{-0.2785+o(1)}$. This proves (1).

For an integer $\Lambda$ write $T_\Lambda$ for the strict chamber kernel of [B, §6] with width strictly below $\Lambda$, checking both half-steps. Let $x,z$ be points on the same sum layer in that region, with $\max_j|x_j|=o(\Lambda)$. Write $a=\Lambda-(z_1-z_d)$. For $1\le a\le\Lambda/4$, uniformly in integer $t\ge0$,

$$T_\Lambda^t(x,z)\le C\Delta(x)\Lambda^{-(s+D)}\frac a\Lambda e^{-ct/\Lambda^2}. \tag{2}$$

Here $\Delta(x)=\prod_{i<j}(x_i-x_j)$. All estimates apply for large $\Lambda$ under the small-endpoint condition above.

For $t\ge\Lambda^2$ this follows from [B, (7)–(8)]. Use $\psi_\Lambda(x)\le C\Delta(x)\Lambda^{-D}$ and the first-last sine factor $\psi_\Lambda(z)\le\pi a/\Lambda$.

For shorter times the kernel vanishes unless $t\ge c_0\Lambda$, by the maximum two-unit change in width per step. Split the time into two nearly equal parts $t_1,t_2$. For the first part we use

$$T_\infty^{t_1}(x,v)\le C\Delta(x)t^{-(s+D)/2}.$$

If $v_1-v_d\ge\Lambda/2$ and $v$ lies in the bounded region, the right side gains a factor $C e^{-c\Lambda^2/t}$. We justify this off-diagonal estimate next.

The version of [B, (6)] with only the starting point alternated, before symmetrizing frequencies, gives the integral over the $s$-torus of

$$e^{\mathrm i\theta\cdot v}\det(e^{-\mathrm i\theta_j x_k})\lambda(\theta)^{t_1},\qquad
\lambda(\theta)=d^{-2}\sum_{a,b}e^{\mathrm i(\theta_a-\theta_b)},\quad\theta_d=0,$$

with normalized measure. For real frequencies the divided differences of [W, §2] bound the determinant by $C\Delta(x)|\theta|^D$. The Gaussian bound on $\lambda$ gives the first estimate.

<!-- page -->

### 3. Short times and approach to the boundary

For the gain, translate the contour by $\mathrm i\eta$ in the first $s$ coordinates, where $\eta=\epsilon(v_1,\ldots,v_s)/t$ and $\epsilon$ is sufficiently small and positive. Periodicity and analyticity justify the translation. The sum of the coordinates of $v$ equals that of $x$, hence is $o(\Lambda)$. With spread in $[\Lambda/2,\Lambda]$, the norm of its first $s$ coordinates is between two positive multiples of $\Lambda$. Thus $|\eta|$ is bounded and may be taken small.

Uniformly on the original frequency cube,

$$|\lambda(\theta+\mathrm i\eta)|\le\exp(C|\eta|^2-c|\theta|^2).$$

Indeed $\lambda(\mathrm i\eta)\le\exp(C|\eta|^2)$ since the step is bounded and centered. After division by this real number the function is a characteristic function of a tilted step, with mass uniformly bounded below at zero and each of the $s$ unit vectors. Squaring the modulus and comparing those terms gives the Gaussian bound. The divided-difference estimate for the complex determinant is at most

$$C\Delta(x)(|\theta|+|\eta|)^D\exp(C|\eta|\max_j|x_j|).$$

This follows from the same simplex integrals as in [W, §2]. The endpoint exponential contributes $\exp(-\epsilon\sum_{j\le s}v_j^2/t)$. Choosing $\epsilon$ small and then using $\max_j|x_j|=o(\Lambda)$ leaves exponential decay in $\Lambda^2/t$. The factor $(1+\Lambda/\sqrt t)^D$ from Gaussian integration is absorbed by reducing the decay constant. This proves the first-part estimates.

For the second part reverse the walk from $z$ and keep only the upper wall. The distance to that wall changes at each of the $2t_2$ half-steps by $+1,-1,0$ with respective probabilities $1/d,1/d,1-2/d$. These independent steps are killed on reaching zero. If $p_j(u)$ is the unrestricted probability of displacement $u$ in $j$ half-steps, reflection gives transition probability $p_j(v-a)-p_j(v+a)$ to positive height $v$.

Summing over positive heights telescopes to at most $C a/\sqrt t$. For terminal height at least $\Lambda/2$, the same sum is at most $C(a/\sqrt t)e^{-c\Lambda^2/t}$, since at most $2a$ terms remain at distances at least $\Lambda/4$. The local bound $p_j(u)\le C j^{-1/2}e^{-cu^2/j}$ follows by splitting the steps in halves. One half must have displacement of modulus at least $|u|/2$, and the other has maximum atom $O(j^{-1/2})$ by conditioning on its number of nonzero steps.

<!-- page -->

### 4. Which visits can change the jump test?

For intermediate width at least $\Lambda/2$ use the first-part exponential gain, and for smaller width use the second-part gain. Summing the two-step convolution bounds the kernel by

$$C\Delta(x)t^{-(s+D)/2}\frac a{\sqrt t}e^{-c\Lambda^2/t}.$$

For $t\le\Lambda^2$ this implies (2). The calculation includes the case $d=2$ where the one-dimensional walk has parity restrictions.

Return to an integer threshold $m$ with $\sqrt n/\ell\le m\le\sqrt n\,\ell$, and $L=m/d$. We bound the probability of a discrepancy between $J_n\le m$ and $M\le L$ under the canonical law. We may discard negligible events throughout this step. Use the concentration, ordering and displacement estimates of [Q, §§3,7]. Also require every window of length $\lceil\ell^3\rceil$ in $P$ to contain every consecutive pair of distinct colors. The same disjoint-pair test as in [B, §3] suffices.

Write $D_i=\sigma_i-i$. On a discrepancy all displacements have modulus at most $C_d L$.

- If $M\le L$, the translated order $H+B\delta$ and zero coordinate sum bound all middle coordinates by $L+O_d(B)$, and the ends have modulus at most $W=o(L)$. Apply [Q, (13)].
- If $J_n\le m$, use [B, §2] directly.

In the first case pick a jump exceeding $m$, at position $i$. In the second pick a middle time attaining $M>L$ and take the adjacent full time $i$ if necessary. These positions are farther than any fixed multiple of $L$ from both middle endpoints, for all sufficiently large $n$ on the concentration event. Indeed within that distance of either end all heights have modulus at most $W+O_d(\sqrt L\,\ell)=o(L)$, so all widths and jumps there are $o(L)$ by [Q, (13)].

Partition the middle into cells of length $\lceil L\rceil$ with a possible short last cell. Enlarge the cell containing $i$ by $K_d\lceil L\rceil$ on each side, with $K_d$ a sufficiently large fixed integer. This interval stays inside the middle and contains all matching and witness positions used locally below. Write $U=1+L^{-1/2}\max |N_a(I)-|I|/d|$, taking the maximum over every subinterval $I$ in the enlarged cell, every letter $a$ and both words, with $N_a(I)$ its count. We have $U=O_d(\ell)$ by concentration. For independent letters on any such cell,

$$\Pr(U\ge j)\le C e^{-c j^2}\qquad(j\ge1), \tag{3}$$

by bounding subinterval sums by twice the maximal absolute prefix sum and applying the maximal Hoeffding inequality.

<!-- page -->

### 5. Combining the letter and walk bounds

Set $j=\lfloor U\rfloor$, so $1\le j\le U\le2j$. At all the local positions used below, rank matching gives

$$|D_t/d-H_t^{P_t}|\le U\sqrt L.$$

This follows by counting in $Q$ on the interval between the position and the image, contained in the enlarged cell. In the case of a jump exceeding $m$, all successive differences $H_i^a-H_i^{a+1}$ are at least $-C U\sqrt L$. Indeed take an occurrence of $a+1$ within $\lceil\ell^3\rceil$ slots of $i$. At that position the difference of the two rank residuals in [Q, (12)] is positive. Replacing the image by its position costs at most $2U\sqrt L$ in the difference of counts. Moving the height back to $i$ costs at most $2\lceil\ell^3\rceil$. Thus any pairwise difference at $i$ is at most the first-minus-last width plus $O_d(U\sqrt L)$. Comparing the two displacements at the large jump proves $H_i^1-H_i^d\ge L-C U\sqrt L$.

In the other case choose consecutive colors $1,d$ within $\lceil\ell^3\rceil$ of $i$. Their displacement difference and the jump condition give $M\le L+C U\sqrt L$, since a half-step alters the width by at most one. Throughout the enlarged cell, all widths differ from the one at $i$ by $O_d(U\sqrt L)$ by definition of $U$.

Consequently in both cases the translated middle stays strictly inside the width

$$\Lambda=\lceil L+(d-1)B+C_2 j\sqrt L\rceil+1$$

for a sufficiently large fixed $C_2$. At the two endpoints of the enlarged cell the distance to this upper wall is at most $C_3 j\sqrt L$. The translation $(d-1)B$ is added to both widths and the wall. It does not enter these distances. We have $\Lambda\sim L$ uniformly, since $j=O(\ell)$ and $B=o(L)$.

Fix ends $e$ and divide the unrestricted weight for one chosen cell and $j$ by $T_\infty^q(h,k)$. The number of possible translated starting points of the enlarged cell is at most $C L^{s-1}j\sqrt L$. Indeed on its fixed sum layer the successive gaps determine the point, and their sum is restricted to an interval of length $O(j\sqrt L)$. Given this point, all possible cell words have total weight at most $Ce^{-c j^2}$ under the required fluctuation event by (3). Their terminal points are determined. For the two outside portions use (2) separately with distances at most $C_3 j\sqrt L$, reversing the last portion by symmetry.

<!-- page -->

### 6. A uniform and integrable error bound

The two outside lengths sum to $q-O_d(L)\ge n/2$. Their outer endpoints are $h+B\delta,k+B\delta$ with coordinates $o(L)$. Each translated Vandermonde is within a bounded factor of its unshifted value since $B=o(w)$. By [W, (W1)] the divisor is at least $c n^{-p/2}\Delta(h)\Delta(k)$. Multiplying the preceding bounds gives at most

$$C n^{p/2}L^{-2(s+D)}(j/\sqrt L)^2
  L^{s-1}j\sqrt L\,e^{-c j^2-cn/L^2}
= C(\sqrt n/L)^p j^3 L^{-3/2}e^{-c j^2-cn/L^2}.$$

This estimate charges each possible discrepancy to a cell, regardless of how that cell was chosen by the permutation. Sum over $j\ge1$ and the at most $C n/L$ cells whose enlargements fit inside the middle. Then sum over $e$ with weights $\alpha_e T_\infty^q(h,k)$ of bounded total mass. Since all relevant canonical words have their ordinary unrestricted weights divided by $Z_n$, this gives

$$\mathbb P\big(\{J_n\le m\}\triangle\{M\le L\}\big)
\le C n^{-1/4} y^{p+5/2}e^{-cy^2}+\text{a negligible error},\qquad y=\sqrt n/L. \tag{4}$$

In particular, putting $s_0=m/\sqrt n$, equations (1) and (4) give

$$\left|\mathbb P(J_n\le m)-G_d(m/\sqrt{2dn})\right|
\le C n^{-1/4} s_0^{-p-5/2}e^{-c/s_0^2}+n^{-0.2505+o(1)}. \tag{5}$$

The estimate is uniform on $\sqrt n/\ell\le m\le\sqrt n\,\ell$. The factor multiplying $n^{-1/4}$ is bounded everywhere and integrable at infinity. For smaller $m$, use monotonicity at the lower endpoint and the small-argument exponential bound for $G_d$ in [W]. For larger $m$, use monotonicity at the upper endpoint and $1-G_d=O(1/n+1/m)$ there by [W, §8]. These observations prove the upper bound of (A). Rounding a real argument costs $O(1/m)$ in the central interval and the same tail comparisons apply.

<!-- page -->

### 7. The matching lower bound

First improve [Q, (2)] to

$$\int M\,d\nu-\mathbb E_{\mathbb P}(J_n/d)\ge c n^{1/4}. \tag{6}$$

The sole change in [Q, §§12–14] is to use Lemma F of [F] for the chosen block. It gives (19) there with the bound $C_0\sqrt{w_*}$ in place of $C_0\sqrt{w_*\log\log n}$. The event is defined using $S_i$ alone. Auxiliary variables used in proving its probability are not conditioned on when applying the independent noise. The two-slot proof of [G, Lemma G2] now gives at least a constant times $\sqrt{w_*}$, hence at least $c n^{1/4}$ on the winning event. Its mass is still bounded below by a fixed positive constant, and all discarded first-moment errors are $O(n^{0.23})$. This proves (6).

Let $D_n$ denote the integer supremum in (A). Sum the tail differences for $dM$ under $\nu$ and $J_n$ under $\mathbb P$. The sum beyond $\lfloor\sqrt n\,\ell\rfloor$ is bounded above by the negligible tail sum for $dM$ by [Q, §2]. At each positive integer up to that cutoff, [Q, (1) and (3)] give

$$\nu(dM>m)-\mathbb P(J_n>m)
=\mathbb P(J_n\le m)-G_d(m/\sqrt{2dn})+O(n^{-0.2505+o(1)}).$$

This includes the total-mass correction $\nu(\Omega)-1=O(n^{-0.27})$. Summed over the cutoff range, these errors are $o(n^{1/4})$. For a large fixed $K$ the contribution of (5) from $K\sqrt n$ to the cutoff is at most

$$C n^{1/4}K^{-p-3/2}+o(n^{1/4}),$$

by summing the decreasing power. Choose $K$ to make this less than half the lower bound in (6) after multiplication of (6) by $d$. The first $K\sqrt n$ positive thresholds contribute at most $K\sqrt n D_n$, with rounding and threshold zero costing $O(1)$. Therefore $D_n\ge c_d n^{-1/4}$, proving (A). $\square$

The argument also shows that at some integer threshold at most $K\sqrt n$ the true distribution function exceeds its limit approximation by at least $c_d n^{-1/4}$. It makes no assertion about the sign at every threshold.

<!-- page -->

### 8. Dependencies and verification

**How to read the proof.** Section 1 sharpens the comparison of order restrictions from [Q]. Sections 2–6 estimate the cost of a change in the threshold test directly by counting walks. Section 7 uses [F] to sharpen the lower bound. In particular the upper bound never uses the lower bound or an assumed power law.

[B] [Bounded jumps beyond the critical window](PAPER.md), especially §§2–8. The chamber kernels, their reflection formulas, the displacement bound and the normalization are used here.

[W] [A rate in the critical window](WINDOW-RATE.md), especially §§1–3 and §8. These give the series and derivative bounds, the normalization of the chamber bridge and the small and large threshold comparisons.

[Q] [The quarter-power exponent in every dimension](QUARTER-POWER.md). This supplies the common measures, block data, conditional tests, endpoint estimates and the strict-gain argument.

[M] [A Gaussian bridge for a uniformly shuffled multiset](MULTISET.md). This is the block approximation used in [Q].

[G] [Gaussian bridge estimates for two shifted coordinates](GAUSSIAN.md). The proof of (6) uses its two-slot inequality.

[F] [A fixed local drop at a high maximum](FIXED-DROP.md). This replaces the logarithmic local bound in [G] by a uniform bound.

**Problem source.** Scott Schubr, [Permutations with bounded jumps and no long increasing subsequence](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22), Luminary Research Archive, edition 4, 25 December 2026, Theorem 1.5, Corollary 1.6 and §10. The problem asks for the exponent of the supremum error. The two-sided order in (A) implies that exponent without a logarithmic qualification.

**Finite checks.** The companion scripts verify integer word counts, test the walk reflections, decompose bridges at stopping times, and check the exact Gaussian covariance identities and powers of $n$. They are independent of the proof of asymptotic order. In particular a short list of numerical errors cannot determine the exponent.

**Provenance.** This is an AI-generated research draft. The arguments have been checked by AI assistants. They have not been formally verified or externally peer reviewed. No claim of publication priority is made.

