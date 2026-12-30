# Two dominant poles and the coefficient constants of OEIS A399659

*Supplementary research note · 29 December 2026 · AI-generated draft for independent review*

Let $a_n$ count involutions of length $n$ avoiding $4321$ and $4231$, and put $F(x)=\sum_{n\ge0} a_n x^n$. A comment on [OEIS A399659](https://oeis.org/A399659) reports a numerical prediction of two leading poles from Anthony Guttmann. This note verifies the pole structure, sharpens the growth constants and corrects the normalization of the coefficient estimates.

**Theorem.** On the closed disk $|x|\le70/149$ the generating function has exactly two poles. Both are simple and positive. For $\mu_i$ equal to their reciprocals in decreasing order,

$$
\boxed{\displaystyle
a_n=C_1\mu_1^n+C_2\mu_2^n+
O\!\left((149/70)^n\right).}
$$

The displayed decimal prefixes below are certified. Each number lies strictly between the displayed value and that value plus one unit in its last place.

| $i$ | Growth constant $\mu_i$ | Coefficient amplitude $C_i$ | Negative residue $C_i/\mu_i$ |
|:--:|---:|---:|---:|
| 1 | 2.34823756277364415252 | 0.16242815939391331231 | 0.06917024153299876370 |
| 2 | 2.14809855321658414862 | 0.02991086158223806402 | 0.01392434324647220783 |

The OEIS estimates $0.06917024$ and $0.014$ agree to the quoted precision with the final column. The difference matters because a term $A/(\mu^{-1}-x)$ contributes $A\mu^{n+1}$ to $[x^n]F$. The entry's second growth estimate $2.1484$ is also slightly high.

## 1. Keep the infinite tail

We start from [Barnabei, Castronuovo and Silimbani, Corollary 8.19](https://arxiv.org/html/2609.39952v1#S8). With $x=s/(1+s^2)$ and $s(0)=0$, their continued fraction is

$$
F(x(s))=\frac{1-s^4}{B_0-\dfrac{s^6}{B_1-\dfrac{s^{10}}{B_2-\cdots}}},
\quad B_0=1-s-s^2,\quad
B_j=(1-s^2)^2-s^{2j+1}(1+s^2)\quad (j\ge1).
$$

Let $r=7/10$ and write $H_j=1/(B_j-s^{4j+6}H_{j+1})$ for the reciprocal tail. For $j\ge7$ the $H_j$ are analytic on a neighborhood of $|s|\le r$ and bounded in modulus by $5$. Here is a direct estimate. On levels $m\ge j$ give loops weight $s^{2m+1}(1+s^2)/(1-s^2)^2$ and either neighboring step weight $s^{2m+2}/(1-s^2)^2$. The excursion series from $j$ staying at or above $j$, divided by $(1-s^2)^2$, gives $H_j$ by first returns. The absolute sum of the weights leaving any state is at most

$$
\frac{r^{15}(1+r)^2}{(1-r^2)^2}<1.
$$

Summing over walk lengths bounds $|H_j|$ by

$$
\frac{1}{(1-r^2)^2-r^{15}(1+r)^2}<5 .
$$

Both inequalities are strict, so the argument works on a slightly larger disk as well.

For $\ell=0,1$ define continuants by

$$
K_{\ell,\ell-1}=1,\qquad K_{\ell,\ell}=B_\ell,\qquad
K_{\ell,j}=B_j K_{\ell,j-1}-s^{4j+2}K_{\ell,j-2}\quad(j>\ell).
$$

These are tridiagonal determinants with diagonal $B_\ell,\ldots,B_j$ and off-diagonal entries $-s^{2m+3}$ between $m$ and $m+1$. Eliminate the exact tail after level $6$. Then

$$
D=K_{0,6}-s^{30}H_7 K_{0,5},\qquad
T=K_{1,6}-s^{30}H_7 K_{1,5},\qquad
F(x(s))=(1-s^4)\frac{T}{D}.
\tag{1}
$$

This supplies a meromorphic continuation. No tail is discarded.

## 2. Exclude competing complex poles

The following finite integer calculation gives a certificate for Rouché's theorem. For a polynomial $P=\sum p_j s^j$ put $\|P\|_r=\sum |p_j|r^j$. Set $M=256$, $K=K_{0,6}$ and $b_i=[s^i]1/K$. Since $K(0)=1$ the $b_i$ are integers obtained by one triangular recurrence. Form the quadratic $A=a+d s+e s^2$ with

$$
\begin{aligned}
a&=b_M^2-b_{M-1}b_{M+1},\\
d&=b_{M-1}b_{M+2}-b_M b_{M+1},\\
e&=b_{M+1}^2-b_M b_{M+2}.
\end{aligned}
$$

Reverse all three signs if necessary to make $a>0$. Let $W$ be the Taylor polynomial of $A/K$ through degree $M$. This choice also kills the next two coefficients of $A/K$. The purpose of $W$ is to make the product $WD$ close to a quadratic on the entire circle.

The function `rouche()` in [certify_poles.py](certify_poles.py) checks the following inequalities by integer and rational arithmetic, with the formulas above giving a short recipe to reproduce them independently.

$$
\begin{aligned}
a,e&>0,\qquad 0<-d<2re,\qquad d^2>4ae,\\
A(r)/a&>0.0066,\\
\|WK-A\|_r/a&<0.00017,\\
5r^{30}\|W K_{0,5}\|_r/a&<0.002.
\end{aligned}
$$

The two roots of $A$ are positive and strictly less than $r$, since their midpoint is below $r$ and $A(r)>0$. Thus $|A(s)|\ge A(r)$ on $|s|=r$ by applying the triangle inequality to each linear factor. The two error bounds and (1) give $|WD-A|<|A|$ there. Rouché's theorem gives exactly two zeros of $WD$ inside, counted with multiplicity, and no boundary zeros. Consequently $D$ has **at most two** zeros in the closed disk. This argument needs no assumption about the zeros of the multiplier $W$.

## 3. Locate the two poles and compute their amplitudes

The same script checks opposite signs of $D$ at the endpoints of each of the following intervals of width $10^{-30}$. The table lists their left endpoints.

| $i$ | Lower endpoint for $s_i$ |
|:--:|---:|
| 1 | 0.558850618058606230215533616158 |
| 2 | 0.682154075587922981561808890476 |

For clarity, the finite calculation starts at level $13$ with $|H_{13}|\le5$ and $|H'_{13}|\le300$. The derivative bound follows by Cauchy's estimate since both intervals lie below $0.683$ and $5/(0.7-0.683)<300$. For $j=12,\ldots,7$, put $k=4j+6$ and use

$$
H_j=\frac{1}{B_j-s^kH_{j+1}},\qquad
H'_j=H_j^2\left(k s^{k-1}H_{j+1}+s^k H'_{j+1}-B'_j\right).
$$

The program evaluates (1) and its derivative with intervals whose endpoints are integer multiples of $10^{-60}$. Every product and reciprocal rounds outwards, and division by an interval containing zero raises an error. The two sign changes, together with the preceding zero count, prove that each interval contains one simple zero and that there are no others. Evaluating on the entire intervals certifies the prefixes in the theorem from

$$
\mu_i=s_i+\frac1{s_i},\qquad
C_i=-\frac{(1-s_i^2)^2 T(s_i)}{s_i D'(s_i)}.
$$

The second formula follows by multiplying the residue of (1) in $s$ by $x'(s_i)$ and then by $-1/x(s_i)$. In particular $C_i>0$, ruling out any numerator cancellation.

The inverse $s(x)=(1-\sqrt{1-4x^2})/(2x)$ is analytic for $|x|<1/2$ with nonnegative coefficients. Thus $|x|\le70/149$ implies $|s(x)|\le s(70/149)=7/10$. On the real interval $[0,7/10]$ the map $x(s)$ is strictly increasing. It follows that the only poles of $F$ in the stated disk are $x_i=1/\mu_i$. After subtracting the two terms $C_i/(1-\mu_i x)$, the remainder is analytic on a neighborhood of that disk. Cauchy's coefficient bound gives the theorem. $\square$

## 4. Independent numerical check

Counting the original paths by height and the number of down steps still owed gives the following decimal prefixes independently of the continued-fraction evaluation. These checks illustrate convergence and play no role in the proof.

| $n$ | $a_n/\mu_1^n$ | $(a_n-C_1\mu_1^n)/\mu_2^n$ |
|---:|---:|---:|
| 40 | 0.16351034 | 0.03817815 |
| 100 | 0.16243234 | 0.03094736 |
| 220 | 0.16242815 | 0.02994553 |

Run `python certify_poles.py` with Python 3. A second script, `compare_terms.py`, computes each coefficient from length 0 through 220 both by counting open arcs and by formal inversion of the continued fraction followed by Lagrange inversion. All 221 values agree, including the 33 published initial terms. The file `A399659-0-220.txt` lists these values. The proof certificate and the independent path counts use only the standard library. The source formula, prediction and [related combinatorial proof](PAPER.md) are distinguished above. No publication priority or external review is claimed.
