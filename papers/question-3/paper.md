# Sharp convergence for the largest adjacent jump

## Question 3 on permutations with no long increasing subsequence

Paper II · 29 December 2026 · Research draft for independent review

**Abstract.** How quickly does the largest jump between successive entries of a permutation approach its limiting law? For permutations avoiding an increasing subsequence of fixed length, we obtain matching bounds of order $n^{-1/4}$ for the uniform error. The upper bound counts visits of a walk close to a width constraint. The lower bound comes from a loss of variance when two coordinates of a bridge are sampled at different times. A local estimate at a maximum keeps both bounds free of logarithmic factors.

### 1. Statement and proof strategy

Fix $d\ge2$. Choose a permutation of $1,\ldots,n$ uniformly among those with no increasing subsequence of length $d+1$. Write $J_n$ for its largest absolute jump between neighbors. Let $G_d$ be the distribution in Schubr [1, Theorem 1.5], given explicitly in §4.

**Theorem.** There exist $0<c_d<C_d<\infty$ such that for all sufficiently large $n$,

$$c_d n^{-1/4}\le \epsilon_n:=\sup_{m\ge1}\left|\Pr(J_n\le m)-G_d\left(\frac{m}{\sqrt{2dn}}\right)\right|\le C_d n^{-1/4}. \tag{1}$$

The supremum may be over integer or real thresholds. Thus $\theta_d=1/4$ in [Question 3, edition 4, §10](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22). We also find an integer $m=O_d(\sqrt n)$ where the signed error is positive and at least $c_d n^{-1/4}$, possibly with a smaller constant. The existence of a limiting constant for $n^{1/4}\epsilon_n$ remains open here.

**Where the power comes from.** The walk formed from two color words has height of order $\sqrt n$. Matching equal ranks therefore samples one word about $\sqrt n$ positions away. Counts on that shorter interval fluctuate by order $n^{1/4}$. Dividing by $\sqrt n$ gives the proposed scale. To show it survives maximization, we compare an expected jump with an expected walk width.

**Proof plan.** Sections 3–12 compare the width under two measures with the same limit, to error $o(n^{-1/4})$. Sections 13–14 bound the chance that the jump and width tests differ, retaining integrable decay in the threshold. Sections 15–21 prove a gain of order $n^{1/4}$ in the mean. Section 22 turns it into a lower bound at a bounded rescaled threshold. The three appendices prove the kernel, boundary and coupling estimates used below. No result on Conjectures 1 or 2 is assumed.

<!-- page -->

### 2. Scales and error terms

All constants may depend on fixed $d$. Write $\ell=\log n$. A negligible error is $O_A(n^{-A})$ for every fixed $A$. All decimals in exponents are exact rationals. In the tables, an exponent $u$ on an error denotes an upper bound $n^{u+o(1)}$, absorbing fixed powers of $\ell$. Keep probability errors separate from errors in the unscaled mean.

| Scale | Choice | Use in the proof |
|---|---|---|
| End cuts | $b_j=2^j\lceil n^{2/3}\rceil$ | Last scale $a=b_J\le n^{0.999}$, maximal on this grid |
| Cut gaps and heights | $w=\sqrt a/\ell$, $W=\sqrt a\,\ell$ | Separation and height at both cuts, each $n^{0.4995+o(1)}$ |
| Order shift | $B=100d\lceil n^{1/4}\ell^2\rceil$ | Outer chamber for the true words |
| Block and trim | $b=\lfloor n^{0.8}\rfloor$, $r=\lceil n^{0.68}\rceil$ | Blocks of length $l$ between $b$ and $2b$, with $r$ slots trimmed on each side |
| Gap thresholds | $A=\sqrt b\,\ell^2$, $a_0=\sqrt r\,\ell^2$ | A nearby ordering wall and the smallest allowed endpoint gap |
| Test tolerance | $E=n^{0.2}\ell^{10}$ | Absorbs the shuffle and rank errors |
| Local distances | $L=m/d$, $w_*=d m_x$ | Width threshold and separation of two slots in a winning block |

| Error | Power of $n$ | Calculation |
|---|---|---|
| Cut comparison | $-0.2505$ | $1/4+0.999/2-1$, from (W6) |
| Bad endpoints | $-0.2785$ | $0.2+3(0.34-0.4995)$, from (5) |
| Two small gaps | $-0.397$ | $0.2+6(0.4-0.4995)$ |
| Near blocks | $-0.0985$ | $0.2+3(0.4-0.4995)$, a weight before testing |
| Order comparison | $-0.2985$ | $-0.0985-0.2$, from (6) and (8) |
| Near and at width wall | $-0.348$ | $0.2+4(0.4-0.4995)-0.15$ |
| Bad data in the mean | $0.2215$ | $0.5-0.2785$ |
| Trimming in the mean | $0.22$ | $0.68-0.8+0.34$ |
| Shuffle and time shift | $0.20,\ 0.16$ | $0.8/4$ and $0.5-0.68/2$ |
| Summed reference error | $0.2495$ | $0.5-0.2505$ over $O(\sqrt n\,\ell)$ thresholds |

The two leading contributions are of order $n^{-1/4}$ in probability in (U) and $n^{1/4}$ in the mean in (G). The last row shows why the end cuts must stop strictly short of scale $n$.

<!-- page -->

### 3. Two words and the exact order test

Complement the permutation by replacing each value $u$ by $n+1-u$. This preserves $J_n$. The complemented permutation $\sigma$ has no decreasing subsequence of length $d+1$. Give position $i$ the color $P_i$ equal to the length of a longest decreasing subsequence ending there. Put $Q_{\sigma_i}=P_i$. The entries in each color increase [2].

Conversely, words $P,Q$ with equal multiplicities determine a permutation by matching the $k$th occurrence of each color in $P$ with its $k$th occurrence in $Q$. This is a union of $d$ increasing subsequences. Its colors agree with the preceding rule precisely when every inversion goes from a smaller to a larger color and every position of color $c>1$ has an earlier, larger entry of color $c-1$. The first condition bounds the length of a decreasing subsequence ending at that position by $c$, while tracing the witnesses attains $c$. Both conditions follow from the defining longest lengths by extending a subsequence or taking its penultimate term.

For $a=1,\ldots,d$ write $P_a(i),Q_a(i)$ for prefix counts. Define $H_i^a=P_a(i)-Q_a(i)$, $D_i=\sigma_i-i$ and, for $v=\sigma_i$ and $c=P_i$,

$$R_a(i)=P_a(i)-Q_a(v),\qquad R_c(i)=0,\qquad H_i^c=Q_c(v)-Q_c(i). \tag{2}$$

The first $P_a(i)$ images of color $a$ occupy exactly the first $P_a(i)$ slots of that color in $Q$. Thus for $a\ne c$ an inversion into $i$ from color $a$ exists exactly when $R_a(i)>0$. Our exact test for a canonical pair is

$$R_{c-1}(i)>0\quad(c>1),\qquad R_a(i)\le0\quad(a>c). \tag{3}$$

If $J_n\le m$ then $|D_i|\le(d-1)m$ [1, Lemma 2.1]. For $D_i>0$ at least $D_i$ smaller entries follow $\sigma_i$, so the smallest is at most $\sigma_i-D_i$. Starting at $i$, successive record minima drop by at most $m$ each and form a decreasing subsequence of length at most $d$. For $D_i<0$ reverse and complement.

Under independent uniform letters, every length-$n$ pair has weight $d^{-2n}$. Denote the mass of canonical pairs by $Z_n$. Conditioning on them gives the uniform permutation law $\mathbb P$, by uniqueness. We will use $Z_n\asymp n^{-(d^2-1)/2}$, proved in Appendix A. Thus negligibility survives conditioning on canonical pairs.

<!-- page -->

### 4. The chamber and the reference law

A full step first adds $e_{P_i}$ and then subtracts $e_{Q_i}$, where $e_a$ are unit vectors. Write $m_x=x_1-x_d$ for width. On each fixed sum layer put $T_L(x,y)$ equal to the unrestricted weight of steps from $x$ to $y$ staying inside

$$\mathcal A_L=\{x:x_1>\cdots>x_d>x_1-L\}$$

at both endpoints and at the intermediate half-step. The threshold $L$ here is an integer greater than $d$ or is infinite, in which case only strict order is required. Reversal interchanges the letters within each step and makes the kernel symmetric. Put

$$s=d-1,\quad D=d(d-1)/2,\quad p=2D+s=d^2-1,\quad S=\prod_{i=1}^{d-1}i!,$$
$$\Delta(x)=\prod_{i<j}(x_i-x_j),\quad A_d=S\sqrt d\,(d/2)^{p/2}(2\pi)^{-s/2},\qquad\delta=(d-1,\ldots,0).$$

Let $\mathcal M$ consist of the zero-sum vectors with successive differences positive integers. Schubr's limiting law [1, Corollary 1.6] satisfies

$$F(v):=G_d(1/\sqrt{2dv})=\frac{(2\pi)^{2D}d^p}{A_d}v^{p/2}\sum_{\mu\in\mathcal M}\Delta(\mu)^2 e^{-4\pi^2dv|\mu|^2}.$$

We use $|vF'(v)|\le C$ for $v>0$. There are $O((1+u)^s)$ terms with $|\mu|\le u$ and $|\Delta(\mu)|\le C|\mu|^D$. Sum in shells of width $1/\sqrt v$ for $v\le1$, also after differentiation. For $v\ge1$ the sum and its derivative decay exponentially even after multiplication by a fixed power of $v$.

**Estimates from Appendix A.** For $n/2\le q\le n$ and ordered integer endpoints $x,y$ of the same sum, with coordinates bounded by $W=o(\sqrt n)$, $W\ge1$, we have, uniformly for finite $L$ with $W=o(L)$,

$$T_\infty^q(x,y)=\frac{A_d}{S^2}q^{-p/2}\Delta(x)\Delta(y)(1+O(W^2/n)), \tag{W1}$$

$$R_L(x,y;q):=\frac{T_L^q(x,y)}{T_\infty^q(x,y)}=F(q/(d^2L^2))+O(W^2/n). \tag{W2}$$

Formula (W1) holds without a width bound. If the smallest successive gap at either endpoint is at least $w$ and $B=o(w)$ is a positive integer, then for $U=L$ or $\infty$,

$$|T_U^q(x\pm B\delta,y\pm B\delta)-T_U^q(x,y)|\le C(B/w)T_\infty^q(x,y). \tag{W3}$$

<!-- page -->

### 5. Revealing two ends

Let $M_0=\lceil10d\sqrt n\,\ell\rceil$, $t_0=\lceil n^{1/4}\ell^2\rceil$ and $B=100dt_0$. Call a canonical pair regular if $|H_i^a|\le\sqrt n\,\ell$ everywhere, each count in either word on every interval of length at most $20d M_0$ differs from the interval length divided by $d$ by at most $t_0$, and every length-$t_0$ window of $P$ contains every color. Hoeffding's inequality and a union bound give negligible failure under $\mathbb P$. For counts the exponent is at least a constant times $\ell^3$.

For a regular pair $|D_i|<M_0$ by (2), since an interval of length $M_0$ contains more than $\sqrt n\,\ell$ occurrences of each color. Thus $R_a(i)-R_c(i)$ differs from $H_i^a-H_i^c$ by at most $2t_0$. At a position of color $a+1$, (3) gives $H_i^a-H_i^{a+1}>-2t_0$. Every time lies within $t_0$ of such a position, each gap changes by at most two per step, and a half-step costs at most one. Consequently $H+B\delta$ is strictly ordered throughout.

At each scale $b_j$ in §2 put $w_j=\sqrt{b_j}/\ell$, $W_j=\sqrt{b_j}\,\ell$. From either end, inspect lengths starting at $b_j$ and spaced by $\lceil C_d w_j^2\rceil$ up to $3b_j/2$. From the right read negated increments in reverse from zero, giving $H_{n-u}$ after $u$ letters whenever the two words have matching counts. Stop at the first inspection with every successive gap greater than $w_j$. A side succeeds if it stops and all coordinates read up to that time have modulus at most $W_j$.

All cuts succeed with negligible exceptions under $\mathbb P$. Hoeffding controls the height. Failure to stop on a regular pair forces some gap into $[-B,w_j]$ at each inspection. Under unrestricted letters each gap increment over $v$ steps has maximum atom $O_d(v^{-1/2})$. Indeed among the $2v$ letters the number in that pair of colors is binomial with success probability $2/d$. Given their locations the contributions are independent fair signs. Use the central binomial bound and an exponential lower tail for their number. Since $B=o(w_0)$, a union bound over gaps gives conditional chance at most $1/2$ at each inspection after the first, for sufficiently large $C_d$. There are at least $c_d\ell^2$ inspections. Summing over scales and conditioning costs only a polynomial factor.

<!-- page -->

### 5.1. A comparison at each scale

Call a pair $e$ of successful ends at scale $j$ eligible if it occurs in some regular canonical pair. Write $s_L,s_R$ for their lengths, $h,k$ for their stop heights and $q=n-s_L-s_R\ge n/2$. Give each independent middle word pair its ordinary weight multiplied by

$$\alpha_e=d^{-2(s_L+s_R)}/Z_n.$$

Keep only middles taking $h$ to $k$. This defines a base measure on full word pairs. Its total mass is at most $\sum_e\alpha_e\le 1/Z_n$, since the stopping rules give disjoint end events. Its canonical restriction differs from $\mathbb P$ by negligible missing mass. The ideal measure $\nu_j$ keeps instead the middles in strict order, with mass $\alpha_e T_\infty^q(h,k)$ at $e$. Conditional on $e$ this is a uniform chamber bridge. We claim

$$\sum_{\omega}|\mathbb P(\omega)-\nu_j(\omega)|=O(B/w_j). \tag{W4}$$

For the outer comparison, every regular canonical pair with successful cuts has eligible ends and an ordered middle after adding $B\delta$.

For the inner comparison, keep a middle that is strictly ordered after subtracting $B\delta$. Discard middles failing the count tolerance $t_0$ from §5 or having a height increment from $h$ exceeding $2\sqrt n\,\ell$ in modulus in some coordinate. This costs negligible unrestricted middle weight uniformly in $e$. Across a join the tolerance is now $2t_0$. As the heights have modulus at most $3\sqrt n\,\ell$, (2) still gives $|D_i|<M_0$. At positions at least $M_0$ inside either inherited end the matches and tests (3) are unchanged from a regular extension. For the right end use occurrences counted from the right and express $R_a$ as a difference of suffix counts. In the middle all gaps exceed $B$. Within $M_0$ of either cut on the end side they exceed $w_j-8t_0>B$. Thus (3) follows there as well, since the error in each rank difference is at most $4t_0$.

The two translated sets bracket the ideal set. Their weights at $e$ differ by at most $C B/w_j$ times its ideal weight by (W3). The inner comparison gives $(1-C B/w_j)\nu_j(\Omega)\le1+o(1)$, since $\sum_e\alpha_e$ is polynomially bounded. Both measures give every retained pair the same weight. The bracket and the bounded mass now prove (W4).

<!-- page -->

### 6. Cancellation between successive scales

Fix an integer $L$ between $\sqrt n/(2d\ell)$ and $2\sqrt n\,\ell$. Put $F_*=F(n/(d^2L^2))$. Define the statistic $f_j$ on word pairs by the value $R_L(h,k;q)$ at successful cuts with equal endpoint sums, and $F_*$ otherwise. All successful endpoints lie in $\mathcal A_L$ for large $n$, since $W_J\le\sqrt n/\ell^3$. By (W2) and the derivative bound in §4,

$$|f_j-F_*|\le C b_j\ell^2/n. \tag{W5}$$

Under $\nu_j$, for $j<J$, the conditional mean of $f_{j+1}$ given $e$ equals $f_j$ up to a negligible error, uniformly in $e$. To prove this, expose the next cuts from both sides of the ideal middle. Under its uniform chamber bridge law, failure at the next scale is negligible. Indeed the inspection argument of §5 applies with lower gap bound zero, and the new height allowance is larger by $(\sqrt2-1)W_j$. Hoeffding controls the added increments. One can first bound these exceptional events for independent middle letters, then divide by $T_\infty^q(h,k)\ge c n^{-p/2}$. All read segments are disjoint. On success the newly read segments of the ideal middle stay in $\mathcal A_L$. Ordering holds by definition of the ideal law, and even at half-steps the spread is at most $2W_{j+1}+1<L$.

Here eligibility at scale $j+1$ is never tested. The original ends are excluded from the event being predicted. On success, the unexposed middle is uniform among chamber bridges between the two new heights. This follows by counting completions, since both stopping rules are decided by the exposed letters. Thus $f_{j+1}$ gives exactly the conditional chance of staying inside $\mathcal A_L$ for that remaining bridge. Before exposure the corresponding chance was $f_j$. Both values are bounded by one. This proves the conditional mean assertion.

Using (W4) on $f_{j+1}-f_j$ and (W5) to bound its size gives

$$|\mathbb E_{\mathbb P}(f_{j+1}-f_j)|\le C (B/w_j)b_j\ell^2/n+O(n^{-2}).$$

By summing this geometric bound and applying (W5) at the first scale, we obtain

$$|\mathbb E_{\mathbb P} f_J-F_*|\le C(\lceil n^{2/3}\rceil\ell^2/n+B\ell^3\sqrt{a}/n)+O(n^{-1}). \tag{W6}$$

The initial error has power $-1/3$ and the accumulated error has power $-0.2505$. At the final scale (W5) alone would give only $n^{-0.001+o(1)}$.

At the final scale put $w=w_J$, $W=W_J$. Denote the base measure by $\mu$, the ideal measure by $\nu=\nu_J$, and the outer restriction of $\mu$ by $\nu^+$. The latter contains $\nu$ and has bounded mass by (W3)–(W4). Let $M$ be the maximum of the original, untranslated width over the final middle, including both half-steps. Set $M=0$ on canonical pairs missing eligible cuts. For $L=\lfloor m/d\rfloor+1$, $f_J$ is exactly the conditional probability of $dM\le m$ under $\nu$.

The bound $B/w=n^{-0.2495+o(1)}$ from (W4) is too large for the last comparison. We next work conditional on the counts inside blocks to gain the missing precision.

<!-- page -->

### 7. Interior blocks and their endpoints

Partition the $q$ middle steps into blocks. Put

$$b=\lfloor n^{0.8}\rfloor,\quad r=\lceil n^{0.68}\rceil,\quad A=\sqrt b\,\ell^2,\quad a_0=\sqrt r\,\ell^2.$$

Choose an offset uniformly from $0,\ldots,b-1$, independently given the ends. Use first length $b$ plus the offset, then lengths $b$, combining a final remainder with the preceding full block. Each length $l$ lies in $[b,2b]$. A block has time interval $[0,l]$ in local coordinates. Its trimmed interval is $I=[r,l-r]$. There are $O(n^{0.2})$ blocks.

The data we fix consist of $e$, the partition and the counts of each letter of $P,Q$ in each block. This fixes the endpoint vectors $x,y$ of each block. Under $\mu$ conditional on these data, the two words of each block are independent uniform shuffles, independently across blocks. No chamber or canonical test is imposed in this conditioning.

We may use the following concentration bounds throughout at a cost of negligible mass. All coordinates of $H$ have modulus at most $\sqrt n\,\ell$. Every count on an interval of length $j\ge1$ in either full word differs from $j/d$ by at most $\sqrt j\,\ell$. Every interval of length $\lceil\ell^3\rceil$ in $P$ contains every ordered pair of distinct colors consecutively. These follow by Hoeffding and a union bound for the full independent words, since $\mu$ is the restriction of that law divided by $Z_n$. For each prescribed pair use disjoint consecutive slots, giving failure at most $(1-d^{-2})^{\lfloor\ell^3/2\rfloor}$ per interval. Fixed factors in the tolerances are harmless.

Call the data good when all of the following hold.

- All endpoint coordinates have modulus at most $\sqrt n\,\ell$, and the counts in each block are within $\sqrt l\,\ell$ of $l/d$.
- Every successive gap at every endpoint is greater than $a_0$.
- At each left endpoint at most one successive gap is at most $A$.

A block with such a gap is called near, and its gap will be called the selected gap. The others are far blocks. In either case every gap greater than $A$ at the start stays greater than $A/2$ throughout with negligible exceptions. Over either end strip of length $2r$ every gap stays greater than $a_0/2$. This follows from concentration on the corresponding intervals. For these two block assertions separately, conditional on the fixed good data, the exceptions also have negligible probability by Appendix C and Gaussian tails.

<!-- page -->

### 8. How often can an order constraint matter?

Under $\nu^+$ conditional on eligible ends, consider a fixed middle time $i$, and put $t=\min(i,q-i)$. For one or two distinct gap indices with thresholds $1\le z_j\le 2A$, the probability that all these gaps of the translated path are at most $z_j$ is bounded by

$$\ell^{C}\prod_j(z_j/w)^3+\text{a negligible error}. \tag{4}$$

To prove this, the Fourier bound in Appendix A gives, for every $v\ge1$ and ordered endpoints,

$$T_\infty^v(x,y)\le C v^{-p/2}\Delta(x)\Delta(y).$$

With (W1) at the full bridge length, the conditional mass at $z$ at time $i$ is at most $C t^{-p/2}\Delta(z)^2$ when $t\ge1$. Also $z$ is within $\sqrt t\,\ell$ per coordinate of the nearer endpoint except with negligible probability. To see this, use unrestricted concentration from the nearer side and divide by the full bridge kernel, at least $c n^{-p/2}$. Reversal preserves the two half-step rule.

For $t\le w^2/(16\ell^2)$ the chosen gaps cannot be this small outside that exception, including at $t=0$. Otherwise all coordinates lie within $U=C\sqrt t\,\ell^3$ of zero. On a fixed sum layer the $d-1$ integer gaps determine the point. For $j_0$ specified gaps there are at most $(2U)^{d-1-j_0}\prod_j z_j$ points, and the squared Vandermonde is at most $(2U)^{d(d-1)-2j_0}\prod_j z_j^2$. Combining proves (4).

In applying (4) to the original $H$ one adds $B$ to the thresholds. This is harmless for thresholds at least $a_0$, since $B=o(a_0)$. A union bound over endpoints therefore shows that the $\nu^+$ mass of bad data is at most

$$n^{0.2+o(1)}\big((a_0/w)^3+(A/w)^6\big)\le n^{-0.2785+o(1)}. \tag{5}$$

The same bound holds under $\nu$ and $\mathbb P$, up to negligible exceptions. In particular discarding bad data costs at most $n^{0.2215+o(1)}$ in first moments of variables bounded by $O(\sqrt n\,\ell^C)$ outside negligible tails, provided their second moments grow at most polynomially, as verified in §15.

For a near block let $x,y$ denote its endpoint vectors, and $g,g'$ the selected gap at these endpoints. We will use the integrated bound

$$\int_{\mathrm{good}}\sum_{\mathrm{near}}\left(1+\frac b{gg'}\right)d\nu^+\le n^{-0.0985+o(1)}. \tag{6}$$

Indeed $g\le A$ and $g'\le A+4\sqrt l\,\ell\le1.5A$ by the block totals, so adding $B$ keeps the thresholds below $2A$. Use $1/(gg')\le (g^{-2}+(g')^{-2})/2$ and sum (4) over dyadic gap ranges from $a_0$ to $2A$ at each endpoint. This costs at most $n^{0.2+o(1)}(A/w)^3$ over all blocks.

**Adding a width band.** If in addition $|m_x-L|\le A$ with $L\ge\sqrt n/(2d\ell)$, the right side of (6) improves to $n^{-0.198+o(1)}$. For $d=2$ such a near block is impossible. Otherwise fixing all but one of the other gaps leaves $O(A)$ choices for that gap since their sum is the width. In (4) this saves a factor $O(A/w)$ up to powers of $\ell$. At the right endpoint the width is within $2A$ of $L$ by the totals. Translation shifts the band by $(d-1)B$ without changing its length. Apply the same dyadic sum at either endpoint.

<!-- page -->

### 9. Approximating a shuffled block

Fix good data. For a block of length $l$, let $P_c(t)$ and $Q_c(t)$ in local formulas denote the counts of color $c$ from the start of that block, each centered by subtracting $t/d$, with linear interpolation. These local processes have deterministic linear interpolations of their endpoint totals as their means. Denote their Gaussian approximations, with the same means, by $p_c(t),q_c(t)$. The centered random parts are independent vector bridges for the two words, with covariance

$$\big(\min(s,t)-st/l\big)\Sigma,\qquad \Sigma_{ac}=d^{-1}\mathbf 1_{\{a=c\}}-d^{-2}.$$

By Appendix C they can be coupled independently on all blocks with uniform error $O(b^{1/4}\ell^2)$ outside negligible conditional probability. Put $E=n^{0.2}\ell^{10}$. We use the extra logarithms to absorb fixed factors and the errors from changing positions. All such couplings are made before applying any order tests.

Suppose the block is near with selected colors $j,j+1$. Put $z=dx_j$ and on $I$ form

$$Y(t)=g+p_j(t)-p_{j+1}(t)-q_j(t+z)+q_{j+1}(t+z).$$

Here $z$ can have either sign. All shifted times lie inside the block since $|z|\le d\sqrt n\,\ell=o(r)$. Write $Y_0$ for the process with shift zero. It is a scalar bridge on $[0,l]$ from $g$ to $g'$ with variance rate $4/d$.

For a fixed threshold $v$ with $|v|\le2B$, the probability that $\min_{[0,l]}Y_0$ belongs to an interval of length $\eta$ around $v$ is at most $C\eta\ell^2/\sqrt b$ when $\eta\le2B$. Indeed for $z_0<\min(g,g')$ reflection of Brownian motion at $z_0$ and division by the free transition density give

$$\Pr(\min Y_0>z_0)=1-\exp\left(-\frac{2(g-z_0)(g'-z_0)}{(4/d)l}\right). \tag{7}$$

Differentiate, using $g,g'\le2A$. The omitted edge strips are above $a_0/2$ with negligible exceptions, by bridge concentration and the endpoint bounds. Thus minima on $I$ have the same threshold probabilities up to negligible errors in this range.

<!-- page -->

### 10. A common shift at an ordering boundary

There are two comparisons of $Y$ and $Y_0$ that serve different purposes.

**A comparison in distribution.** On $I$ the law of $Y$ can be coupled to the law of $Y_0$ so their uniform distance is $o(E)$ outside negligible probability. For a scalar standard bridge on $[0,l]$ translated in time by $z$, the variance of the left endpoint on $I$ is $(r+z)(l-r-z)/l$. The right endpoint conditional on the left has mean equal to the left value times $(r-z)/(l-r-z)$ and variance $(l-2r)(r-z)/(l-r-z)$. Use identical standard normals for these two samples with shifts $z$ and zero, then identical residual bridges between them. Each square root changes by $O(|z|/\sqrt r)$ and the regression factor changes by $O(|z|/l)$. The linear word means add $O(|z|\ell/\sqrt b)$. Since $|z|/\sqrt r=O(n^{0.16}\ell)$, this proves the assertion for the $Q$ contrast, leaving the $P$ contrast unchanged. We use this same coupling for the two extreme colors in §17.

**A comparison on the original sample.** With the original common $p,q$ the uniform difference is bounded by $B/4$ except with negligible probability. Indeed the centered bridge increments over intervals of length at most $d\sqrt n\,\ell$ are $O_d(n^{1/4}\ell^{3/2})$ with such exceptions by reflection and a union bound. Linear drifts are smaller. The same holds for the word counts themselves under the coupling.

Define $L_i,U_i$ in each near block $i$ by the tests $\min_I Y>E$ and $\min_I Y>-E$, respectively. Let $C_i$ be strict chamber order for the actual unshifted middle word steps in the block, including half-steps, and $O_i$ that order after translation by $B\delta$. In far blocks set $L_i=U_i$ always true. Their order tests fail only with negligible probability. Conditional on the data, in a near block we have

$$|\Pr(U_i)-\Pr(C_i)|+|\Pr(L_i)-\Pr(C_i)|\le n^{-0.2+o(1)}, \tag{8}$$

$$\Pr(U_i\triangle C_i)+\Pr(L_i\triangle C_i)\le n^{-0.15+o(1)}. \tag{9}$$

For (8) use the comparison in distribution and (7) at distance $O(E)$. The unshifted word test differs from positivity of $Y_0$ only in this error range or on negligible events. The half-step can change a gap by at most one. For (9) use the original coupling and (7) at distance $O(B)$. In particular $U_i$ implies $O_i$ outside negligible probability. Also

$$p_i^+=\Pr(O_i)\ge c\min(1,gg'/b) \tag{10}$$

by (7), since both gaps exceed $a_0$ and errors of order $n^{-0.2+o(1)}$ are smaller than $a_0^2/b\ge n^{-0.12}$.

<!-- page -->

### 11. The exact color conditions behind the block tests

We show on good data that, up to negligible $\mu$ mass on the coupled space,

$$\bigcap_i L_i\ \subseteq\ \{\text{canonical}\}\ \subseteq\ \bigcap_i U_i. \tag{11}$$

We may use the full-word concentration bounds of §7 here, since we integrate over the data. For $v=\sigma_i$ at a position of color $c$, (2) gives $|v-i|<M_0$ as in §5. Applying concentration on this scale yields

$$|v-i-dH_i^c|=O_d(n^{1/4}\ell^{3/2}). \tag{12}$$

In particular

$$R_a(i)-R_c(i)=H_i^a-H_i^c+O_d(n^{1/4}\ell^{3/2}). \tag{13}$$

Equations (12)–(13) hold for every matched pair on the concentration event of §7. They require neither good data nor the block order tests, a point used in §§13 and 16. Thus all tests (3) are automatic where the relevant gaps are large. This covers the edge strips and the far blocks. Under the lower tests it also covers comparisons spanning a gap larger than $A$ at the start. Indeed the selected gap cannot go below $-B$ by the original-sample comparison of §10 and the shuffle coupling. All other gaps exceed $A/2$.

Both inherited ends satisfy (3) farther than $M_0$ from a cut by exactly the suffix and prefix argument of §5.1. Closer to the cuts the gaps are at least $w-O_d(n^{1/4}\ell^{3/2})$, so (3) holds there too.

It remains to check the selected pair in the trimmed interval of a near block. If $c=j$ or $j+1$ and $t$ is the local time of the global position $i$, then $|H_i^c-x_j|=O(A)$ by concentration and the selected gap bound. By (12), $|v-i-z|=O(A)$. Replacing $v$ by $i+z$ in the difference of the two $Q$ counts costs $O(\sqrt A\,\ell)$ since their deterministic linear terms cancel. The bridge coupling then gives

$$R_j(i)-R_{j+1}(i)=Y(t)+o(E). \tag{14}$$

This proves sufficiency of the lower tests. For necessity, if $Y(t)\le-E$ at some real $t\in I$, there is an occurrence of $j+1$ within $\lceil\ell^3\rceil+2$ slots still in $I$. The change in $Y$ over that distance is $o(E)$, by the word coupling and bounded increments of the words. Equation (14) violates (3) there. This completes (11).

<!-- page -->

### 12. Comparing the two width distributions

**Integration over the block data.** Conditional on fixed good data, the events in each of the three products $\bigcap L_i,\bigcap U_i,\bigcap C_i$ are independent across blocks. In replacing one product by another, telescope one block at a time. Each unchanged factor has probability at most $p_i^+$ plus a negligible quantity. The lower bound (10), and its trivial counterpart on far blocks, allow all such additions to be absorbed into a factor $1+o(1)$ in the product. Thus (8) bounds the difference of the two product probabilities by

$$n^{-0.2+o(1)}\left(\prod_i p_i^+\right)\sum_{\mathrm{near}}\left(1+\frac b{gg'}\right)+\text{a negligible error}.$$

Indeed changing one factor leaves a product missing only its own $p_i^+$, and (10) bounds its reciprocal. Integrating the product $\prod_i p_i^+$ against the base data measure gives exactly the translated chamber measure on the data. By (6) the total cost on good data is at most $n^{-0.2985+o(1)}$. This argument bounds the integral of the absolute conditional differences, so it also bounds their sum after collecting by the ends. Using (5) and (11), and including the negligible missing mass, we obtain

$$\sum_e|\mathbb P(e)-\nu(e)|\le n^{-0.27},\qquad |\nu(\Omega)-1|\le n^{-0.27}. \tag{R}$$

**Impose a width bound.** Take $\sqrt n/\ell\le m\le\sqrt n\,\ell$ and impose $M\le L=m/d$ on each product. Conditional on the data this restriction factors over blocks. In a far block the error remains negligible. In a near block with $|m_x-L|>A$ the new test is constant up to negligible probability, by the block fluctuation bound $O(\sqrt b\,\ell)$, so (8) still applies. On the band $|m_x-L|\le A$, use the symmetric difference (9) instead. The last estimate in §8 bounds the integrated cost by $n^{-0.15-0.198+o(1)}$.

Together with (5), this proves $|\mathbb P(dM\le m)-\nu(dM\le m)|\le n^{-0.27}$. Taking the final cut in (W6) with integer width $\lfloor m/d\rfloor+1$, and using (R) to replace the law of its ends, gives

$$\left|\nu(dM\le m)-F(n/m^2)\right|+
\left|\mathbb P(dM\le m)-F(n/m^2)\right|\le n^{-0.2505+o(1)}. \tag{T}$$

Here rounding costs $O(1/m)$ by §4. Under $\nu$, the mass of $dM>\sqrt n\,\ell$ is negligible by unrestricted concentration, the polynomial bound on $\sum_e\alpha_e$ and $W=o(\sqrt n)$. At $m$ near $\sqrt n/\ell$ the series in §4 is negligible. At the upper endpoint, (R) and (T) give $1-F(n/m^2)\le n^{-0.2505+o(1)}$. Monotonicity therefore extends (T) to all integer thresholds, allowing the mass correction in (R).

<!-- page -->

### 13. When can the width and jump tests disagree?

Fix an integer $\sqrt n/\ell\le m\le\sqrt n\,\ell$, and put $L=m/d$. We work under $\mathbb P$, on the concentration event of §7 and the outer order of §5. Negligible exceptions may be discarded. Write $D_i=\sigma_i-i$ as in §3. If the tests $J_n\le m$ and $M\le L$ disagree, all displacements have modulus at most $C_d L$.

- If $M\le L$, the translated order $H+B\delta$ and zero coordinate sum bound all middle coordinates by $L+O_d(B)$, and the ends have modulus at most $W=o(L)$. Apply (12).
- If $J_n\le m$, use §3 directly.

In the first case pick a jump exceeding $m$, at position $i$. In the second pick a middle time attaining $M>L$ and take the adjacent full time $i$ if necessary. These positions are farther than any fixed multiple of $L$ from both middle endpoints, for all sufficiently large $n$ on the concentration event. Indeed within that distance of either end all heights have modulus at most $W+O_d(\sqrt L\,\ell)=o(L)$, so all widths and jumps there are $o(L)$ by (12).

Partition the middle into cells of length $\lceil L\rceil$ with a possible short last cell. Enlarge the cell containing $i$ by $K_d\lceil L\rceil$ on each side, with $K_d$ a sufficiently large fixed integer. This interval stays inside the middle and contains all matching and witness positions used locally below. Write $U=1+L^{-1/2}\max \left|N_a(I)-|I|/d\right|$, taking the maximum over every subinterval $I$ in the enlarged cell, every letter $a$ and both words, with $N_a(I)$ its count. We have $U=O_d(\ell)$ by concentration. For independent letters on any such cell,

$$\Pr(U\ge j)\le C e^{-c j^2}\qquad(j\ge1), \tag{H}$$

by bounding subinterval sums by twice the maximal absolute prefix sum and applying the maximal Hoeffding inequality.

<!-- page -->

### 13.1. Locating both ends of the cell

Set $j=\lfloor U\rfloor$, so $1\le j\le U\le2j$. At all the local positions used below, rank matching gives

$$|D_t/d-H_t^{P_t}|\le U\sqrt L.$$

This follows by counting in $Q$ on the interval between the position and the image, contained in the enlarged cell. In the case of a jump exceeding $m$, all successive differences $H_i^a-H_i^{a+1}$ are at least $-C U\sqrt L$. Indeed take an occurrence of $a+1$ within $\lceil\ell^3\rceil$ slots of $i$. At that position the difference of the two rank residuals in (3) is positive. Replacing the image by its position costs at most $2U\sqrt L$ in the difference of counts. Moving the height back to $i$ costs at most $2\lceil\ell^3\rceil$. Thus any pairwise difference at $i$ is at most the first-minus-last width plus $O_d(U\sqrt L)$. Comparing the two displacements at the large jump proves $H_i^1-H_i^d\ge L-C U\sqrt L$.

If $J_n\le m$ but $M>L$, choose consecutive colors $1,d$ within $\lceil\ell^3\rceil$ of $i$. Their displacement difference and the jump condition give $M\le L+C U\sqrt L$, since a half-step alters the width by at most one. Throughout the enlarged cell, all widths differ from the one at $i$ by $O_d(U\sqrt L)$ by definition of $U$.

Consequently in both cases the translated middle stays strictly inside the width

$$\Lambda=\lceil L+(d-1)B+C_2 j\sqrt L\rceil+1$$

for a sufficiently large fixed $C_2$. At the two endpoints of the enlarged cell the distance to this upper wall is at most $C_3 j\sqrt L$. The translation $(d-1)B$ is added to both widths and the wall. It does not enter these distances. We have $\Lambda\sim L$ uniformly, since $j=O(\ell)$ and $B=o(L)$.

<!-- page -->

### 14. Counting visits and the upper bound

**Wall estimate (Appendix B).** Let $x,z$ lie in the same sum layer of $\mathcal A_\Lambda$, with $\max_j|x_j|=o(\Lambda)$, and let $a=\Lambda-m_z$ satisfy $1\le a\le\Lambda/4$. Uniformly for integer $t\ge0$,

$$T_\Lambda^t(x,z)\le C\Delta(x)\Lambda^{-(s+D)}\frac a\Lambda e^{-ct/\Lambda^2}. \tag{B}$$

Fix ends $e$ and divide the unrestricted weight for one chosen cell and $j$ by $T_\infty^q(h,k)$. The number of possible translated starting points of the enlarged cell is at most $C L^{s-1}j\sqrt L$. Indeed on its fixed sum layer the successive gaps determine the point, and their sum is restricted to an interval of length $O(j\sqrt L)$. Given this point, all possible cell words have total weight at most $Ce^{-c j^2}$ under the required fluctuation event by (H). Their terminal points are determined. For the two outside portions use (B) separately with distances at most $C_3 j\sqrt L$, reversing the last portion by symmetry.

The two outside lengths sum to $q-O_d(L)\ge n/2$. Their outer endpoints are $h+B\delta,k+B\delta$ with coordinates $o(L)$. Each translated Vandermonde is within a bounded factor of its unshifted value since $B=o(w)$. By (W1) the divisor is at least $c n^{-p/2}\Delta(h)\Delta(k)$. Multiplying the preceding bounds gives at most

$$C n^{p/2}L^{-2(s+D)}(j/\sqrt L)^2
  L^{s-1}j\sqrt L\,e^{-c j^2-cn/L^2}
= C(\sqrt n/L)^p j^3 L^{-3/2}e^{-c j^2-cn/L^2}.$$

This estimate charges each possible discrepancy to a cell, regardless of how that cell was chosen by the permutation. Sum over $j\ge1$ and the at most $C n/L$ cells whose enlargements fit inside the middle. Then sum over $e$ with weights $\alpha_e T_\infty^q(h,k)$ of bounded total mass. Since all relevant canonical words have their ordinary unrestricted weights divided by $Z_n$, this gives

$$\mathbb P\big(\{J_n\le m\}\triangle\{M\le L\}\big)
\le C n^{-1/4} y^{p+5/2}e^{-cy^2}+\text{a negligible error},\qquad y=\sqrt n/L. \tag{U}$$

In particular, putting $s_0=m/\sqrt n$, equations (T) and (U) give

$$\left|\mathbb P(J_n\le m)-G_d(m/\sqrt{2dn})\right|
\le C n^{-1/4} s_0^{-p-5/2}e^{-c/s_0^2}+n^{-0.2505+o(1)}. \tag{V}$$

The estimate is uniform on $\sqrt n/\ell\le m\le\sqrt n\,\ell$. The factor multiplying $n^{-1/4}$ is bounded everywhere and integrable at infinity. Outside this interval use monotonicity of both distribution functions and the endpoint estimates of §12. On the central interval rounding a real threshold costs $O(1/m)$ by §4. This proves the upper bound in (1). The decay of the factor at large $s_0$ will be used again in §22.

<!-- page -->

### 15. A statistic on the trimmed intervals

To prove the reverse bound it is enough, by the integrable estimate (V), to show

$$\int M\,d\nu-\mathbb E_{\mathbb P}(J_n/d)\ge c n^{1/4}. \tag{G}$$

We will justify this reduction in §22. For a far block write $m_x=x_1-x_d$ and let $h_1=dx_1$, $h_2=-dx_d$. Both are nonnegative by ordering and zero sum. With the centered local Gaussian processes of §9 form

$$S_i(t)=m_x+p_1(t)-p_d(t)-q_1(t+h_1)+q_d(t-h_2),\qquad t\in I.$$

For a near block instead use $S_i(t)=H^1(t)-H^d(t)$, taking the actual heights with linear interpolation and the local time origin at the block start. Put $V=\max_{i,t\in I} S_i(t)$, where the maximum uses integer times in the corresponding trimmed intervals. This notation refers to a maximum over all blocks and their trimmed slots.

We first show, restricting the right side to good data,

$$\mathbb E_{\mathbb P}(J_n/d)\le \int_{\mathrm{good}} V\,d\mathbb P +n^{0.23}. \tag{15}$$

Gaussian couplings are included in the integral. Bounds on rare exceptions may always be used for first moments here. Word statistics are polynomially bounded, and the Gaussian processes have polynomial second moments by reflection and the fixed data bounds. The base measure has polynomial mass. Cauchy–Schwarz thus preserves negligibility. On good data, $V$ lies between $0$ and $C\sqrt n\,\ell^2$ with negligible exceptions. Indeed the endpoint widths are at least $(d-1)a_0$ and the motion up to the first trimmed time, including the shifts, is smaller than $a_0/2$ with negligible exceptions.

For a far block and a global position $j$ at local time $t\in I$ of color $c$, (12) gives $|\sigma_j-j-dx_c|=O(\sqrt b\,\ell^2)$. Rank matching yields

$$\frac{\sigma_j-j}{d}=x_c+p_c(t)-q_c(t+dx_c)+o(E). \tag{16}$$

In fact subtract the centered $Q$ count at the image from the centered $P$ count at $j$, and replace the image time by $t+dx_c$ using concentration over the error interval. The same estimate holds at the next position with its own color and with the same $t$ on the right side, by bounded one-slot changes and the coupling. All arguments lie within this block even at the endpoints of $I$.

The $d$ expressions on the right side of (16) without the errors are strictly ordered since their offsets $x_c$ have gaps greater than $A$ and the variation is $O(\sqrt b\,\ell)=o(A)$. Hence the jump divided by $d$ is at most $S_i(t)+O(E)$. In a near block, (12) and the outer order $H+B\delta$ give the upper bound $S_i(t)+O_d(B)$. By (6), the mass of having any near block is at most $n^{-0.0985+o(1)}$ on good canonical data, so this larger error contributes only $n^{0.1515+o(1)}$.

<!-- page -->

### 16. Removing the block boundaries and order tests

**Trimming.** Choose the first position of a maximizing jump before drawing the independent offset. That position is farther than $2b$ from the cuts on the middle side with negligible exceptions. Indeed, within the two ends and within $2b+2$ additional slots, heights are bounded by $W+O(\sqrt b\,\ell)$, so the jumps are $O_d(W+\sqrt b\,\ell)$ by (12). But $J_n\le n^{0.4998}$ has negligible probability. By §3 this would bound all displacements by $(d-1)n^{0.4998}$ and hence every $|H_i^c|$ by the same number. The latter follows by counting rank matches crossing the cut at $i$ in either direction. For independent words, confining even one coordinate to this interval has negligible probability. On each disjoint run of length $\lceil C_d n^{0.9996}\rceil$ the increment must have modulus at most $2(d-1)n^{0.4998}$. A single-coordinate increment is a difference of two independent binomials. Its largest atom is $O_d(C_d^{-1/2}n^{-0.4998})$ by the binomial bound, so the interval has probability at most $1/2$ for large $C_d$. There are order $n^{0.0004}$ independent runs.

For a fixed maximizing position this far inside, the offset puts it outside all trimmed sets with probability $O(r/b)$. On that event move to the closest trimmed integer time, at distance at most $2r$. The original jump divided by $d$ is at most the width there plus $O_d(B+\sqrt r\,\ell)$ by (12), outer order and concentration. At a far block this width differs from $S_i$ by $O_d(B)$ by the shift estimate. Thus the boundary error in expectation is

$$O_d((r/b)(B+\sqrt r\,\ell))=n^{0.22+o(1)}.$$

The bad-data contribution is covered by (5). Combining with §15 proves (15).

**Order tests.** We next prove

$$\int_{\mathrm{good}} V\,d\mathbb P\le\int_{\mathrm{good}} V\,d\nu+n^{0.23}. \tag{17}$$

Replace the canonical restriction by $\bigcap U_i$ using (11) and nonnegativity up to negligible errors. Telescope changes to $C_i$ as in §12. For a near block being changed, condition on all other blocks and replace its candidate maximum in $V$ temporarily by the fixed width $m_x$. Then $V$ with this replacement is independent of this block's words and bridges. On any single block the change costs at most $O(A)$ outside negligible probability. In far blocks both tests agree outside negligible probability, so no such estimate is needed there.

<!-- page -->

### 17. Restoring a missing part of the Gaussian variation

For the temporary statistic the probability difference (8) applies. For the error made using it, multiply the bound $O(A)$ by the probability of the symmetric difference (9). Formally one may clip the overall statistic to $[0,\sqrt n\,\ell^3]$ before telescoping, since the clipped tails are negligible. The changed block is independent of the unchanged tests conditional on the data. By (6) and (10) the total error is at most

$$n^{-0.0985+o(1)}\left(n^{0.5-0.2}+n^{0.4-0.15}\right)\le n^{0.21}.$$

This proves (17), with room to spare.

Now retain only good data and impose the order tests $C_i$ only in near blocks. Call the resulting measure $\lambda$. It differs from $\nu$ on good data by negligible mass, since far blocks already have large gaps. Given the data under $\lambda$, the word and bridge in each far block retain their original joint law. These coupled pairs are independent across blocks and independent of the near blocks.

In each far block add to $S_i$ the noise

$$R_i(t)=\frac{W_i(t+h_1)-W_i(t-h_2)}{d},$$

where the $W_i$ are independent standard centered Brownian bridges over their respective blocks, independent of everything else. Leave near blocks unchanged. Write $V^+$ for the new maximum. We claim

$$\int V^+\,d\lambda\le\int M\,d\nu+n^{0.21}. \tag{18}$$

Indeed, each centered $q$ channel has variance rate $(d-1)/d^2$, and their covariance rate is $-1/d^2$. Hence $-q_1^\circ+W_i/d$ and $q_d^\circ-W_i/d$, with the circle denoting removal of the affine means, are independent bridges of variance rate $1/d$. Their sum has the original law of the unshifted contrast. Removing their separate time shifts by the endpoint coupling of §10 gives an unshifted Gaussian width in distribution with expected uniform error at most $O(n^{0.16}\ell^3)$ simultaneously over the blocks. For an already sampled channel, invert the endpoint regression of §10 to recover the two standard normals and reuse its residual bridge. The unshifted Gaussian widths have the original joint law given the data and the near blocks. Take expectations with that law before returning to the original Gaussian copies coupled to the words. By Appendix C their maximum together with the unchanged near-block candidates differs in expectation from the corresponding word maximum by $O(b^{1/4}\ell^2)$ up to negligible tails. That trimmed word maximum is at most $M$ on the ideal chamber. Reimposing the far-block tests has negligible cost. Dropping the good-data restriction on the nonnegative ideal maximum proves (18).

<!-- page -->

### 18. A fixed drop near a high maximum

Consider a far block with $|m_y-m_x|\le C_4\sqrt l$ and $w_*=h_1+h_2=d m_x$ between two fixed positive multiples of $\sqrt n$. Set $I=[r,l-r]$. Define $X$ on $[0,l]$ and $S$ on $I$ by

$$X(t)=m_x+p_1(t)-p_d(t)-q_1(t)+q_d(t),\qquad S(t)=S_i(t).$$

The process $X$ is an ordinary scalar bridge from $m_x$ to $m_y$ of variance rate $4/d$. Write $X^*=\max_I X$, and use integer slots $I_{\mathbb Z}=I\cap\mathbb Z$ for the maximum $S^*$. We show that for any fixed $C_5$ there are fixed $C_0,\rho_0>0$ such that with probability at least $\rho_0$ the first maximizing slot $\tau$ of $S$ satisfies

$$S(\tau)\ge m_x+C_5\sqrt l,\qquad S(\tau)-S(\tau')\le C_0\sqrt{w_*}
\quad(\tau'=\tau\pm w_*\ \text{in }I_{\mathbb Z}). \tag{19}$$

At least one such neighbor exists because $l-2r>2w_*$. All constants are uniform under the stated restrictions on the data.

**Oscillation near the ordinary maximum.** Divide $I$ into cells of length $w_*$ with a possibly shorter last cell. Enlarge each cell by $2w_*$ at either end to $[u,v]\subset[0,l]$. Let $U$ be the largest oscillation on $[u,v]$ of $X$ or any coordinate of the two Gaussian bridges $p,q$, divided by $\sqrt{w_*}$. For fixed $K\ge0$ and $z\ge1$,

$$\Pr\{\text{some cell has } U>z\text{ and contains }t\text{ with }X(t)\ge X^*-K\sqrt{w_*}\}
\le C_K e^{-c z^2}. \tag{F1}$$

For a fixed cell, $\Pr(U>z)\le Ce^{-cz^2}$ by Brownian reflection on an interval of length at most $5w_*$ and the linear correction representing a bridge. The deterministic variation there is $O(w_*\ell/\sqrt l)=o(\sqrt{w_*})$. Summing over all cells without the maximum constraint would lose the uniform constant. The exterior constraints supply exactly the weights needed to sum the bound.

<!-- page -->

### 18.1. Integrating the exterior constraints

For a cell put $a=(u-r)_+$ and $a'=(l-r-v)_+$. When $a>0$ define $Z=|X(u)-X(r)|/\sqrt a$, otherwise $Z=0$. Define $Z'$ analogously at the right. These variables have uniformly bounded moments of every fixed order by the scalar bridge law and $|m_y-m_x|=O(\sqrt l)$.

Condition on the vector paths throughout $[u,v]$ and their values at $r,l-r$. If the cell contains a qualifying point, the left exterior path over $[r,u]$, when present, must stay below $X(u)+D_0$ where $D_0=(K+U)\sqrt{w_*}$. The right path must stay below $X(v)+D_0$. Conditional on the observations these pieces are independent scalar bridges of variance rate $4/d$, by the bridge Markov property. Reflection bounds the left probability for $a>0$ by
$$
 \min\left(1,\frac{2D_0(D_0+Z\sqrt a)}{(4/d)a}\right)
 \le C\sqrt{\frac{w_*}{a\vee w_*}}\,(1+K+U+Z)^2 .
$$
The rightmost bound also holds for a missing piece. Apply the corresponding right bound, multiply and average with the indicator of $U>z$. Cauchy–Schwarz and the uniform moment bounds give a per-cell probability at most
$$
 C_K e^{-cz^2}\frac{w_*}{\sqrt{(a\vee w_*)(a'\vee w_*)}}.
$$
For cell $j$ among $N$ cells numbered from one, the fraction is at most $C/\sqrt{j(N+1-j)}$. These bounds sum to a constant times $C_K e^{-cz^2}$, proving (F1). The same proof works for an ordinary copy of $X$ with just its own oscillation.

Take a continuous maximizer of $X$ and round to a nearest slot of $I_{\mathbb Z}$. That slot and both its shifted arguments are in the enlarged cell of the maximizer. Thus $S^*\ge X^*-4\sqrt{w_*}\,U$ for that cell. Integrating (F1) with $K=0$ gives
$$
 \mathbb E S^*\ge\mathbb E X^*-C\sqrt{w_*} .
\tag{F2}
$$

<!-- page -->

### 19. Transfer to the shifted maximum

Put $Y=S+R_i$, $Y^*=\max_{I_{\mathbb Z}} Y$. By the coupling in §17 there is an ordinary bridge copy $\widehat X$ with $\mathbb E\max_{I_{\mathbb Z}}|Y-\widehat X|=o(\sqrt{w_*})$. In particular $\mathbb E Y^*\le\mathbb E X^*+o(\sqrt{w_*})$. The slot $\tau$ is chosen from $S$ alone, before the independent noise is added. Hence (F2) yields
$$
 0\le\mathbb E[Y^*-Y(\tau)]=\mathbb E Y^*-\mathbb E S^*
 \le C\sqrt{w_*} .
$$

There is a fixed $\rho>0$ such that $S^*\ge m_x+C_5\sqrt l$ with probability at least $\rho$. At the middle slot the mean of $S$ differs from $m_x$ by $O(\sqrt l)$ and the independent $p_1-p_d$ contrast alone supplies variance at least $cl$.

By Markov's inequality choose fixed $K$ so that $Y^*-Y(\tau)\le K\sqrt{w_*}$ except with probability $\rho/8$. Except with probability $o(1)$ the coupling error is at most $\sqrt{w_*}$ and the continuous maximum of $\widehat X$ on $I$ exceeds its slot maximum by at most $\sqrt{w_*}$. The latter follows by reflection on unit intervals and a union bound. Thus $\widehat X(\tau)$ is within $(K+3)\sqrt{w_*}$ of its continuous maximum on these events. By (F1) choose fixed $z$ so that, with additional failure probability at most $\rho/8$, its drops to either available neighbor are at most $z\sqrt{w_*}$.

Conditional on $S$, each $R_i(\tau')-R_i(\tau)$ is centered normal of variance $2w_*/d^2$. Choose fixed $z'$ so that both absolute differences are bounded by $z'\sqrt{w_*}$ except with probability $\rho/8$. Intersecting these events by a union bound proves (19) with $C_0=z+2+z'$ and $\rho_0=\rho/2$. No independence between $\widehat X$ and the chosen slot is required. The conclusion (19) concerns $S$ alone. In using it one conditions only on this event, without the auxiliary restrictions on $R_i$ or $\widehat X$ used to prove its probability.

**Two slots suffice.** Fix the original processes and data before adding any noise. The conditional gain in $V^+$ over $V$ is nonnegative by Jensen's inequality. If this block wins and (19) holds, compare the two slots $\tau,\tau'$. The two increments in $R_i$ come from consecutive intervals of length $w_*$. Their difference cancels the common linear correction of the bridge, so it is centered normal with variance $2w_*/d^2$. The conditional gain is at least

$$\sqrt{w_*}\,\mathbb E\left[\left(\frac{\sqrt 2}{d}Z-C_0\right)_+\right]\ge c n^{1/4},\qquad Z\sim N(0,1).$$

The expectation is strictly positive for every fixed $C_0$. The remaining task is to exhibit winners of this kind with mass bounded away from zero.

<!-- page -->

### 20. A block with room to win

Fix eligible ends $e$ and a partition. Consider any one of the order $n/b$ blocks whose start occurs between $q/3$ and $q/2$ in the middle. Let $s_1,s_2$ be the numbers of middle steps before and after this block. Both exceed $n/4$ for all large $n$. Choose a sufficiently small fixed $\epsilon>0$ depending on $d$. Allow the starting point $x$ to range over zero-sum integer points with

$$\epsilon\sqrt n\le m_x\le2\epsilon\sqrt n,\qquad
x_j-x_{j+1}\ge\epsilon\sqrt n/(2d)\quad(1\le j<d).$$

This region contains at least $c n^{(d-1)/2}$ points, since in the first $d-1$ coordinates its rescaling contains a fixed open box. Require all the counts of the chosen block to be within $C_1\sqrt l$ of $l/d$. This has unrestricted probability at least $1/2$ by choosing $C_1$ large. It fixes an endpoint $y$ close to $x$ with $|m_y-m_x|\le4C_1\sqrt l$. Put

$$L=m_x+\lceil K\sqrt b\rceil,\qquad K>10C_1+10.$$

Require that both outside portions of the middle stay in the strictly ordered region of width less than $L$, including half-steps. The heights $h,k$ of the original cuts are well inside this region because $W=o(\sqrt n)$. All successive gaps of $x,y$ are at least a fixed positive multiple of $\sqrt n$. In particular the chosen block is far.

With this choice of $L$, each product of sines $\psi_L(x),\psi_L(y)$ in Appendix A is bounded below by $c\sqrt{b/n}$. Only the factor corresponding to the first and last coordinates can be close to zero. That difference is at distance of order $\sqrt b$ from $L$. For the end heights $\psi_L(h)\ge c n^{-D/2}\Delta(h)$ and likewise for $k$, where $D=d(d-1)/2$.

By choosing $\epsilon$ small enough, $s_1/L^2$ and $s_2/L^2$ are uniformly large so the relative error in (A3) is at most $1/2$. Also both ratios are bounded above by constants depending on $\epsilon$, so the eigenvalue factors are bounded below by positive constants. Thus the weight of the two outside portions is at least

$$T_L^{s_1}(h,x)T_L^{s_2}(y,k)
\ge c n^{-(d-1)-D}\Delta(h)\Delta(k)\, b/n. \tag{20}$$

Summing over $x$ and the allowed block counts with their unrestricted probabilities gives at least

$$c\,T_\infty^q(h,k)\, b/n,$$

by (W1), since $p=2D+d-1$. Requiring ordinary chamber order in the chosen block as well costs only a negligible error, by its large starting gaps and concentration. This calculation therefore holds under the ideal measure with the conditional factor $c b/n$ for each eligible $e$.

<!-- page -->

### 21. Counting the opportunities

Sum over the indicated blocks, average over the random offset and sum over the ends with weights $\alpha_e$. The mass of $\nu$ tends to one by (R). The sum of the masses of the opportunities in §20 is consequently bounded below by a positive constant. We may impose good data in all of them, since counting a bad path up to $O(n^{0.2})$ times costs $o(1)$ by (5). We may also pass to $\lambda$, dropping the negligible far-block failures. These opportunities are allowed to overlap. Their high-maximum refinements below are disjoint.

For every outside block the candidate $S_j$ on its trimmed set is at most $L+O_d(B)$ on these opportunities, except for negligible mass. Indeed near blocks use the unshifted widths themselves, and the far-block shifts change the width by at most $O_d(B)$ by concentration and the coupling. Since $B=o(\sqrt b)$, every outside candidate is at most $m_x+(K+2)\sqrt b$ for large $n$. More explicitly, keep the good data and the restrictions on $x$ and the counts in the chosen block, the two outside width restrictions and the bounds just obtained on all outside candidates. This is the event to which we apply (19). There is no test on the shuffles or Gaussian bridges inside the chosen block under $\lambda$. The concentration estimates above bound the mass discarded in reaching this event and are not imposed as extra conditions.

In the chosen block $w_*=d m_x$ lies between fixed positive multiples of $\sqrt n$ and $|m_y-m_x|\le4C_1\sqrt l$. Apply (19) with $C_5=K+3$. The chosen block exceeds $m_x+(K+2)\sqrt b$ and its maximizer has a drop bounded by $C_0\sqrt{w_*}$ with conditional probability bounded below by a fixed positive number. This is uniform given the data and outside processes, since the block is far.

The refined events are disjoint within each partition. Each makes its own block strictly larger than all the others. Thus (19) holds at a winning slot on a set of $\lambda$ mass bounded away from zero. The estimate of §19 gives

$$\int (V^+-V)\,d\lambda\ge c n^{1/4}.$$

By (15) and (17), $\mathbb E_{\mathbb P}(J_n/d)\le\int V\,d\lambda+O(n^{0.23})$. By (18), $\int V^+\,d\lambda\le\int M\,d\nu+n^{0.21}$. Subtracting proves (G), since $0.23<1/4$.

<!-- page -->

### 22. From the mean to a distributional lower bound

Let $\epsilon_n$ denote the integer supremum in (1). Both $dM$ under $\nu$ and $J_n$ under $\mathbb P$ are nonnegative integers. Summing their tails gives

$$d\int M\,d\nu-\mathbb E_{\mathbb P}J_n=\sum_{m\ge0}\big(\nu(dM>m)-\mathbb P(J_n>m)\big).$$

This identity also holds for a finite measure of mass different from one. The sum beyond $\lfloor\sqrt n\,\ell\rfloor$ is bounded above by the negligible tail sum for $dM$ by §12. At each positive integer up to that cutoff, (R) and (T) give

$$\nu(dM>m)-\mathbb P(J_n>m)
=\mathbb P(J_n\le m)-G_d(m/\sqrt{2dn})+O(n^{-0.2505+o(1)}).$$

This includes the total-mass correction $\nu(\Omega)-1=O(n^{-0.27})$. Summed over the cutoff range, these errors are $o(n^{1/4})$. For a large fixed $K$ the contribution of (V) from $K\sqrt n$ to the cutoff is at most

$$C n^{1/4}K^{-p-3/2}+o(n^{1/4}),$$

by summing the decreasing power. Choose $K$ to make this less than half the lower bound in (G) after multiplication by $d$. The first $K\sqrt n$ positive thresholds contribute at most $K\sqrt n \epsilon_n$, with rounding and threshold zero costing $O(1)$. Therefore $\epsilon_n\ge c_d n^{-1/4}$, proving (1).

In fact those first thresholds contribute at least a positive multiple of $n^{1/4}$ to the signed sum. At one such integer the true distribution function exceeds its limit approximation by at least $c_d n^{-1/4}$. This does not determine the sign at every threshold. $\square$

**Dependencies.** The upper bound needs (T) and the cost (U) of changing a threshold test. The lower bound needs (G) and the integrability of (V). Neither bound uses a numerical fit. Appendix A supplies the chamber estimates for §§4–8 and §20, Appendix B the boundary estimate in §14, and Appendix C the block coupling for §§7–17.

<!-- page -->

### Appendix A. Fourier estimates for the chamber kernels

For integer $L>d$, or $L=\infty$, let $T_L$ act on integer points of $\mathcal A_L$ of a fixed coordinate sum. Its entry from $x$ to $y$ is $d^{-2}$ times the number of choices $(a,b)$ with $y=x+e_a-e_b$ and $x+e_a\in\mathcal A_L$. The same notation is used on each sum layer. Reversing the half-steps shows symmetry. Write

$$\Delta(x)=\prod_{i<j}(x_i-x_j),\qquad \psi_L(x)=\prod_{i<j}\sin\bigl(\pi(x_i-x_j)/L\bigr).$$

**Reflection and Fourier formula.** For finite $L$ put $\theta_j=2\pi k_j/L$, with $k_d=0$ and $k_1,\ldots,k_s$ independently ranging over $0,\ldots,L-1$. Define

$$F_\theta(x)=\det(e^{\mathrm i\theta_a x_b})_{a,b=1}^d,\qquad \lambda(\theta)=\left|d^{-1}\sum_{j=1}^d e^{\mathrm i\theta_j}\right|^2.$$

For same-sum points in the region and integer $q\ge0$,

$$T_L^q(x,y)=\frac{1}{d!L^s}\sum_k\lambda(\theta)^q\overline{F_\theta(x)} F_\theta(y). \tag{A1}$$

For $L=\infty$ replace $L^{-s}\sum_k$ by $(2\pi)^{-s}\int_{[-\pi,\pi]^s}d\theta$, still with $\theta_d=0$.

Here is a derivation, including the convention for the intermediate step. For finite $L$ reduce a layer modulo $L$ in each coordinate. Residue vectors on the layer have prescribed sum modulo $L$. Each orbit of vectors with distinct residues under coordinate permutations has exactly one lift in the region with the given sum. Indeed one uses the representatives in $[0,L)$, subtracts $L$ from the appropriate number of largest representatives to adjust the sum, and sorts in decreasing order. A common translation by a multiple of $L$ allows any integer sum congruent to the residue sum modulo $L$ in this rule. The spread condition forces precisely this choice. For $L=\infty$ simply sort.

Extend a function by alternating signs under permutations, with value zero at collisions. In the finite case use the residue vectors. One unit half-step from the region cannot cross a wall without hitting it. If the intermediate point is on a wall, the sum over second steps vanishes by swapping the two coincident coordinates, modulo $L$ when finite. Thus the unrestricted two-step averaging on alternating functions implements exactly $T_L$. This also proves the statement for powers.

The unrestricted increment has Fourier multiplier $\lambda(\theta)$ in the first $s$ coordinates. Alternating the endpoint in Fourier inversion supplies one determinant. Averaging over permutations of frequencies supplies the other and the factor $1/d!$. A common frequency shift to restore $\theta_d=0$ cancels between the two endpoints since their sums agree. It permutes the frequency classes in the finite case and preserves normalized torus measure in the infinite case. This proves (A1), in the spirit of the reflection formulas in [3,4].

<!-- page -->

### A.2. Uniform relative error at large times

For finite $L$ let $\lambda_L=(\sin(\pi d/L)/(d\sin(\pi/L)))^2$. The function $\psi_L$ is positive on $\mathcal A_L$ and is an eigenvector for $\lambda_L$. Indeed the determinant for frequencies $0,1,\ldots,d-1$ in units of $2\pi/L$ is the Vandermonde determinant in $e^{2\pi\mathrm i x_j/L}$. It equals $2^D\psi_L(x)$ times a phase depending only on the layer, $L$ and $d$. Unrestricted averaging and the alternating extension give the claim. Thus the Euclidean operator norm is $\lambda_L$ by positivity and symmetry. Also,

$$\log\lambda_L=-\pi^2(d^2-1)/(3L^2)+O(L^{-4}). \tag{A2}$$

**Kernel estimate.** For all large $L$, uniformly in the layer and in all its interior points, if $q\ge L^2$ then

$$T_L^q(x,y)=\frac{4^D}{L^s}\psi_L(x)\psi_L(y)\lambda_L^q\bigl(1+O(e^{-c q/L^2})\bigr). \tag{A3}$$

To prove it, coincident frequencies give zero determinant. The consecutive sets of $d$ distinct residues on the circle give exactly $d!$ classes of ordered tuples modulo common translation, since a proper consecutive set has no nontrivial translation symmetry. These yield the term displayed in (A3).

For all other distinct frequency classes, lift the $k_j$ to $[-L/2,L/2)$ with $k_d=0$, and write $U=\max_j|k_j|$. We have

$$1-\lambda(\theta)=\frac{4}{d^2}\sum_{i<j}\sin^2(\pi(k_i-k_j)/L)\ge\frac{16U^2}{d^2L^2}.$$

The last inequality uses the pair containing $0$ and an extreme lift. By (A2), for large $U$ this gives $\lambda(\theta)/\lambda_L\le e^{-cU^2/L^2}$. The same holds after reducing $c$ for the finitely many smaller $U$. In fact the leading deficit is proportional to $\sum_{i<j}(k_i-k_j)^2$, strictly minimized by consecutive integers since the sorted gaps are at least one.

For a relative estimate even near the walls, put $z_j=e^{2\pi\mathrm i x_j/L}$. Translate all frequency lifts by $U$, giving exponents $f_i$ between $0$ and $2U$ without changing the determinant's modulus. Divide the determinant of $z_j^{f_i}$ by its Vandermonde using successive Newton divided differences in the columns. The order-$(j-1)$ divided difference of $z^f$ at $z_1,\ldots,z_j$ is zero for $f<j-1$. Otherwise it is the sum of all monomials of degree $f-j+1$ in these variables, by the divided difference recursion. Its modulus is at most $\binom{f}{j-1}$. Hence $|F_\theta(x)|\le C_d(1+U)^D 2^D\psi_L(x)$.

There are at most $(2U+1)^s$ choices for a given $U$. Summing $C_d(1+U)^{2D+s}e^{-cU^2q/L^2}$ over $U\ge1$ proves (A3), with a possibly smaller $c$.

<!-- page -->

### A.3. Two determinant bounds

**Uniform control of Fourier determinants.** In (A1) take each free frequency in $[-\pi,\pi)$, with $\theta_d=0$. Write $F_\theta(x)=\det(e^{\mathrm i\theta_a x_b})$. We claim

$$|F_\theta(x)/\Delta(x)|\le C|\theta|^D,\quad |\nabla_x(F_\theta(x)/\Delta(x))|\le C|\theta|^{D+1}.$$

To see this, form the columns of successive divided differences at $x_1,\ldots,x_j$ for $1\le j\le d$. The determinant changes by the reciprocal Vandermonde up to sign. The order-$(j-1)$ divided difference of $e^{\mathrm i\theta_a t}$ is the integral of its $(j-1)$st derivative evaluated at convex combinations of the nodes, over the standard simplex of volume $1/(j-1)!$. This identity follows by induction. Integrating first along the line transferring weight from the first node to the last gives the difference of the two preceding simplex integrals divided by $x_j-x_1$. Differentiating in a node adds a factor of modulus at most $|\theta_a|$. The claims follow by expanding the determinant.

**Expansion at the origin.** In (A1), set $\bar\theta=(\sum_j\theta_j)/d$ and $V(\theta)=\sum_j(\theta_j-\bar\theta)^2$. With $\theta_d=0$, $V$ is positive definite in the free variables. The unique maximum of $\lambda$ on this torus is at zero,

$$\log\lambda(\theta)=-V(\theta)/d+O(|\theta|^4),\qquad \lambda(\theta)\le e^{-c|\theta|^2}.$$

Subtract the common coordinate mean from $x,y$. The phases cancel in (A1). For the centered vectors the determinant expansion at $|\theta|\le 1/W$ is

$$F_\theta(x)=\Delta(\theta)\Delta(x)\left(\mathrm i^D/S+O(W^2|\theta|^2)\right).$$

Indeed the determinant is alternating and analytic in each tuple, so its quotient by both Vandermondes extends analytically through equal coordinates by successive division by the linear factors. Expand with the bounded vector $x/W$ and argument $W\theta$. The first distinct powers $0,1,\ldots,d-1$ give the constant shown. The next degree vanishes since its coefficient in the centered coordinates is symmetric and homogeneous of degree one. The quadratic remainder is uniform by compactness. Centering does not change $\Delta$.

In particular the product of the two determinants, with the first conjugated, divided by both Vandermondes is $\Delta(\theta)^2/S^2+O(W^2|\theta|^{2D+2})$ on the entire frequency cube. Outside the expansion range the divided-difference estimate suffices. Here $W$ is any common bound for the moduli of the coordinates before centering.

<!-- page -->

### A.4. Diffusive times and the infinite chamber

By Appendix A.3, $\lambda(\theta)\le e^{-c|\theta|^2}$. In (A1) the integral or the normalized grid sum of $|\theta|^{2D+a}\lambda(\theta)^q$ is at most $C_a n^{-(p+a)/2}$ for $a\ge0$. For the grid this follows by scaling by $\sqrt n$ and summing a Gaussian on the resulting lattice, with its cell volume. The origin contributes zero since $D>0$. If the scaled mesh exceeds one, the exponential decay absorbs its powers.

It follows that after dividing the kernel by $\Delta(x)\Delta(y)$ its absolute size is $O(n^{-p/2})$ and its first derivatives in the two endpoints are $O(n^{-(p+1)/2})$, differentiating the Fourier expression on real endpoints before restricting it to lattice points. Along either shift segment each Vandermonde changes relatively by $O(B/w)$. With (W1) this proves (W3).

The same estimates in the integral with unrestricted time $v\ge1$ give $T_\infty^v(x,y)\le C v^{-p/2}\Delta(x)\Delta(y)$ for all ordered endpoints on one layer, as used in §8.

Replacing $\lambda^q$ by $\exp(-qV(\theta)/d)$, where $V(\theta)=\sum_j(\theta_j-\bar\theta)^2$ and $\bar\theta$ is the mean, costs at most $Cq|\theta|^4 e^{-cn|\theta|^2}$ pointwise. This bound follows near zero by Taylor expansion and away from zero by decreasing $c$. Extending the leading Gaussian sum or integral to the whole space introduces an exponentially small error. The total error after division by both Vandermondes is $O(n^{-p/2} W^2/n)$.

The integral after rescaling by $\sqrt q$ gives (W1). Its constant before division by $S^2$ is

$$\frac{1}{d!(2\pi)^s}\int_{\mathbb R^s} e^{-V(u)/d}\Delta(u)^2\,du=A_d,\qquad u_d=0.$$

For the evaluation, adding a common variable to all coordinates and integrating it multiplies the integral by $\sqrt\pi$ and gives the full $d$-variable integral with weight $\prod e^{-u_j^2/d}$. Expand the two Vandermondes in monic orthogonal polynomials. The integral is $d!$ times the product of the squared norms $\sqrt{\pi d}(d/2)^j j!$ for $0\le j<d$. These norms follow by integrating the monic Rodrigues formula $(-d/2)^j e^{x^2/d}(d/dx)^j e^{-x^2/d}$ by parts. Simplification yields $A_d$.

<!-- page -->

### A.5. Finite width and the number of canonical pairs

On the extended Gaussian grid of Appendix A.4, put $\theta=2\pi k/L$ with $(k_1,\ldots,k_s)\in\mathbb Z^s$ and $k_d=0$. Subtract the mean of the $d$ entries of $k$, then sort in decreasing order. Repeated entries give zero. Each $\mu\in\mathcal M$ arises in exactly $d!$ ordered ways, since one subtracts the last entry after an arbitrary ordering of $\mu$. Thus the finite kernel divided by its two Vandermondes equals

$$\frac{(2\pi)^{2D}}{S^2 L^p}\sum_{\mu\in\mathcal M}\Delta(\mu)^2 e^{-4\pi^2 q|\mu|^2/(dL^2)}+O(n^{-p/2}W^2/n).$$

Divide by (W1). The leading ratio is $F(q/(d^2 L^2))$, proving (W2). In particular (W1) gives a lower bound $c n^{-p/2}$ on the denominator, since both Vandermondes are positive integers.

**Reference count.** The Robinson-Schensted correspondence gives the number $a_j$ of allowed permutations of length $j$ as the sum of squares of the numbers of standard tableaux over shapes of size $j$ with at most $d$ rows [5]. Adding the staircase $\delta$ to the row sizes identifies these pairs of tableaux with strict-chamber paths starting at $\delta$, taking $j$ positive unit steps and $j$ negative unit steps, and ending at $\delta$. The positive and negative averages commute on the alternating extension of Appendix A, since both are sums of translations and both preserve alternation. They may therefore be interleaved. Since $\Delta(\delta)=S$, the fixed-endpoint case of (W1) gives

$$Z_j=T_\infty^j(\delta,\delta)=A_d j^{-p/2}(1+O(j^{-1})). \tag{A4}$$

This recovers the normalization in Regev's formula [5, Theorem 7].

Here the Robinson–Schensted correspondence is applied to the complemented permutation. The longest decreasing subsequence bounds the number of rows. In particular (A4) supplies the polynomial conditioning cost used in §3.

<!-- page -->

### Appendix B. Approach to the upper wall

We prove the estimate (B) used in §14. For an integer $\Lambda$ write $T_\Lambda$ for the strict chamber kernel of §4 with width strictly below $\Lambda$, checking both half-steps. Let $x,z$ be points on the same sum layer in that region, with $\max_j|x_j|=o(\Lambda)$. Write $a=\Lambda-(z_1-z_d)$. For $1\le a\le\Lambda/4$, uniformly in integer $t\ge0$,

$$T_\Lambda^t(x,z)\le C\Delta(x)\Lambda^{-(s+D)}\frac a\Lambda e^{-ct/\Lambda^2}. \tag{B1}$$

Here $\Delta(x)=\prod_{i<j}(x_i-x_j)$. All estimates apply for large $\Lambda$ under the small-endpoint condition above.

For $t\ge\Lambda^2$ this follows from (A2)–(A3). Use $\psi_\Lambda(x)\le C\Delta(x)\Lambda^{-D}$ and the first-last sine factor $\psi_\Lambda(z)\le\pi a/\Lambda$.

For shorter times the kernel vanishes unless $t\ge c_0\Lambda$, by the maximum two-unit change in width per step. Split the time into two nearly equal parts $t_1,t_2$. For the first part we use

$$T_\infty^{t_1}(x,v)\le C\Delta(x)t^{-(s+D)/2}.$$

If $v_1-v_d\ge\Lambda/2$ and $v$ lies in the bounded region, the right side gains a factor $C e^{-c\Lambda^2/t}$.

The version of (A1) with only the starting point alternated, before symmetrizing frequencies, gives the integral over the $s$-torus of

$$e^{\mathrm i\theta\cdot v}\det(e^{-\mathrm i\theta_j x_k})\lambda(\theta)^{t_1},\qquad
\lambda(\theta)=d^{-2}\sum_{a,b}e^{\mathrm i(\theta_a-\theta_b)},\quad\theta_d=0,$$

with normalized measure. For real frequencies the divided differences of Appendix A.3 bound the determinant by $C\Delta(x)|\theta|^D$. The Gaussian bound on $\lambda$ gives the first estimate.

<!-- page -->

### B.2. Short times and the reflection estimate

For the gain, translate the contour by $\mathrm i\eta$ in the first $s$ coordinates, where $\eta=\epsilon(v_1,\ldots,v_s)/t$ and $\epsilon$ is sufficiently small and positive. Periodicity and analyticity justify the translation. The sum of the coordinates of $v$ equals that of $x$, hence is $o(\Lambda)$. With spread in $[\Lambda/2,\Lambda]$, the norm of its first $s$ coordinates is between two positive multiples of $\Lambda$. Thus $|\eta|$ is bounded and may be taken small.

Uniformly on the original frequency cube,

$$|\lambda(\theta+\mathrm i\eta)|\le\exp(C|\eta|^2-c|\theta|^2).$$

Indeed $\lambda(\mathrm i\eta)\le\exp(C|\eta|^2)$ since the step is bounded and centered. After division by this real number the function is a characteristic function of a tilted step, with mass uniformly bounded below at zero and each of the $s$ unit vectors. Squaring the modulus and comparing those terms gives the Gaussian bound. The divided-difference estimate for the complex determinant is at most

$$C\Delta(x)(|\theta|+|\eta|)^D\exp(C|\eta|\max_j|x_j|).$$

This follows from the same simplex integrals as in Appendix A.3. The endpoint exponential contributes $\exp(-\epsilon\sum_{j\le s}v_j^2/t)$. Choosing $\epsilon$ small and then using $\max_j|x_j|=o(\Lambda)$ leaves exponential decay in $\Lambda^2/t$. The factor $(1+\Lambda/\sqrt t)^D$ from Gaussian integration is absorbed by reducing the decay constant. This proves the first-part estimates.

For the second part reverse the walk from $z$ and keep only the upper wall. The distance to that wall changes at each of the $2t_2$ half-steps by $+1,-1,0$ with respective probabilities $1/d,1/d,1-2/d$. These independent steps are killed on reaching zero. If $p_j(u)$ is the unrestricted probability of displacement $u$ in $j$ half-steps, reflection gives transition probability $p_j(v-a)-p_j(v+a)$ to positive height $v$.

Summing over positive heights telescopes to at most $C a/\sqrt t$. For terminal height at least $\Lambda/2$, the same sum is at most $C(a/\sqrt t)e^{-c\Lambda^2/t}$, since at most $2a$ terms remain at distances at least $\Lambda/4$. The local bound $p_j(u)\le C j^{-1/2}e^{-cu^2/j}$ follows by splitting the steps in halves. One half must have displacement of modulus at least $|u|/2$, and the other has maximum atom $O(j^{-1/2})$ by conditioning on its number of nonzero steps.

For intermediate width at least $\Lambda/2$ use the first-part exponential gain, and for smaller width use the second-part gain. Summing the two-step convolution bounds the kernel by

$$C\Delta(x)t^{-(s+D)/2}\frac a{\sqrt t}e^{-c\Lambda^2/t}.$$

For $t\le\Lambda^2$ this implies (B). The calculation includes the case $d=2$ where the one-dimensional walk has parity restrictions.

<!-- page -->

### Appendix C. Coupling the letters with a bridge

Here $b$ denotes the length of a single word, denoted by $l$ in §9. Fix $d$, $C$ and $\gamma>0$. Let $n^\gamma\le b\le n$, $\ell=\log n$, and let nonnegative integers $m_1,\ldots,m_d$ satisfy
$$
\sum_a m_a=b,\qquad |m_a-b/d|\le C\sqrt b\,\ell.
$$
In a uniformly shuffled word with these multiplicities let $N_a(x)$ count letters $a$ in the first $x$ positions, with linear interpolation.

**Lemma.** One can couple the word to a centered continuous Gaussian bridge $G$ on $[0,1]$ with
$$
\mathbb E[G_a(u)G_c(v)]=(\min(u,v)-uv)
  \left(\frac{\mathbf 1_{\{a=c\}}}{d}-\frac1{d^2}\right)
$$
so that, except with probability at most $K e^{-c\ell^2}$,
$$
\max_a\sup_{0\le u\le1}
 |N_a(bu)-m_a u-\sqrt b\,G_a(u)|\le K b^{1/4}\ell^2.
\tag{M}
$$
The constants are uniform in the multiplicities and depend only on $C,d,\gamma$. Thus for $b\asymp n^{1-\beta}$ with $0<\beta<1$ the error is $o(n^{1/4-\delta})$ for every $\delta<\beta/4$. The estimate applies conditionally on prescribed multiplicities. For conditionally independent words use independent copies of the construction.

**Dependence.** The bridge and the word are generally dependent. The bridge law is the same for every allowed count vector. If the counts are random and the word is conditionally uniform given them, the constructed bridge is independent of the counts. Two conditionally independent words may share their counts and still have independent bridges. Additional conditioning on the words can change the bridge laws.

<!-- page -->

### C.2. Exponential spacings and a Brownian clock

We first couple independent mean-one exponentials to standard Brownian motion $W$. Write $\xi$ for an exponential minus one. Let $\mu_-$ be the law of $-\xi$ restricted to $\xi<0$ and $\mu_+$ that of $\xi$ restricted to $\xi>0$, both unnormalized. Their first moments are the same number $m_*>0$. Independently of $W$, draw positive $(r,s)$ with probability measure
$$
\frac{r+s}{m_*}\,\mu_-(dr)\mu_+(ds).
$$
Stop $W$ on exiting $(-r,s)$. The endpoint is $-r$ with probability $s/(r+s)$ and $s$ otherwise, so its unconditional law is that of $\xi$. The mean exit time is one after averaging, since $\mathbb E\xi^2=1$. Both assertions follow by stopping $W(t)$ and $W(t)^2-t$ first at the exit or a deterministic cutoff, then letting the cutoff grow. For fixed endpoints the stopped position is bounded.

For the exit time $\rho$ and $z\ge1$,
$$
\Pr(\rho>z)\le K e^{-c z^{1/3}}.
$$
Indeed $r+s>z^{1/3}$ has this bound from the mixing measure. Otherwise each interval of time $z^{2/3}$ has a fixed positive chance of forcing an exit by an absolute increment exceeding $z^{1/3}$. Repeat the construction from each exit with fresh endpoints. By the strong Markov property the successive durations $\rho_i$ are independent copies of $\rho$. With $T_k=\sum_{i\le k}\rho_i$, the variables $E_i=1+W(T_i)-W(T_{i-1})$ are independent mean-one exponentials.

Put $s_b=\sqrt b\,\ell$ and $R=b^{1/4}\ell^2$. Except with probability $K e^{-c\ell^2}$ we have simultaneously
$$
\max_{k\le b+1}|T_k-k|\le s_b,\quad
\sup_{t\le 2b}|W(t)|\le s_b,\quad
\sup_{{0\le v,t\le2b,\ |t-v|\le s_b\ell}}|W(t)-W(v)|\le R .
\tag{C1}
$$
For the clocks truncate each duration at $\ell^6$. The probability of any truncation and the total change in means are at most $K e^{-c\ell^2}$ by the tail bound. The truncated variances are bounded. Bernstein's inequality and a union bound give the first estimate since $s_b^2/(b+\ell^6s_b)\asymp\ell^2$. For the other two estimates apply Brownian reflection and the Gaussian tail bound. For the modulus cover the time axis by intervals of length $2s_b\ell$ starting at multiples of $s_b\ell$, and bound the deviation from each left endpoint by $R/2$. Here $R^2/(s_b\ell)=\ell^2$.

<!-- page -->

### C.3. Sorting and merging the letters

Use independent copies of this construction for each letter. For one letter write $m=m_a$, $S_k=\sum_{i=1}^k E_i$, $S_0=0$, and $U_k=S_k/S_{m+1}$. The $m$ interior values are the ordered sample of $m$ independent uniform labels on $[0,1]$. Indeed the change of variables from the exponentials to the total $z$ and the ordered fractions gives density $e^{-z}z^m$ on their product domain, constant in the fractions. Merging all the labels in increasing order and recording their letters therefore gives the required uniform word.

On (C1), $S_k=k+W(k)+O(R)$ uniformly for $k\le m+1$. In particular $S_{m+1}=m+W(m)+O(R)$. As $m\asymp b$, division gives, for $0\le k\le m$,
$$
mU_k=k+D(k/m)+O(R),\qquad D(t)=W(mt)-tW(m).
$$
The quadratic error is $O(s_b^2/m)=O(\ell^2)$. At the sentinel $U_{m+1}=1$ the same formula holds with $k$ on the right replaced by $m$.

Let $C_a(t)$ count this letter's labels at most $t$. If $k=C_a(t)$ then $U_k\le t\le U_{k+1}$, whence $|k-mt|=O(s_b)$. In both bounding formulas we may replace the argument of $D$ by $t$ at cost $O(R)$ by (C1). In fact any argument change of $O(s_b/b)$ costs $O(R)$, since the Brownian time change is $O(s_b)$ and the linear correction is $O(\ell^2)$. Thus, writing $B_a=-D/\sqrt m$ for the independent standard Brownian bridges,
$$
C_a(t)=m_a t+\sqrt{m_a}\, B_a(t)+O(R)
$$
uniformly for $0\le t\le1$.

For $u=j/b$ take $t_j$ to be the $j$th merged label, and $t_0=0$. Almost surely there are no ties. Summing the counts gives $j=\sum_c C_c(t_j)$ and hence $|t_j-u|=O(s_b/b)$. Subtract $m_a/b$ times this sum from $C_a(t_j)$ and apply the same modulus estimate to obtain
$$
N_a(j)-m_a u
=\sqrt{m_a}\, B_a(u)-\frac{m_a}{b}\sum_c\sqrt{m_c}\,B_c(u)+O(R).
$$
Replacing $\sqrt{m_c}$ by $\sqrt{b/d}$ and $m_a/b$ by $1/d$ costs only $O(\ell^2)$, because $\sup|B_c|=O(\ell)$ and the multiplicities satisfy the stated bounds. Define
$$
G_a(u)=d^{-1/2}\left(B_a(u)-d^{-1}\sum_c B_c(u)\right).
$$
Independence gives the claimed covariance. The modulus bound also applies between successive grid points, proving (M) for the interpolated counts. $\square$

<!-- page -->

### Verification and references

The argument uses exact counts to test identities at small sizes. The asymptotic estimates rest on the proof above. The following three scripts use only the Python standard library. Run them from the directory containing this paper with assertions enabled.

`python -I -B verify_window.py`

This checks the two-sided exposure identity by exact enumeration in 36 cases, including exits, and compares finite chamber-bridge probabilities with the series in §4 for $d=2,3,4$ at lengths $16,64,144$.

`python -I -B verify_quarter.py`

This checks (3) against independent longest-subsequence labels on 79,786 matched pairs. It tests 11,835 covariance entries for the two restored channels and 414 variances for adjacent intervals. The exponents of §2 are checked by rational arithmetic.

`python -I -B verify_wall.py`

This checks 1,175 half-step counts by alternating the start and 20,736 reflected upper-wall counts together with their telescoping tails, including the parity restriction at $d=2$.

**References**

[1] Scott Schubr. [Permutations with bounded jumps and no long increasing subsequence](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22). Luminary Research Archive, LO-2026-0648, edition 4, 25 December 2026. [Archive DOI](https://doi.org/10.5281/zenodo.25646726). See Lemma 2.1, Theorem 1.5, Corollary 1.6 and Question 3 in §10.

[2] Christopher Hoffman, Douglas Rizzolo and Erik Slivken. [Scaling limits of permutations avoiding long decreasing sequences](https://arxiv.org/abs/1911.04982). Version 4, 2026.

[3] David J. Grabiner. [Random walk in an alcove of an affine Weyl group, and non-colliding random walks on an interval](https://arxiv.org/abs/math/0011218). Journal of Combinatorial Theory A 97 (2002), 285–306.

[4] Ira Gessel, Jonathan Weinstein and Herbert S. Wilf. [Lattice walks in ℤᵈ and permutations with no long ascending subsequences](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r2/pdf). Electronic Journal of Combinatorics 5 (1998), R2.

[5] Richard P. Stanley. [Increasing and decreasing subsequences of permutations and their variants](https://arxiv.org/abs/math/0512035). See Theorem 7 and equation (20) for Regev's asymptotic and the tableau count.

**Review status.** This AI-assisted research draft has not been externally refereed or formally verified. No claim of publication priority is made.
