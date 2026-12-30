# A rate in the critical window

## Quantitative convergence of the largest adjacent jump

Research note · 29 December 2026 · Companion to Bounded jumps beyond the critical window

**Theorem W.** Fix $d\ge2$. Choose a permutation of length $n$ uniformly among those with no increasing subsequence of length $d+1$. Let $J_n$ be its largest absolute difference between adjacent entries. With $G_d$ as in [Schubr, edition 4, Theorem 1.5 and Question 3](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22),

$$\sup_{m\ge1}\left|\Pr(J_n\le m)-G_d\left(\frac{m}{\sqrt{2dn}}\right)\right|=O_d\bigl(n^{-1/4}(\log n)^7\bigr). \tag{W}$$

Here the supremum can be taken over integers or reals. This gives a lower bound of $1/4$ for the decay exponent if it exists. The companion notes [Q](QUARTER-POWER.md) and [A](SHARP-RATE.md) prove a lower bound and remove the logarithmic losses.

**Idea.** A walk confined by strict ordering is a useful approximation to the pair of words that encodes the permutation. Shifting the ordering boundaries has only a small effect if the walk starts and ends far from them. The difficulty is that a cut far enough from the two ends to ensure this separation also changes the law of the largest jump. We use a sequence of cuts, doubling the length at each step. The change in the predicted probability at an early step is small, so even a relatively poor approximation to the walk at that step suffices.

### 1. Notation and normalizations

We use §§2–8 and (10) of the companion proof, denoted [B]. In particular $r=d-1$, $D=d(d-1)/2$, $p=d^2-1$, $S=\prod_{j=1}^{d-1}j!$, and $A_d=S\sqrt d\,(d/2)^{p/2}(2\pi)^{-r/2}$. The Vandermonde is $\Delta(x)=\prod_{i<j}(x_i-x_j)$. Let $\mathcal M$ consist of the zero-sum vectors with successive differences positive integers. Write

$$F(v)=\frac{(2\pi)^{2D}d^p}{A_d}v^{p/2}\sum_{\mu\in\mathcal M}\Delta(\mu)^2 e^{-4\pi^2dv|\mu|^2}.$$

This is $G_d(1/\sqrt{2dv})$ by the formula in Schubr, Corollary 1.6. We use the established fact that $G_d$ is a distribution function. We have $|vF'(v)|\le C_d$ for all $v>0$. Indeed the number of vectors with $|\mu|\le u$ is $O((1+u)^r)$ and $|\Delta(\mu)|\le C_d|\mu|^D$. Summing in shells of width $1/\sqrt v$ for $v\le1$ gives the bound also after differentiation. For $v\ge1$ the sum and $v$ times its derivative decay exponentially after multiplication by any fixed power of $v$.

<!-- page -->

### 2. Estimates for the walk at diffusive times

Let $n/2\le q\le n$. Let $x,y$ be strictly decreasing integer vectors on the same sum layer with coordinates of modulus at most $W=o(\sqrt n)$, where $W\ge1$. For finite integer $L$ assume $W=o(L)$, with both endpoints inside $\mathcal A_L$. Put $T_L$ as in [B, §6] and

$$R_L(x,y;q)=T_L^q(x,y)/T_\infty^q(x,y).$$

For the ranges used here the following bounds are uniform as $n$ tends to infinity.

$$T_\infty^q(x,y)=\frac{A_d}{S^2}q^{-p/2}\Delta(x)\Delta(y)(1+O(W^2/n)), \tag{W1}$$

$$R_L(x,y;q)=F(q/(d^2L^2))+O(W^2/n). \tag{W2}$$

We also need sensitivity to moving both endpoints. Suppose the smallest successive gap at either endpoint is at least $w$, and $B=o(w)$. Put $\delta=(d-1,\ldots,0)$. For $U=L$ or $U=\infty$,

$$|T_U^q(x\pm B\delta,y\pm B\delta)-T_U^q(x,y)|\le C (B/w)T_\infty^q(x,y). \tag{W3}$$

Take integer shifts so all points remain on their respective lattices. The two endpoints after translation still have equal coordinate sums.

**Uniform control of Fourier determinants.** In formula (6) of [B] take each free frequency in $[-\pi,\pi)$, with $\theta_d=0$. Write $F_\theta(x)=\det(e^{\mathrm i\theta_a x_b})$. We claim

$$|F_\theta(x)/\Delta(x)|\le C|\theta|^D,\quad |\nabla_x(F_\theta(x)/\Delta(x))|\le C|\theta|^{D+1}.$$

To see this, form the columns of successive divided differences at $x_1,\ldots,x_j$ for $1\le j\le d$. The determinant changes by the reciprocal Vandermonde up to sign. The order-$(j-1)$ divided difference of $e^{\mathrm i\theta_a t}$ is the integral of its $(j-1)$st derivative evaluated at convex combinations of the nodes, over the standard simplex of volume $1/(j-1)!$. This identity follows by induction. Integrating first along the line transferring weight from the first node to the last gives the difference of the two preceding simplex integrals divided by $x_j-x_1$. Differentiating in a node adds a factor of modulus at most $|\theta_a|$. The claims follow by expanding the determinant.

<!-- page -->

### 3. Proof of the kernel estimates

By [B, §8], $\lambda(\theta)\le e^{-c|\theta|^2}$. In (6) the integral or the normalized grid sum of $|\theta|^{2D+a}\lambda(\theta)^q$ is at most $C_a n^{-(p+a)/2}$ for $a\ge0$. For the grid this follows by scaling by $\sqrt n$ and summing a Gaussian on the resulting lattice, with its cell volume. The origin contributes zero since $D>0$. If the scaled mesh exceeds one, the exponential decay absorbs its powers.

It follows that after dividing the kernel by $\Delta(x)\Delta(y)$ its absolute size is $O(n^{-p/2})$ and its first derivatives in the two endpoints are $O(n^{-(p+1)/2})$, differentiating the Fourier expression on real endpoints before restricting it to lattice points. Along either shift segment each Vandermonde changes relatively by $O(B/w)$. With (W1) this proves (W3).

For (W1) and (W2), center $x,y$ as in [B, §8]. Their phases cancel. Uniformly over all frequencies the product of the two determinants divided by the two Vandermondes is

$$\Delta(\theta)^2/S^2+O(W^2|\theta|^{2D+2}).$$

Inside $|\theta|\le1/W$ this follows from the analytic expansion in [B, §8]. Outside, it follows from §2 above. Replacing $\lambda^q$ by $\exp(-qV(\theta)/d)$, where $V(\theta)=\sum_j(\theta_j-\bar\theta)^2$ and $\bar\theta$ is the mean, costs at most $Cq|\theta|^4 e^{-cn|\theta|^2}$ pointwise. This bound follows near zero by Taylor expansion and away from zero by decreasing $c$. Extending the leading Gaussian sum or integral to the whole space introduces an exponentially small error. The total error after division by both Vandermondes is $O(n^{-p/2} W^2/n)$.

The integral evaluates to (W1) by [B, §8]. For the grid, set $\theta=2\pi k/L$, $k_d=0$. Translate $k$ by its mean and order the result. Repeated entries give zero. Each $\mu\in\mathcal M$ arises in exactly $d!$ ordered ways, since one subtracts the last entry after an arbitrary ordering of $\mu$. Thus the finite kernel divided by its two Vandermondes equals

$$\frac{(2\pi)^{2D}}{S^2 L^p}\sum_{\mu\in\mathcal M}\Delta(\mu)^2 e^{-4\pi^2 q|\mu|^2/(dL^2)}+O(n^{-p/2}W^2/n).$$

Divide by (W1). The leading ratio is $F(q/(d^2 L^2))$, proving (W2). In particular (W1) gives a lower bound $c n^{-p/2}$ on the denominator, since both Vandermondes are positive integers.

<!-- page -->

### 4. A sequence of cuts

Write $\ell=\log n$. A quantity is negligible if it is $O_A(n^{-A})$ for every fixed $A$. By [B, (10)], passing from independent uniform letter pairs $(P,Q)$ to the uniform canonical law costs a factor $O(n^{p/2})$. In particular it preserves negligibility. Denote the canonical law by $\mathbb P$ and write $H_i$ for the difference of the two vectors of prefix counts, as in [B, §2].

Use rounded-up scales

$$M=10d\sqrt n\,\ell,\quad R=20dM,\quad t=n^{1/4}\ell^2,\quad B=100dt.$$

Call a canonical pair regular if $|H_i^a|\le\sqrt n\,\ell$ throughout, both words are balanced to tolerance $t$ on all intervals of length at most $R$, and every length-$t$ window in $P$ contains every ordered pair of distinct letters consecutively. Irregularity has negligible probability by the union bounds of [B, §§3–4]. Indeed $t^2/R$ grows as a constant times $\ell^3$ and the height estimate has exponent of order $\ell^2$.

All displacements of a regular pair have modulus less than $M$. Otherwise (3) in [B] would give a length-$M$ interval with at most $\sqrt n\,\ell$ copies of a letter, contradicting balance. In particular the ordering part of the outer comparison [B, §3] puts $H+B\delta$ in the strict chamber, including the intermediate half-steps. That part uses only the displacement bound, witnesses and regularity.

Let $b_0=\lceil n^{2/3}\rceil$, $b_j=2^j b_0$, and let $J$ be the largest index with $b_J\le n/\ell^8$. At each scale $b=b_j$ use

$$w_j=\sqrt b/\ell,\qquad W_j=\sqrt b\,\ell.$$

From either end inspect lengths starting at $b$ with spacing $\lceil C_d w_j^2\rceil$ up to $3b/2$. As in [B, §4], use reversed, negated increments from the right. Stop at the first inspection with every successive gap greater than $w_j$. A side succeeds if it stops and all its coordinates up to the stop have modulus at most $W_j$. These tests depend only on the letters read from that side.

Under $\mathbb P$ all cuts succeed except with negligible probability. The height bound follows by Hoeffding. On regular pairs, failure to stop forces a gap in $[-B,w_j]$ at each inspection. As $B=o(w_0)$, the maximum-atom argument in [B, §4] gives conditional probability at most $1/2$ for each such event after the first under independent letters, by choosing $C_d$ large. There are at least $c_d\ell^2$ inspections at each scale. Summing over $O(\ell)$ scales preserves negligibility.

<!-- page -->

### 5. Comparison with a chamber bridge

Call a pair $E$ of successful ends at scale $j$ eligible if it occurs in at least one regular canonical pair of length $n$. Denote the lengths by $s,u$, the stop heights by $h,k$, and put $q=n-s-u$. Their origin in two-sided stopping rules gives

$$\sum_E d^{-2(s+u)}\le1,\qquad q\ge n/2.$$

The first assertion follows from disjoint events under independent letters. Given eligible ends, the ideal middle is the uniform word pair forming a walk from $h$ to $k$ in the strict chamber with all intermediate half-steps allowed there. Its unrestricted weight is $T_\infty^q(h,k)$, positive by (W1). Define the finite measure $\nu_j$ by giving $E$ mass

$$\alpha_E T_\infty^q(h,k),\qquad \alpha_E=d^{-2(s+u)}/Z_n,\qquad Z_n=a_nd^{-2n},$$

and using the ideal middle conditionally. This measure and $\mathbb P$ are both on full word pairs. We claim that their sum of absolute mass differences satisfies

$$\sum_\omega|\mathbb P(\omega)-\nu_j(\omega)|=O(B/w_j). \tag{W4}$$

**Upper inclusion.** Every regular canonical pair with successful cuts has eligible ends. Its middle walk stays in the strict chamber after translation by $+B\delta$. This follows from §4. The total probability of exceptions is negligible.

**Lower inclusion.** Given eligible ends, every middle from $h$ to $k$ staying in the chamber after translation by $-B\delta$ yields a canonical pair, apart from negligible unrestricted middle weight uniformly in $E$. Discard middles failing balance to $t$ or with any coordinate increment from the initial height ever exceeding $2\sqrt n\,\ell$ in modulus. The same Hoeffding bounds apply. Then $|H_i^a|\le3\sqrt n\,\ell$ in the middle and balance holds to $2t$ across joins. All displacements have modulus less than $M$ by (3) in [B]. In the end pieces the heights themselves are at most $W_j$.

For clarity, matches at $i\le s-M$ and $i>n-u+M$ are inherited from the respective regular extensions. In the middle and within $4M$ on either end side, all gaps exceed $B$ by the inner shift and by $w_j-8t>B$ at the end collars. For distances below $2M$ this rules out inversions with reversed colours and supplies predecessor witnesses within $3dt$ positions wherever needed, exactly as in [B, §5]. Longer inversions are impossible. Thus the two colour conditions hold. No jump constraint is needed here.

<!-- page -->

### 6. Cancellation between successive scales

In the language of §5 the inner sets of middle words are contained in the ideal sets, which in turn are contained in the outer sets. The unrestricted weights of the two extreme sets are $T_\infty^q(h\pm B\delta,k\pm B\delta)$. Their difference is $O(B/w_j)$ times the ideal weight by (W3). The errors discarded in the lower inclusion stay negligible after summing with weights $\alpha_E$ because $\sum_E\alpha_E\le1/Z_n$. By the lower inclusion $\nu_j$ has mass at most $(1+o(1))/(1-O(B/w_j))$, hence bounded. The two inclusions now give (W4), since both measures give every retained word the same mass $d^{-2n}/Z_n$.

Fix an integer $L$ between $\sqrt n/(2d\ell)$ and $2\sqrt n\,\ell$. Put $F_*=F(n/(d^2L^2))$. Define the statistic $f_j$ on word pairs by the value $R_L(h,k;q)$ at successful cuts with equal endpoint sums, and $F_*$ otherwise. All successful endpoints lie in $\mathcal A_L$ for large $n$, since $W_J\le\sqrt n/\ell^3$. By (W2) and the derivative bound in §1,

$$|f_j-F_*|\le C b_j\ell^2/n. \tag{W5}$$

Under $\nu_j$, for $j<J$, the conditional mean of $f_{j+1}$ given $E$ equals $f_j$ up to a negligible error, uniformly in $E$. To prove this, expose the next cuts from both sides of the ideal middle. Under its uniform chamber bridge law, failure at the next scale is negligible. Indeed the inspection argument of §4 applies with lower gap bound zero, and the new height allowance is larger by $(\sqrt2-1)W_j$. Hoeffding controls the added increments. One can first bound these exceptional events for independent middle letters, then divide by $T_\infty^q(h,k)\ge c n^{-p/2}$. All read segments are disjoint. On success the newly read segments of the ideal middle stay in $\mathcal A_L$. Ordering holds by definition of the ideal law, and even at half-steps the spread is at most $2W_{j+1}+1<L$.

Here eligibility at scale $j+1$ is never tested. The original ends are excluded from the event being predicted. On success, the unexposed middle is uniform among chamber bridges between the two new heights. This follows by counting completions, since both stopping rules are decided by the exposed letters. Thus $f_{j+1}$ gives exactly the conditional chance of staying inside $\mathcal A_L$ for that remaining bridge. Before exposure the corresponding chance was $f_j$. Both values are bounded by one. This proves the conditional mean assertion.

<!-- page -->

### 7. The jump probability

Using (W4) on $f_{j+1}-f_j$ and (W5) to bound its size gives

$$|\mathbb E_{\mathbb P}(f_{j+1}-f_j)|\le C (B/w_j)b_j\ell^2/n+O(n^{-2}).$$

By summing this geometric bound and applying (W5) at the first scale, we obtain

$$|\mathbb E_{\mathbb P} f_J-F_*|\le C(b_0\ell^2/n+B\ell^3\sqrt{b_J}/n)+O(n^{-1}). \tag{W6}$$

This is the cancellation that permits the last cut to be close to the diffusive scale. Applying (W5) only at the last cut would give a much weaker error.

Take now $\sqrt n/\ell\le m\le\sqrt n\,\ell$ integral and set $L_+=\lceil m/d\rceil+dB$ and $L_-=\lfloor m/d\rfloor-dB$. Both widths are in the preceding range. At the last cuts define

$$I_\pm=\sum_E \alpha_E T_{L_\pm}^q(h\pm B\delta,k\pm B\delta).$$

Up to negligible errors, $I_-\le\mathbb P(J_n\le m)\le I_+$. The upper inclusion uses the full outer comparison in [B, §3] for regular pairs satisfying the jump bound. For the lower inclusion use the inner chamber argument of §5 above. The extra spread restriction gives $H^1-H^d<m/d-B$ in the middle. In the end pieces every absolute pairwise height difference is at most $2W_J=o(m)$, regardless of the ordering. With (4) of [B] and global balance to $2t$, each jump is at most $1+d(m/d-B+1)+4dt\le m$. All discarded weights remain negligible.

By (W3), replacing the shifted endpoints in $I_\pm$ by $h,k$ costs $O(B/w_J)$ in total. The new sum equals the integral of $f_J$ for width $L_\pm$ under $\nu_J$. By (W4) its replacement by the $\mathbb P$ expectation costs another $O(B/w_J)$. Apply (W6) and the derivative bound to replace $F(n/(d^2L_\pm^2))$ by $F(n/m^2)$ at cost $O(B/m)$. In total the error is

$$O\bigl(B/w_J+b_0\ell^2/n+B\ell^3\sqrt{b_J}/n+B/m\bigr)=O(n^{-1/4}\ell^7).$$

<!-- page -->

### 8. Tails and scope

For $m$ near the lower endpoint $\sqrt n/\ell$, the series in §1 is negligible by its Gaussian factor. At the upper endpoint $m=\lfloor\sqrt n\,\ell\rfloor$, take $L=\lfloor m/d\rfloor$. The probability for the chamber bridge from $\delta$ to itself of ever reaching spread $L$ is negligible. An exit requires at least one coordinate increment of order $\sqrt n\,\ell$ in unrestricted letters. Hoeffding and the union bound apply, followed by division by $T_\infty^n(\delta,\delta)$ of order $n^{-p/2}$. This also covers exits at intermediate points. Thus (W2) at fixed endpoints and the derivative bound give

$$1-F(n/m^2)=O(n^{-1}+1/m).$$

Monotonicity of both distribution functions then extends the estimate of §7 to all integer $m\ge1$. For real $m$ in the central interval, rounding by one changes the limiting distribution by $O(1/m)$ by the same derivative bound. Monotonicity handles the tails again. This proves (W). $\square$

**Checks.** The companion program `verify_window.py` checks the two features added to [B]. First it compares the series expression with finite chamber-bridge probabilities for $d=2,3,4$ at lengths $16,64,144$. Second it verifies by exact counting in 36 cases that exposing the first qualifying times from both ends preserves the mean completion probability when an already exposed exit is assigned probability zero. Numerical convergence and finite examples are checks on the formulas. The estimates above prove the theorem.

**References and dependencies**

[B] [Bounded jumps beyond the critical window](PAPER.md), included in this collection. The argument here uses the word encoding, the local bounds, the Fourier formula, the Gaussian normalization and the tableau count. It does not assume either conjecture on large $n/m^2$.

[S] Scott Schubr, [Permutations with bounded jumps and no long increasing subsequence](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22), edition 4, 25 December 2026. Theorem 1.5, Corollary 1.6 and Question 3. The rate argument supplements the convergence theorem there.

**Provenance.** This is an AI-generated proof draft. It has not undergone external peer review or formal proof verification. No priority claim is made.

