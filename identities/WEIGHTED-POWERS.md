# A degree threshold for coefficient counts in Stanley’s products

*Research note · 29 December 2026*

## The question and the answer for this family

Richard Stanley [asked on MathOverflow](https://mathoverflow.net/questions/431075/a-conjectured-rational-generating-function) when the following operation preserves rational generating functions. Start with positive integer exponents $G_n$ tending to infinity, with a rational ordinary generating function. Fix integers $q\ge2$ and $k\ge1$. Form

$$
D_n(x)=\prod_{i=1}^n\bigl(1+x^{G_i}+\cdots+x^{(q-1)G_i}\bigr).
$$

Let $\nu_k(n)$ be the number of coefficients of $D_n$ equal to $k$. When is $F_k(z)=\sum_{n\ge0}\nu_k(n)z^n$ rational?

**Theorem.** Let $P$ be a polynomial taking positive, nondecreasing integer values on the nonnegative integers. Alternate ordinary and weighted powers of the same base,

$$
G_{2j+1}=q^j,\qquad G_{2j+2}=H_j=q^jP(j),\qquad j\ge0.
$$

For every fixed $k\ge1$, the answer depends only on the degree of $P$.

| Degree | Behavior of $\nu_k(n)$ | Generating function |
|---|---|---|
| $0$ or $1$ | Eventually constant on each parity | Rational |
| $d\ge2$ | Polynomially bounded, with arbitrarily long constant runs of distinct heights on the even indices | The unit circle is a natural boundary |

A natural boundary means there is no analytic continuation through any point of that circle. The original exponent series always meets Stanley’s hypotheses. Indeed it is

$$
\frac{z}{1-qz^2}+z^2\sum_{j\ge0}P(j)(qz^2)^j,
$$

which is rational since powers $j^\ell$ arise by applying $(t\,d/dt)^\ell$ to the geometric series.

For example, with $q=2$ and $P(j)=(j+1)^2$, the exponents begin $1,1,2,8,4,36,8,128,\ldots$. The numbers of unit coefficients at $n=2,4,\ldots,32$ are

$$
2,\ 4,\ 4,\ 8,\ 8,\ 16,\ 16,\ 16,\ 32,\ 32,\ 32,\ 32,\ 32,\ 64,\ 64,\ 64.
$$

The argument below explains why the constant runs grow longer and continue forever.

## 1. Windows and gaps

Write $n=2N+\epsilon$ with $\epsilon\in\{0,1\}$ and $W=q^{N+\epsilon}$. The ordinary powers contribute exactly $1+x+\cdots+x^{W-1}$ by base-$q$ expansion. For $i=\sum_j d_jq^j$ with $0\le d_j<q$, put

$$
u_i=\sum_j d_j H_j.
$$

The other factors contribute $\sum_{0\le i<q^N} x^{u_i}$. The gap between successive $u_i$ is determined by the number $j$ of trailing digits equal to $q-1$ before the increment. Specifically,

$$
g_j=H_j-(q-1)\sum_{\ell<j}H_\ell
    =P(0)+\sum_{i=1}^j q^i\bigl(P(i)-P(i-1)\bigr).
\tag{1}
$$

The second equality follows by subtracting consecutive gap formulas. Thus $g_j$ is positive and nondecreasing, the $u_i$ are strictly increasing, and each coefficient $[x^m]D_n(x)$ counts points $u_i$ in the integer window $[m-W+1,m]$. We can allow $m$ to range over all integers because $k>0$.

Put $h=u_k-u_{k-1}=g_{v_q(k)}$, where $v_q(k)$ denotes the largest $j$ for which $q^j$ divides $k$. This notation also works for composite $q$.

### A local counting formula

Choose $L$ with $Q=q^L>k$. Assume $N\ge L$ and $W>u_{Q-1}$, as happens for all sufficiently large $N$. Partition the ordered points into blocks of $Q$ points. Each is a translate of $u_0,\ldots,u_{Q-1}$ and is symmetric about its midpoint by complementing its digits.

For $1\le i\le k$ write $I_i=[u_{i-1},u_i-1]\cap\mathbb Z$. Define

$$
\Phi_k(\delta)=2\,\#\{b\in I_k:b\ge\delta\}
  +\sum_{i=1}^{k-1}
    \#\{(a,b)\in I_i\times I_{k-i}:a+b=\delta-1\}.
$$

Then

$$
\boxed{\displaystyle
\nu_k(2N+\epsilon)=2h+
 \sum_{j=L}^{N-1}(q-1)q^{N-j-1}\,\Phi_k(W-g_j).}
\tag{2}
$$

To prove (2), observe that a window with $k$ points cannot contain a full block. Its length exceeds the span of a block, so it either takes a prefix or suffix of one block or takes points on both sides of one gap between blocks.

Consider such a gap of length $g$, with its adjacent points at $0$ and $g$. A window containing just the first $k$ points of the right block ends at $g+b$ with $b\in I_k$. It misses the point $0$ precisely when $b\ge W-g$. Reflection gives the same count for the left suffix. A window taking $i$ points on the left and $k-i$ on the right has endpoints $-a,g+b$ for $a\in I_i,b\in I_{k-i}$, and its length requires $a+b=W-g-1$. This proves the local formula. The two outer ends supply $h$ windows each. A gap with exactly $j$ trailing maximal digits occurs $(q-1)q^{N-j-1}$ times, and it separates blocks exactly when $j\ge L$. This proves (2).

In particular $\Phi_k$ is bounded, with

$$
\Phi_k(\delta)=2h \quad(\delta\le0),\qquad
\Phi_k(\delta)=0 \quad(\delta\ge2u_k).
\tag{3}
$$

If the cutoff $J$ lies between $L$ and $N$ and satisfies $g_{J-1}\le W-2u_k$ and $g_J\ge W$, summing (2) gives

$$
\nu_k(2N+\epsilon)=2h\,q^{N-J}.
\tag{4}
$$

## 2. Constant and linear weights

For constant $P$, every $g_j=P(0)$, so (3) makes the sum in (2) vanish eventually.

For $P(j)=A j+B$ with $A>0$, (1) gives $g_j=Cq^j+D$, where $C=Aq/(q-1)$ and $D=B-C$. Set $t=N-j\ge1$. The argument of $\Phi_k$ is

$$
q^N\bigl(q^\epsilon-Cq^{-t}\bigr)-D.
$$

For all sufficiently large $t$ the factor in parentheses is at least $1/2$, so those summands vanish uniformly for large $N$. For each remaining $t$ the argument tends to positive infinity, tends to negative infinity, or equals $-D$ identically. Thus (3) makes each contribution eventually constant, including the exact equality case, as its multiplier is $(q-1)q^{t-1}$. Each parity is eventually constant.

## 3. Higher degrees

Let $d\ge2$, $s=d-1$, and let $p>0$ be the leading coefficient of $P$. Equation (1) gives

$$
g_j\sim a\,q^j j^s,\qquad a=\frac{dpq}{q-1}.
\tag{5}
$$

Indeed $P(i)-P(i-1)=dp\,i^s+O(i^{s-1})$. Divide (1) by $q^j j^s$ and put $i=j-\ell$. For each fixed $\ell$ the term tends to $dp\,q^{-\ell}$ and its absolute value is bounded by a constant times $q^{-\ell}$. Summing the geometric majorant justifies the limit.

By (3), a nonzero summand of (2) requires $g_j>W-2u_k\ge q^N/2$ for large $N$. By (5) this forces $q^{N-j}=O(N^s)$. The multiplicities $(q-1)q^{N-j-1}$ form a geometric progression, so (2) gives $\nu_k(2N+\epsilon)=O(N^s)$.

It remains to show that the counts cannot satisfy a constant-coefficient recurrence. For each large integer $r$ put

$$
T_r=(q^{r+1/2}/a)^{1/s}.
$$

Choose a fixed $\eta>0$ small enough that $q^{-1/2}<(1-\eta)^s<(1+\eta)^s<q^{1/2}$. Consider all integers $N$ in $[(1-\eta)T_r,(1+\eta)T_r]$. Uniformly on that interval, $r/N\to0$ and

$$
\frac{g_{N-r}}{q^N}=q^{1/2}(N/T_r)^s+o(1),\qquad
\frac{g_{N-r-1}}{q^N}=q^{-1/2}(N/T_r)^s+o(1).
$$

The first ratio stays a fixed distance above $1$ and the second stays a fixed distance below $1$. Consequently (4) applies with $J=N-r$, $\epsilon=0$, yielding

$$
\boxed{\nu_k(2N)=2h\,q^r}
$$

throughout the interval. Its length $2\eta T_r$ tends to infinity, and the heights are distinct.

If $F_k$ were rational then its even subsequence would have a rational generating function. Indeed $(F_k(z)+F_k(-z))/2$ is rational in $z^2$, as is seen by putting the two terms over a common denominator. The first differences of the even subsequence would therefore satisfy an eventual homogeneous linear recurrence with constant coefficients. An arbitrarily long run of zeros sufficiently far out forces every subsequent difference to vanish. The distinct heights contradict that conclusion.

The polynomial upper bound and the positive counts imply radius of convergence one. The [Pólya–Carlson theorem, stated as Theorem 1.1 in Bell, Gunn, Nguyen and Saunders](https://arxiv.org/pdf/2206.00862#page=1), now gives the natural boundary because the coefficients are integers. This completes the proof.

## 4. Explicit jumps for the binary quadratic example

For $q=2$, $P(j)=(j+1)^2$, equation (1) simplifies to

$$
g_j=(2j-1)2^{j+1}+3.
$$

For $M\ge4$, define $t(M)=\max\{r\ge2:2^{r-2}+r+1\le M\}$. For each fixed $k$ and all sufficiently large $N$,

$$
\nu_k(2N+\epsilon)=2g_{v_2(k)}\,2^{t(N+\epsilon)-\epsilon}.
\tag{6}
$$

To see this, set $M=N+\epsilon$. For $j=M-r\ge1$ and $r\ge2$, the inequality $g_j\ge2^M$ is equivalent to $2j-1\ge2^{r-1}$ because $3<2^{j+1}$. As $2j-1$ is odd, this amounts to $M\ge2^{r-2}+r+1$. Thus the first gap reaching $2^M$ has index $J=M-t(M)$. For any $1\le j<M$ with $g_j<2^M$, the positive difference $2^M-g_j$ is at least $2^{j+1}-3$. In particular at $j=J-1$ it tends to infinity. Hence (4) proves (6).

The long plateaus follow here without asymptotic estimates. On the even indices, each jump at $N=2^{r-2}+r+1$ doubles the eventual value, and the distances between jumps increase by powers of two.

## 5. The multiplicities need not become proportional

With another quadratic multiplier the ratio of the counts of twos and ones has infinitely many isolated spikes. Take $q=2$ and

$$
P(j)=1+\frac{j^2+5j}{2}.
$$

For all sufficiently large $N$,

$$
\frac{\nu_2(2N)}{\nu_1(2N)}=
\begin{cases}
29/2 & \text{if }N=2^r+r\text{ for some integer }r\ge0,\\
7 & \text{otherwise}.
\end{cases}
$$

Indeed $g_j=(j+1)2^{j+1}-1$ by (1), and $u_0,u_1,u_2=0,1,8$ respectively. The only possible transition in (2) for either count is $0<2^N-g_j<16$. For large $N$ this requires $j$ large and, since $j<N$, the difference is congruent to $1$ modulo $2^{j+1}$. Thus it must be $1$, which is equivalent to $j+1=2^r$ and $N=2^r+r$. Without a transition the ratio is $7$ by (4).

At the transition, the intervals $I_1=\{0\}$ and $I_2=\{1,\ldots,7\}$ give $\Phi_1(1)=0$ and $\Phi_2(1)=2\cdot7+1=15$. Smaller gaps contribute zero and larger gaps contribute their full values. The outer ends and the larger gaps together contribute $2\cdot2^{N-j-1}$ unit coefficients and $14\cdot2^{N-j-1}$ double coefficients. The transition adds $15\cdot2^{N-j-1}$ double coefficients, proving the formula. For example, $N=11$ gives $16$ ones and $232$ twos, while $N=12$ gives $32$ ones and $224$ twos.

## Scope, sources and verification

The general rationality assertion already has counterexamples. [RiverMint78’s formal refutation](https://lefttosolve.com/p/mo-431075) is dated November 2026. [Singh and devsingh-lab](https://isitsolved.com/journal/2612.00869/stanleys-coefficient-count-generating-function-is-not-always) used the interval and gap idea for powers of $2$ and $3$ and $k=1$. [Gupta’s December 2026 abstract](https://www.alphaxiv.org/abs/2612.dominant-root-stanley-coefficient-rationality) reports a classification of periodic interleavings of powers of $q$ and a larger base. The result here treats a polynomial multiplier on powers of the **same** base. The full classification for arbitrary exponent sequences remains outside this note. The source search establishes no claim of publication priority.

The accompanying `verify.py` uses only Python’s standard library. It compares direct polynomial multiplication with (2) in 3,144 cases, including 510 cases near a gap cutoff. A separate sweep of interval endpoints checks (6) in 205 cases. These finite checks supplement the proof. This AI-generated research note has not been peer-reviewed.
