# Bounded jumps beyond the critical window

## A sharp counting formula for permutations with no long increasing subsequence

Research note · 29 December 2026 · AI-generated draft for review

**Abstract.** Arrange the numbers from $1$ to $n$ so that no $d+1$ of them occur in increasing order. What fraction of these arrangements have all neighbouring values at distance at most $m$? We derive a uniform estimate when $n/m^2$ is large. It gives the exponential rate and the leading multiplier proposed in Conjectures 1 and 2 of Schubr [1, §10]. The proof cuts a pair of words at two times chosen from the words themselves. At these cuts the coordinates of a walk are well separated. This makes it possible to change the middle without losing the unique encoding of a permutation. A shorter instance, where the jump bound costs almost nothing, determines the contribution of both ends.

### 1. Result

Fix an integer $d\ge 2$. Let $a_n$ count permutations of $1,\ldots,n$ whose longest increasing subsequence has length at most $d$. Write $a_n(m)$ for the number also satisfying $|\pi_{i+1}-\pi_i|\le m$ for all $1\le i<n$. Throughout, $n,m$ are positive integers and all constants may depend on $d$. Put

$$v=n/m^2,\quad r=d-1,\quad D=d(d-1)/2,\quad p=2D+r=d^2-1,$$

$$S=\prod_{j=1}^{d-1}j!,\quad \gamma=\pi^2d^2(d^2-1)/3,\quad K=(2\pi)^{2D+r/2}(2d)^{p/2}S/\sqrt d.$$

**Theorem.** There exist $c>0$ and $v_0>0$ such that, uniformly for all sufficiently large $m$ and $v\ge v_0$,

$$\log\frac{a_n(m)}{a_n}=-\gamma v+\frac p2\log v+\log K+O\bigl(e^{-cv}+m^{-1/4}+v\sqrt{(\log m)/m}\bigr). \tag{1}$$

Consequently, if $m\to\infty$ and $v\to\infty$, then $\log(a_n(m)/a_n)\sim-\gamma v$. If also $v\sqrt{(\log m)/m}\to0$, then

$$\frac{a_n(m)}{a_n}\sim K v^{p/2}e^{-\gamma v}. \tag{2}$$

Divide (1) by $v$ for the first conclusion. For the second, the additive error tends to zero before exponentiation. These are the two conjectures for $d\ge3$. At $d=3$ the multiplier is $2592(2\pi)^7/\sqrt3$, the power is $4$, and the rate is $24\pi^2$. At $d=2$ the result recovers the known multiplier $32\pi^{5/2}$ and rate $4\pi^2$.

**Context.** Nadler [2] posed the motivating questions for $d=2$. Schubr [1,3] obtained the fixed-window law, the $d=2$ equivalent and a general logarithmic estimate covering $n/m^4\to\infty$. We use the colour encoding of Hoffman, Rizzolo and Slivken [4] and the comparison with walks in a bounded region from [1]. We choose the cut times, prove that the resulting pieces join uniquely and determine the contribution of the ends. We give the estimates needed for these steps below. No limit theorem for conditioned permutations is required.

<!-- page -->

### 2. Two words determine a permutation

Complement all values by replacing $x$ by $n+1-x$. This preserves jumps and changes the forbidden pattern to a decreasing subsequence of length $d+1$. Write $\sigma$ for the complemented permutation. Colour the entry at $i$ by the length $P_i$ of a longest decreasing subsequence ending there. Set $Q_{\sigma_i}=P_i$. We call $(P,Q)$ the canonical pair.

The entries of each colour increase. More generally, two words on $\{1,\ldots,d\}$ with matching letter counts determine a permutation by matching the $k$th occurrence of each letter in $P$ to its $k$th occurrence in $Q$. This permutation has no decreasing subsequence of length $d+1$. Its assigned colours are canonical precisely when both of the following hold.

- For every inversion $i<j$ with $\sigma_i>\sigma_j$, one has $P_i<P_j$.
- Every $j$ of colour $a>1$ has a witness $i<j$ with $P_i=a-1$ and $\sigma_i>\sigma_j$.

Indeed, the first condition bounds the length ending at $j$ by $P_j$, and iterating the second attains that length. Necessity follows by extending a decreasing subsequence and taking the penultimate entry in a longest one.

Let $e_a$ be the $a$th unit vector, and define

$$H_i=\sum_{j=1}^i(e_{P_j}-e_{Q_j}),\qquad D_i=\sigma_i-i.$$

A pair has matching counts exactly when $H_n=0$. For $a=P_i$, counting occurrences of $a$ in $Q$ gives the exact identity

$$H_i^a=\#\{j\le\sigma_i:Q_j=a\}-\#\{j\le i:Q_j=a\}. \tag{3}$$

Thus the interval between $i$ and $\sigma_i$, open at its smaller end and closed at its larger end, contains $|H_i^a|$ copies of $a$.

**Displacement bound [1, Lemma 2.1].** If every jump is at most $m$, then $|D_i|\le M=(d-1)m$. For $D_i>0$, at least $D_i$ smaller entries follow $\sigma_i$, and their minimum is at most $\sigma_i-D_i$. From $i$ onward each new record minimum drops by at most $m$, because its immediately preceding entry is at least the old record. These records form a decreasing subsequence of length at most $d$. For $D_i<0$ apply the same argument to the reversed and complemented permutation.

**Counting convention.** Each word pair of length $s$ has weight $d^{-2s}$. Unrestricted letters in the two words are independent and uniform. The weight of the canonical pairs obeying the jump bound is

$$Z_n(m)=a_n(m)d^{-2n},\qquad Z_n=a_nd^{-2n}.$$

Every probability bound for arbitrary word pairs is therefore an absolute weight bound for any subset of canonical pairs. No independence under conditioning on a permutation is used.

<!-- page -->

### 3. Local estimates and the two comparison regions

Take $A=10p+100$, $R=20dm$ and $t=\lceil C\sqrt{m\log m}\rceil$ for a sufficiently large constant $C=C(d)$. A pair is balanced to tolerance $u$ if, in each word, the count of any letter in any interval of length $\ell\le R$ differs from $\ell/d$ by at most $u$. Call a block good if it is balanced to $t$ and every length-$t$ window of $P$ contains each ordered pair of distinct letters consecutively.

For a block of length at most $C_0m^2$, with $C_0$ fixed, the weight of blocks that are not good is at most $m^{-2A}$ for large $m$. For each count Hoeffding's bound gives $2\exp(-2t^2/R)$. There are $O(m^3)$ counts. Each missing ordered pair has probability at most $(1-d^{-2})^{\lfloor t/2\rfloor}$ by using disjoint pairs of slots. A union bound proves the assertion. The choice of $C$ can absorb any fixed $C_0$ for large $m$.

On an interval of length at most $R$ balanced to $u$, each height coordinate changes by at most $2u$. When the interval in (3) lies there, one has

$$|D_i-dH_i^{P_i}|\le du. \tag{4}$$

Define the decreasing staircase $\delta=(d-1,d-2,\ldots,0)$, the shift size $B=100dt$ and the region

$$\mathcal A_L=\{x:x_1>x_2>\cdots>x_d>x_1-L\}.$$

The notation $\mathcal A_\infty$ drops the upper bound on $x_1-x_d$. Take $L_+=\lceil m/d\rceil+dB$ and $L_-=\lfloor m/d\rfloor-dB$. The outer and inner comparisons use respectively $H+B\delta$ in $\mathcal A_{L_+}$ and $H-B\delta$ in $\mathcal A_{L_-}$. In each step $e_a-e_b$ the intermediate point after $+e_a$ must also be inside.

**Outer comparison.** On every good block of length at least $3R$ in an admissible canonical pair, the entire shifted walk, including intermediate points, lies in the outer region. Here admissible means all jumps are at most $m$.

To see this, take a time $i$ at least $R$ from either end. For distinct $a,b$, choose consecutive letters $a,b$ among the next $t$ positions. By $|D_j|\le M$, (4) applies there. Comparing the two entries with the jump bound and moving their heights back to $i$ (at most $t$ per coordinate, since one step changes it by at most one) gives $H_i^a-H_i^b\le(m+1)/d+4t$. Next choose an occurrence of $a+1$ among those positions. Its last preceding $a$ is a witness, since that colour increases. It lies within $t$ positions by goodness. Applying (4) to the two entries gives $H_i^{a+1}-H_i^a\le4t$ for every $a<d$.

Moving an end time to the nearest such interior time changes any difference by at most $4t$ by balance. An intermediate step costs at most one more unit. The slack in $B,L_+$ now proves the assertion. This extends the interior comparison of [1, §5] to each separate good block.

<!-- page -->

### 4. Choosing the two ends

We use the following integer scales, with ceilings understood.

$$b=m^{5/3},\qquad w=m^{4/5},\qquad W=m^{17/20},\qquad N=m^{39/20}.$$

In particular $B\ll w\ll\sqrt b\ll W\ll\sqrt N\ll m$, where each ratio of successive terms tends to zero. The cuts below depend only on the letters read from their respective ends.

From the left read the ordinary increments $e_{P_i}-e_{Q_i}$. From the right read the increments in reverse order with opposite sign. Both walks start at zero. In a pair with matching totals, the right walk after $u$ steps is exactly $H_{n-u}$.

On either walk inspect lengths $b,b+J,b+2J,\ldots\le 2b$, with $J=\lceil C_1w^2\rceil$. Stop at the first inspected height $h$ for which

$$h_a-h_{a+1}>w\qquad(1\le a<d). \tag{5}$$

Here $C_1=C_1(d)$ is a sufficiently large constant. A permitted left end is a pair of initial words of length $s$ satisfying all of the following.

- The first stop is at $s$, and the absolute values of all height coordinates up to $s$ are at most $W$.
- The two words are balanced to $t$.
- They occur as an initial segment of some admissible canonical pair of length at least $4b$.

Define permitted right ends of length $u$ by the same rule read from the right, using final segments of actual pairs in the last condition. Keep both words in their original order when joining. These two finite families depend on $m,d$ only. The final condition is existential. No choice of extension is counted.

**Exceptional ends.** Suppose a good first block of length at least $2b$ belongs to an admissible canonical pair of length at least $4b$. Except for a set of block words of weight at most $m^{-2A}$, it supplies a permitted end. The same holds for the last block. In fact, exceeding $W$ before $2b$ has weight $O(b\exp(-cW^2/b))$ by Hoeffding's bound. By the outer comparison every inspected adjacent difference is greater than $-B$. Thus failure to stop requires some difference in $[-B,w]$ at every inspection.

Conditional on the increments through the preceding inspection, the next $J$ steps add to a fixed difference a sum of $J$ independent, identically distributed integer variables with maximum atom $O(J^{-1/2})$ for the sum. Indeed, condition in each step on whether each of its two letters belongs to the two colours in question. The number of such letters is binomial with parameters $2J,2/d$. Except with exponentially small probability there are at least $J/d$ of them. Given the indicators, their contributions are independent fair signs, so the central binomial bound applies.

A union bound over $d-1$ differences now bounds the conditional chance of the required near-equality by $C_d(w+B+1)/\sqrt J\le1/2$ for large $C_1$. Ignore the first inspection. As $b/J$ grows like $m^{1/15}$, the exceptional weight is smaller than every fixed inverse power. This argument uses unrestricted letters, without conditioning on goodness or admissibility.

<!-- page -->

### 5. Joining two ends without multiplicity

**Joining lemma.** Take any permitted left and right ends of lengths $s,u$ with terminal heights $h,k$. Write $z=n-u$. Between them put any pair of words of length $z-s\ge 10R$ that takes $h$ to $k$, is a concatenation of pieces of length at least $R$ balanced to $t$, and stays in the inner region after shifting by $-B\delta$. Then the entire pair is admissible and canonical. Each resulting permutation is counted at most once.

**Proof.** The signed definition of $k$ makes the total increment zero, so rank matching gives a permutation. Any interval of length at most $R$ meets at most two pieces, including the ends. Both words are therefore balanced to $2t$ globally.

For $i\le s-M$ the value in the left extension lies in the left end by the displacement bound. Its rank match is unchanged. For $i>z+M$ the value in the right extension lies in that final segment. Matching occurrences from the right preserves its displacement exactly. This uses equality of the total letter counts of the two words in each complete pair, even if the old and new lengths differ.

All heights in the middle have adjacent gaps greater than $B$ and spread $H^1-H^d<m/d-B$ by definition of the inner region. These inequalities also hold within $4M$ of the cuts on the end sides. At the cuts the gaps exceed $w$, the spread is at most $2W$, and on moving at most $4M$ each difference changes by at most $8t$. Thus throughout $[s-4M,z+4M]$ each coordinate has modulus less than $m/d-B$ by the zero sum. If $|D_i|\ge m$ there, the interval in (3) contains a length-$m$ interval with at least $m/d-2t$ copies of $P_i$, a contradiction. Hence $|D_i|<m$ there and (4) holds with $u$ in that formula replaced by $2t$.

In particular $|D_i|\le M$ everywhere. Any adjacent pair touching the possibly changed interval $s-M<i\le z+M$ has jump at most $1+d(m/d-B+1)+4dt\le m$ by (4). All other jumps are inherited.

An inversion has distance less than $2M$. Unless it lies wholly in one unchanged portion, its two positions lie in $[s-4M,z+4M]$. If $i<j$ there and $P_i>P_j$, balance gives $H_i^{P_i}-H_j^{P_j}\le -B+4t$ for such a distance. Therefore $D_i-D_j\le d(-B+4t)+4dt<0$, ruling out the inversion. Equal colours increase by rank matching.

For $s-M<j\le z+3M$ of colour $a>1$, among the preceding $3dt$ positions there is a letter $a-1$ by balance. At such an $i$, (4) gives $D_i-D_j\ge d(B-4t)-4dt>3dt$, so it is a witness. Earlier positions retain their old witnesses on the left. Positions after $z+3M$ retain theirs on the right since the original witness distance was less than $2M$. Section 2 now gives canonicality.

Finally, the pair is determined by the permutation. The first qualifying grid time read from either end is unchanged by the insertion, so both cuts and the entire middle are determined. This proves uniqueness.

<!-- page -->

### 6. A walk kernel with two half-steps

For integer $L>d$, or $L=\infty$, let $T_L$ act on integer points of $\mathcal A_L$ of a fixed coordinate sum. Its entry from $x$ to $y$ is $d^{-2}$ times the number of choices $(a,b)$ with $y=x+e_a-e_b$ and $x+e_a\in\mathcal A_L$. The same notation is used on each sum layer. Reversing the half-steps shows symmetry. Write

$$\Delta(x)=\prod_{i<j}(x_i-x_j),\qquad \psi_L(x)=\prod_{i<j}\sin\bigl(\pi(x_i-x_j)/L\bigr).$$

**Reflection and Fourier formula.** For finite $L$ put $\theta_j=2\pi k_j/L$, with $k_d=0$ and $k_1,\ldots,k_r$ independently ranging over $0,\ldots,L-1$. Define

$$F_\theta(x)=\det(e^{\mathrm i\theta_a x_b})_{a,b=1}^d,\qquad \lambda(\theta)=\left|d^{-1}\sum_{j=1}^d e^{\mathrm i\theta_j}\right|^2.$$

For same-sum points in the region and integer $q\ge0$,

$$T_L^q(x,y)=\frac{1}{d!L^r}\sum_k\lambda(\theta)^q\overline{F_\theta(x)} F_\theta(y). \tag{6}$$

For $L=\infty$ replace $L^{-r}\sum_k$ by $(2\pi)^{-r}\int_{[-\pi,\pi]^r}d\theta$, still with $\theta_d=0$.

Here is a derivation, including the convention for the intermediate step. For finite $L$ reduce a layer modulo $L$ in each coordinate. Residue vectors on the layer have prescribed sum modulo $L$. Each orbit of vectors with distinct residues under coordinate permutations has exactly one lift in the region with the given sum. Indeed one uses the representatives in $[0,L)$, subtracts $L$ from the appropriate number of largest representatives to adjust the sum, and sorts in decreasing order. A common translation by a multiple of $L$ allows any integer sum congruent to the residue sum modulo $L$ in this rule. The spread condition forces precisely this choice. For $L=\infty$ simply sort.

Extend a function by alternating signs under permutations, with value zero at collisions. In the finite case use the residue vectors. One unit half-step from the region cannot cross a wall without hitting it. If the intermediate point is on a wall, the sum over second steps vanishes by swapping the two coincident coordinates, modulo $L$ when finite. Thus the unrestricted two-step averaging on alternating functions implements exactly $T_L$. This also proves the statement for powers.

The unrestricted increment has Fourier multiplier $\lambda(\theta)$ in the first $r$ coordinates. Alternating the endpoint in Fourier inversion supplies one determinant. Averaging over permutations of frequencies supplies the other and the factor $1/d!$. A common frequency shift to restore $\theta_d=0$ cancels between the two endpoints since their sums agree. It permutes the frequency classes in the finite case and preserves normalized torus measure in the infinite case. This proves (6), in the spirit of the reflection formulas in [5,6].

<!-- page -->

### 7. A uniform estimate for the bounded region

For finite $L$ let $\lambda_L=(\sin(\pi d/L)/(d\sin(\pi/L)))^2$. The function $\psi_L$ is positive on $\mathcal A_L$ and is an eigenvector for $\lambda_L$. Indeed the determinant for frequencies $0,1,\ldots,d-1$ in units of $2\pi/L$ is the Vandermonde determinant in $e^{2\pi\mathrm i x_j/L}$. It equals $2^D\psi_L(x)$ times a phase depending only on the layer, $L$ and $d$. Unrestricted averaging and the alternating extension give the claim. Thus the Euclidean operator norm is $\lambda_L$ by positivity and symmetry. Also,

$$\log\lambda_L=-\pi^2(d^2-1)/(3L^2)+O(L^{-4}). \tag{7}$$

**Kernel estimate.** For all large $L$, uniformly in the layer and in all its interior points, if $q\ge L^2$ then

$$T_L^q(x,y)=\frac{4^D}{L^r}\psi_L(x)\psi_L(y)\lambda_L^q\bigl(1+O(e^{-c q/L^2})\bigr). \tag{8}$$

To prove it, coincident frequencies give zero determinant. The consecutive sets of $d$ distinct residues on the circle give exactly $d!$ classes of ordered tuples modulo common translation, since a proper consecutive set has no nontrivial translation symmetry. These yield the term displayed in (8).

For all other distinct frequency classes, lift the $k_j$ to $[-L/2,L/2)$ with $k_d=0$, and write $U=\max_j|k_j|$. We have

$$1-\lambda(\theta)=\frac{4}{d^2}\sum_{i<j}\sin^2(\pi(k_i-k_j)/L)\ge\frac{16U^2}{d^2L^2}.$$

The last inequality uses the pair containing $0$ and an extreme lift. By (7), for large $U$ this gives $\lambda(\theta)/\lambda_L\le e^{-cU^2/L^2}$. The same holds after reducing $c$ for the finitely many smaller $U$. In fact the leading deficit is proportional to $\sum_{i<j}(k_i-k_j)^2$, strictly minimized by consecutive integers since the sorted gaps are at least one.

For a relative estimate even near the walls, put $z_j=e^{2\pi\mathrm i x_j/L}$. Translate all frequency lifts by $U$, giving exponents $f_i$ between $0$ and $2U$ without changing the determinant's modulus. Divide the determinant of $z_j^{f_i}$ by its Vandermonde using successive Newton divided differences in the columns. The order-$(j-1)$ divided difference of $z^f$ at $z_1,\ldots,z_j$ is zero for $f<j-1$. Otherwise it is the sum of all monomials of degree $f-j+1$ in these variables, by the divided difference recursion. Its modulus is at most $\binom{f}{j-1}$. Hence $|F_\theta(x)|\le C_d(1+U)^D 2^D\psi_L(x)$.

There are at most $(2U+1)^r$ choices for a given $U$. Summing $C_d(1+U)^{2D+r}e^{-cU^2q/L^2}$ over $U\ge1$ proves (8), with a possibly smaller $c$.

<!-- page -->

### 8. The unrestricted normalization

Define $A_d=S\sqrt d\,(d/2)^{p/2}(2\pi)^{-r/2}$. For $N/2\le q\le N$ and strictly decreasing, same-sum integer points with coordinates bounded in modulus by $2W$, one has

$$T_\infty^q(x,y)=\frac{A_d}{S^2}q^{-p/2}\Delta(x)\Delta(y)\bigl(1+O(W^2/q)\bigr). \tag{9}$$

For fixed endpoints the error is $O(1/q)$ as $q\to\infty$. We include details so that the same normalization is used in both regions.

In the integral (6), set $\bar\theta=(\sum_j\theta_j)/d$ and $V(\theta)=\sum_j(\theta_j-\bar\theta)^2$. With $\theta_d=0$, $V$ is positive definite in the free variables. The unique maximum of $\lambda$ on this torus is at zero,

$$\log\lambda(\theta)=-V(\theta)/d+O(|\theta|^4),\qquad \lambda(\theta)\le e^{-c|\theta|^2}.$$

Subtract the common coordinate mean from $x,y$. The phases cancel in (6). For the centered vectors the determinant expansion at $|\theta|\le 1/W$ is

$$F_\theta(x)=\Delta(\theta)\Delta(x)\left(\mathrm i^D/S+O(W^2|\theta|^2)\right).$$

Indeed the determinant is alternating and analytic in each tuple, so its quotient by both Vandermondes extends analytically through equal coordinates by successive division by the linear factors. Expand with the bounded vector $x/W$ and argument $W\theta$. The first distinct powers $0,1,\ldots,d-1$ give the constant shown. The next degree vanishes since its coefficient in the centered coordinates is symmetric and homogeneous of degree one. The quadratic remainder is uniform by compactness. Centering does not change $\Delta$.

Outside $|\theta|\le 1/W$ the integral is $O(e^{-c q/W^2})$ by bounded determinants. This is negligible even relatively, since $q/W^2$ grows at least as $m^{1/4}$ up to a constant, and the Vandermondes are positive integers. In the inner integral the error in replacing $\lambda^q$ by the Gaussian is bounded by $Cq|\theta|^4e^{-cq|\theta|^2}$. Rescaling by $\sqrt q$ gives (9). Its constant before division by $S^2$ is

$$\frac{1}{d!(2\pi)^r}\int_{\mathbb R^r} e^{-V(u)/d}\Delta(u)^2\,du=A_d,\qquad u_d=0.$$

For the evaluation, adding a common variable to all coordinates and integrating it multiplies the integral by $\sqrt\pi$ and gives the full $d$-variable integral with weight $\prod e^{-u_j^2/d}$. Expand the two Vandermondes in monic orthogonal polynomials. The integral is $d!$ times the product of the squared norms $\sqrt{\pi d}(d/2)^j j!$ for $0\le j<d$. These norms follow by integrating the monic Rodrigues formula $(-d/2)^j e^{x^2/d}(d/dx)^j e^{-x^2/d}$ by parts. Simplification yields $A_d$.

<!-- page -->

### 9. Determining the contribution from the two ends

**Reference count.** The Robinson-Schensted correspondence gives $a_j$ as the sum of squares of the numbers of standard tableaux over shapes of size $j$ with at most $d$ rows [7]. Adding the staircase $\delta$ to the row sizes identifies these pairs of tableaux with strict-chamber paths starting at $\delta$, taking $j$ positive unit steps and $j$ negative unit steps, and ending at $\delta$. The positive and negative averages commute on the alternating extension of §6, since both are sums of translations and both preserve alternation. They may therefore be interleaved. Since $\Delta(\delta)=S$, the fixed-endpoint version of (9) gives

$$Z_j=T_\infty^j(\delta,\delta)=A_d j^{-p/2}(1+O(j^{-1})). \tag{10}$$

This recovers the normalization in Regev's formula [7, Theorem 7]. Now define the product of two finite sums over the permitted word pairs of §4, with $h,k$ their respective terminal heights,

$$E_m=\left(\sum_{\mathrm{left}} d^{-2s}\Delta(h)\right)\left(\sum_{\mathrm{right}} d^{-2u}\Delta(k)\right).$$

We claim $E_m=S^2(1+O(m^{-1/4}))$. Use length $N$, so the two ends are short compared with the total length. For independent words of length $N$ the chance any coordinate ever exceeds $m/(10d)$ in absolute value is $O(N\exp(-cm^2/N))$ by Hoeffding and a union bound. This is smaller than any inverse power. If a pair with matching counts stays below this threshold and is good, then $|D_i|<\lfloor m/3\rfloor$ for large $m$. Otherwise (3) on a subinterval of length $\lfloor m/3\rfloor$ contradicts balance. Thus all jumps are at most $m$.

Except for weight $O(m^{-2A})$, the canonical pairs of length $N$ are now admissible, good and have both cuts. Write $q=N-s-u$. By the outer comparison their middle weight for any fixed ends is bounded above by

$$T_\infty^q(h+B\delta,k+B\delta).$$

For the lower bound take $T_\infty^q(h-B\delta,k-B\delta)$ and remove middle words failing balance or the upper spread constraint for $L_-$. Their weight is $O(m^{-2A})$ uniformly for each choice of ends. In fact, starting at $h$ of size at most $W=o(m)$, reaching the upper wall even at an intermediate point requires a coordinate increment of order $m$, covered by the same maximal bound. The joining lemma applies to all remaining words. The end weights without Vandermonde factors sum to at most one on each side by the first-stop rule, so this error stays $O(m^{-2A})$ after summation.

By (5), $\Delta(h\pm B\delta)=\Delta(h)(1+O(B/w))$, and likewise for $k$. Here $B/w=O(m^{-1/4})$, $W^2/N=O(m^{-1/4})$ and $b/N=O(m^{-1/4})$. Thus (9) gives the same upper and lower main term,

$$Z_N=(A_d/S^2) N^{-p/2} E_m(1+O(m^{-1/4}))+O(m^{-2A}).$$

Comparing with (10) proves the claim. This calibration includes the different possible lengths of both ends.

<!-- page -->

### 10. The contribution of a long middle

We return to $n/m^2=v\ge v_0$. For a fixed choice of ends let $q=n-s-u$ and write

$$U_\pm=T_{L_\pm}^{q}(h\pm B\delta,k\pm B\delta),\qquad \lambda_\pm=\lambda_{L_\pm}.$$

The endpoints belong to both respective regions because of (5) and $W=o(m)$. We estimate the sum $J_\pm$ of $d^{-2(s+u)}U_\pm$ over all permitted left and right ends. Uniformly for those endpoints,

$$\psi_{L_\pm}(h\pm B\delta)=(\pi/L_\pm)^D\Delta(h)\bigl(1+O(B/w+W^2/m^2)\bigr).$$

This is the Taylor estimate for sine in each of the $D$ factors. Further, $\lambda_\pm^{-(s+u)}=1+O(b/m^2)$ by (7). The kernel estimate (8) and the calibration of $E_m$ in §9 give

$$J_\pm=(2\pi)^{2D}d^p S^2 m^{-p}\lambda_\pm^n
\bigl(1+O(e^{-cv}+m^{-1/4})\bigr). \tag{11}$$

Here $L_\pm=(m/d)(1+O(t/m))$. The use of the two different $\lambda_\pm$ in (11) keeps the estimate uniform even for arbitrarily large $n$.

**Lower bound.** Fix a large constant $C_2$ and partition the middle, deterministically given its length, into blocks of integer lengths between $\ell_0=\lceil C_2m^2\rceil$ and $2\ell_0$. Such a partition exists by combining a remainder with the last full block. Increase $v_0$ so $q\ge\ell_0$ for all the end choices. For any block length $\ell$ in this range and any two vertices of the inner region on the required layer,

$$T_{L_-}^\ell(x,y)\ge c_1 m^{-p}. \tag{12}$$

Indeed, choose $C_2$ so the relative error in (8) is at most $1/2$. Each sine factor is at least $\sin(\pi/L_-)$ by integrality. Also $\lambda_-^\ell$ is bounded below by a positive constant depending on $d,C_2$. This proves (12), including points one lattice step from the boundary.

Discarding blocks that fail balance costs at most $m^{-2A}$ in each entry. By (12) the remaining matrix dominates $(1-m^{-A})T_{L_-}^\ell$ entrywise. Multiplying nonnegative matrices preserves this comparison. The joining lemma and uniqueness therefore give

$$Z_n(m)\ge J_-\,\exp(-C v m^{-A}). \tag{13}$$

This multiplicative estimate avoids comparing a fixed additive error with an exponentially small count.

<!-- page -->

### 11. Bounding exceptional words and concluding

For the upper bound partition the whole pair of length $n$ into fixed blocks with lengths in $[m^2,2m^2]$. There are $j\le v$ blocks. Mark a block if it fails goodness. On the first and last blocks also mark the exceptional end events of §4. More precisely, mark if the height bound $W$ fails up to $2b$ or at every inspection some adjacent difference lies in $[-B,w]$, using the walk from the corresponding end. These are tests on that block alone. Each marked event has weight at most $m^{-A}$, by §§3–4.

For a canonical admissible pair with no marks, both cuts exist. All blocks lie in the outer region by §3. The middle of the pair therefore contributes to $U_+$ for its chosen ends. The weight of such pairs is at most $J_+$. It remains to control all pairs with at least one mark.

On the entire zero-sum lattice, an unmarked block of length $\ell$ may be bounded by the translated matrix $T_{L_+}^\ell$ extended by zeros, of norm $\lambda_+^\ell$. For a marked block drop all restrictions except its word test. The matrix of these words, indexed by starting and finishing heights, has every row and column sum at most $m^{-A}$. Indeed, a word pair specifies one displacement, so fixing either endpoint fixes the other. Cauchy-Schwarz then gives operator norm at most $m^{-A}$. For the two end tests the word is tested from zero on its own side, independently of the matrix indices. This retains every valid full pair.

For a fixed set of marked blocks, the zero-to-zero entry of the product bounds its contribution. Bound this entry by the product of norms. Since $\lambda_+^{-\ell}$ is bounded by (7), summing over all nonempty sets of marked blocks gives at most

$$\lambda_+^n\bigl((1+C m^{-A})^j-1\bigr)\le \lambda_+^n\bigl(\exp(C v m^{-A})-1\bigr).$$

By (11), $J_+\ge c_2m^{-p}\lambda_+^n$ after increasing $v_0$. For $a\ge1$ and $u\ge0$, $1+a(e^u-1)\le e^{au}$ by convexity. Consequently

$$Z_n(m)\le J_+\exp(C v m^{p-A}). \tag{14}$$

Now (7) gives $n\log\lambda_\pm=-\gamma v+O(v\sqrt{(\log m)/m})$. Insert this into (11), (13) and (14), then divide by (10) at $j=n$. The powers give $n^{p/2}/m^p=v^{p/2}$. The constant is

$$(2\pi)^{2D}d^p S^2/A_d=(2\pi)^{2D+r/2}(2d)^{p/2}S/\sqrt d=K.$$

Taking logarithms yields (1). This proves both stated consequences. The error terms involving $v$ were controlled multiplicatively, so the logarithmic conclusion requires no upper bound on how fast $v$ grows.

<!-- page -->

### 12. Checks, sources and scope

The proof concerns fixed $d$ and diverging $m$. The companion proof [Sharp order of the critical-window error](SHARP-RATE.md) addresses Question 3 in [1, §10]. The two conjectures addressed here are in edition 4 of that preprint. This note makes no claim of publication priority.

**Finite verification.** Run the accompanying standard-library Python program with the command below. Do not disable assertions.

`python -I -B verify.py`

- All 46,233 permutations of lengths 1 through 8 were checked for rank matching and the displacement bound. The chamber return counts agreed for $d=2,3,4$. Direct enumeration with $d=m=3$ gave $1,2,6,23,59,111,201,409,898$ through length 9, as in [1, §9].
- Direct integer walks gave 4,235 exact agreements with the signed reflection count. The test includes several coordinate sums and parameters with a common divisor.
- In 1,728 floating-point comparisons, the Fourier expression and the dominant contribution agreed with the corresponding walk entries and normalized eigenvector products to within $10^{-11}$ in absolute error. The script also checks the normalization identities for $2\le d\le10$.
- In 162 constructed examples, both cuts had rank matches crossing them. Changing the middle preserved the colours and the inherited matches as tested by an independent longest-subsequence algorithm. These small examples exercise the joining logic. They do not simulate the asymptotic parameter thresholds.

The computations are reproducibility checks. None is used to deduce the asymptotic estimates.

**References**

[1] Scott Schubr. [Permutations with bounded jumps and no long increasing subsequence](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22). Luminary Research Archive, LO-2026-0648, edition 4, 25 December 2026. [Archive DOI](https://doi.org/10.5281/zenodo.25646726). See especially §§3–6 and §10.

[2] Nathaniel Nadler. [123-Avoiding permutations with an adjacency constraint](https://arxiv.org/abs/2610.02526). 2026, §9.4.

[3] Scott Schubr. [The growth rate of 123-avoiding permutations with bounded adjacent differences](https://research.luminaryoddities.org/LO-2026-0631). 2026. See also the earlier work by Zixuan He described in [1, §1].

[4] Christopher Hoffman, Douglas Rizzolo and Erik Slivken. [Scaling limits of permutations avoiding long decreasing sequences](https://arxiv.org/abs/1911.04982). Version 4, 2026.

[5] David J. Grabiner. [Random walk in an alcove of an affine Weyl group, and non-colliding random walks on an interval](https://arxiv.org/abs/math/0011218). Journal of Combinatorial Theory A 97 (2002), 285–306.

[6] Ira Gessel, Jonathan Weinstein and Herbert S. Wilf. [Lattice walks in ℤᵈ and permutations with no long ascending subsequences](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r2/pdf). Electronic Journal of Combinatorics 5 (1998), R2.

[7] Richard P. Stanley. [Increasing and decreasing subsequences of permutations and their variants](https://arxiv.org/abs/math/0512035). See Theorem 7 and equation (20) for Regev's asymptotic and the tableau count.

**Provenance.** Drafted and checked by AI assistants in response to a request for low-computation mathematical research. It has not undergone human peer review or formal proof verification.
