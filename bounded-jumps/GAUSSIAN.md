# Gaussian bridge estimates for two shifted coordinates

Research note · 29 December 2026 · AI-generated draft for review

These estimates compare a shifted spread with the ordinary spread inside a block. The endpoints and all block counts below are fixed. In particular the estimates may be applied conditionally on those data.

### 1. Definitions and comparison

Fix $d\ge2$. Take integer lengths

$$
\lfloor n^{4/5}\rfloor\le b\le 2\lfloor n^{4/5}\rfloor,\qquad
r=\lceil n^{17/25}\rceil,\qquad I=[r,b-r]\cap\mathbb Z.
$$

Let $x,y$ be the original height vectors at the two endpoints. Write $m_x=x_1-x_d$ and $m_y=y_1-y_d$. Let $p,q$ be the two total count vectors after subtracting $b/d$ in each coordinate. Assume $y=x+p-q$ and $\|p\|_\infty,\|q\|_\infty\le C\sqrt b\log n$. Let $h=dx_1$ and $k=-dx_d$ be nonnegative integers at most $\sqrt n(\log n)^2$. Put $w=h+k$.

Use independent Gaussian bridges $P,Q$ on $[0,b]$ with means $tp/b,tq/b$ respectively and common covariance

$$
\left(\min(s,t)-st/b\right)\Sigma,\qquad
\Sigma=\frac1d\,\mathrm{Id}-\frac1{d^2}\mathbf 1\mathbf 1^{\mathsf T}.
$$

The affine means interpolate the centered count increments over the block. Values at integer slots suffice, with linear interpolation between them if desired. Define

$$
\begin{aligned}
X(i)&=m_x+P_1(i)-P_d(i)-Q_1(i)+Q_d(i),\\
S(i)&=m_x+P_1(i)-P_d(i)-Q_1(i+h)+Q_d(i-k).
\end{aligned}
$$

Let $W$ be an independent centered scalar bridge of variance rate one on $[0,b]$ and write

$$R(i)=\frac{W(i+h)-W(i-k)}{d}\qquad(i\in I).$$

**Lemma G1.** There is a coupling of $S+R$ to a copy $\widehat X$ of the unshifted projection such that, except with probability $O(\exp(-c(\log n)^2))$,

$$
\sup_{i\in I}|S(i)+R(i)-\widehat X(i)|
\le C_1 n^{4/25}(\log n)^3 .
\tag{G1}
$$

The same order bounds the expectation, including the maximum of these errors over any polynomial number of blocks. The couplings can be made independently on independent blocks.

<!-- page -->

### 2. Coupling the shifted channels

Write $Q^\circ(t)=Q(t)-tq/b$. The two scalar bridges

$$
V_1=-Q^\circ_1+W/d,\qquad V_2=Q^\circ_d-W/d
$$

are independent of each other and of $P$. Indeed, their variance rates are both $1/d$ and their cross-covariance vanishes since $\Sigma_{1d}=-1/d^2$. Their sum has the law of $Q_d^\circ-Q_1^\circ$. In $S+R$ they occur as $V_1(i+h)+V_2(i-k)$. The shift of the affine means costs at most $Cw\log n/\sqrt b$.

For a standard centered scalar bridge $V$, couple $V(i+s)$ on $I$ with an unshifted bridge on $I$, where $s=h$ or $-k$. For the shifted pair of endpoints let $a=r+s$, $c'=r-s$, $l=b-2r$. Its joint law is

$$
L_s=\sqrt{\frac{a(b-a)}{b}}Z_1,\qquad
D_s=\frac{c'}{b-a}L_s+\sqrt{\frac{lc'}{b-a}}Z_2
$$

for independent standard normals $Z_1,Z_2$. This follows by Gaussian regression. Use the same normals for $s=0$ and the same residual bridge on the interval of length $l$, independent of these normals. Conditional on the endpoints the interior process is that residual bridge plus linear interpolation. If the shifted bridge is already given, its endpoint equations recover the normals, and subtracting its interpolation recovers the residual bridge.

For $|s|\le r/2$ and large $n$, both square roots have derivatives bounded by $C/\sqrt r$ and the fraction $c'/(b-a)$ has derivative bounded by $C/b$. Hence the sup difference on $I$ is at most

$$
C\frac{|s|}{\sqrt r}\left(|Z_1|+|Z_2|\right).
$$

Apply this to the two channels with the fixed variance factor. Extend the unshifted bridges on the omitted pieces by their conditional laws. Adding back the unshifted means gives $\widehat X$ with the required distribution. Since $w/\sqrt r=O(n^{4/25}(\log n)^2)$, Gaussian tails give (G1). Integrating the same bound after a union bound proves the expectation statement.

The copy can also be realized using a complete vector bridge $\widehat Q$. For the sum $V$ of the two unshifted channels take the centered part $(e_d-e_1)V/2$ plus an independent bridge of covariance rate $\Sigma-(e_d-e_1)(e_d-e_1)^{\mathsf T}/(2d)$. This last matrix is the orthogonal projection onto the complement of $\mathbf 1,e_d-e_1$, divided by $d$.

<!-- page -->

### 3. A strict conditional inequality for maxima

**Lemma G2.** Take any finite collection of such blocks, and let $\mathcal M(S)$ be the largest value among all $S(i)$ in their trimmed sets, optionally including an external benchmark. Condition on all the $S$ paths, the endpoint data and the benchmark, with the $W$ bridges still independent standard bridges. Then

$$
\mathbb E_W\mathcal M(S+R)\ \ge\ \mathcal M(S).
$$

Suppose a winning block has a maximizing index $\tau$, with $c_2\sqrt n\le w\le C_2\sqrt n$ for fixed positive $c_2,C_2$. Suppose one of $\tau'=\tau\pm w$ lies in the block's trimmed set and

$$
S(\tau)-S(\tau')\le A\sqrt{w\log\log n}.
\tag{G2}
$$

Then the conditional gain is at least $c\,n^{1/4}/(\log n)^{C_3}$, where $c,C_3>0$ may depend on $d,A,c_2,C_2$. These statements include positive parts above the benchmark by subtracting it from both maxima.

**Proof.** The weak inequality is Jensen's inequality for a maximum. In the stated winning block, the two increments of $W$ used at $\tau,\tau'$ correspond to consecutive disjoint intervals of length $w$. Their difference cancels the common linear correction in the representation by Brownian motion. Thus $R(\tau')-R(\tau)$ is normal with variance $2w/d^2$. By considering just these two positions and taking expectations, the gain is at least

$$
\mathbb E\left[\left(\frac{\sqrt{2w}}{d}Z-A\sqrt{w\log\log n}\right)_+\right],
\qquad Z\sim N(0,1).
$$

Restrict $Z$ to an interval of length one starting one unit above the standardized threshold. Its probability is bounded below by a negative power of $\log n$. This proves the claim.

**Lemma G3.** In one block assume also $|m_y-m_x|\le C_4\sqrt b$ and $c_2\sqrt n\le w\le C_2\sqrt n$. For any fixed $C_5$ there are $A<\infty$ and $p_0>0$ independent of $n$ and the allowed endpoint data such that, with probability at least $p_0$,

$$
\max_{i\in I}S(i)\ \ge\ m_x+C_5\sqrt b,
$$

and a maximizing index satisfies (G2). In fact the drop bound holds there for either direction that remains in $I$.

<!-- page -->

### 4. A high maximum with a controlled local drop

**Proof of Lemma G3.** Use the continuous Gaussian realizations through the indicated integer samples. The projection $X$ is a scalar bridge from $m_x$ to $m_y$ with variance rate $4/d$. Put $D=C_6\sqrt w\log n$. Except with probability $o(1)$ the following bounds hold simultaneously.

- Each coordinate of $P,Q$, and $X$, varies by at most $D/10$ on every interval of length at most $6w$.
- $|X(t)-m_x|\le C_6\sqrt t\log n$ for $1\le t\le b$, and $|X(t)-m_y|\le C_6\sqrt{b-t}\log n$ for $0\le t\le b-1$.

For the first bound, cover by overlapping intervals of length $12w$. Use Brownian motion minus its linear endpoint correction, the reflection bound for its maximum, and a union bound. The drift cost is $O(w\log n/\sqrt b)=o(\sqrt w)$. For the second use dyadic intervals at the two ends, with the same bounds. These events imply $|S(i)-X(i)|\le D/5$ on $I$.

With uniformly positive probability $X(\lfloor b/2\rfloor)>m_x+(|C_5|+C_4+3)\sqrt b$, by its normal law. On this event and the bounds just given, $S$ exceeds the required level, and the continuous maximum of $X$ occurs inside the trimmed interval since $\sqrt r\log n=o(\sqrt b)$. For any maximizing slot $\tau$ of $S$, the continuous maximum of $X$ is then at most $X(\tau)+D$, by rounding to a slot and comparing $X,S$.

Divide $I$ into cells of length $w$ with a possible short last cell. Enlarge each cell by $2w$ on both sides to $[u,v]$. For large $n$ we have $u,b-v\ge r/2$. A violation of (G2) at a maximizing slot in that cell requires some coordinate of $P,Q$ to oscillate by more than $A\sqrt{w\log\log n}/4$ on $[u,v]$. This local event has probability at most $C\exp(-c A^2\log\log n)$ by the same Brownian maximum bound. Moreover both exterior pieces of $X$ must stay below $X(u)+2D$ on the left and $X(v)+2D$ on the right, because $\tau$ is near the continuous maximum.

Condition on $P,Q$ throughout $[u,v]$. The exterior pieces of $X$ are independent scalar bridges to the fixed endpoints. By reflection the conditional probability of the left constraint is zero if its barrier is below $m_x$. Otherwise it equals

$$
1-\exp\left(-\frac{2(2D)(X(u)+2D-m_x)}{(4/d)u}\right)
\ \le\ C\sqrt{w/u}\,(\log n)^2
$$

when the endpoint bound at $u$ holds. This bound only uses the observed value $X(u)$. The corresponding right estimate replaces $u$ by $b-v$. We impose just these two endpoint bounds before conditioning, dropping the other restrictions except for the necessary local oscillation and exterior barriers. Therefore the probability of a bad maximizing cell on our events is bounded by

$$
C(\log n)^4 e^{-c A^2\log\log n}
\sum_{\rm cells}\frac{w}{\sqrt{u(b-v)}}=o(1)
$$

for large enough fixed $A$. Here the sum is bounded by a constant, by comparison with $\int_0^b [t(b-t)]^{-1/2}\,dt=\pi$, since $r\gg w$. At least one direction $\tau\pm w$ stays in $I$. Removing this exceptional probability from the fixed positive midpoint probability proves the lemma. $\square$

### Scope

The comparison and gain estimates concern conditional Gaussian bridges. Application to permutations also requires control of the replacement of the word counts by these bridges, the block boundaries and the choice of a winning block. Lemma G3 alone makes no assertion about winning against other blocks. AI assistants derived and checked this draft. It has not received external review.
