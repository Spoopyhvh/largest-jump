# A Gaussian bridge for a uniformly shuffled multiset

Research note · 29 December 2026 · AI-generated draft for review

Fix $d$, $C$ and $\gamma>0$. Let $n^\gamma\le b\le n$, $\ell=\log n$, and let nonnegative integers $m_1,\ldots,m_d$ satisfy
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

**Provenance.** This AI-generated proof draft has not been externally peer reviewed or formally verified.

<!-- page -->

## 1. Exponential spacings and a Brownian clock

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
\sup_{\substack{t,v\in[0,2b]\\ |t-v|\le s_b\ell}}|W(t)-W(v)|\le R .
\tag{1}
$$
For the clocks truncate each duration at $\ell^6$. The probability of any truncation and the total change in means are at most $K e^{-c\ell^2}$ by the tail bound. The truncated variances are bounded. Bernstein's inequality and a union bound give the first estimate since $s_b^2/(b+\ell^6s_b)\asymp\ell^2$. For the other two estimates apply Brownian reflection and the Gaussian tail bound. For the modulus cover the time axis by intervals of length $2s_b\ell$ starting at multiples of $s_b\ell$, and bound the deviation from each left endpoint by $R/2$. Here $R^2/(s_b\ell)=\ell^2$.

<!-- page -->

## 2. Sorting and merging the letters

Use independent copies of this construction for each letter. For one letter write $m=m_a$, $S_k=\sum_{i=1}^k E_i$, $S_0=0$, and $U_k=S_k/S_{m+1}$. The $m$ interior values are the ordered sample of $m$ independent uniform labels on $[0,1]$. Indeed the change of variables from the exponentials to the total $z$ and the ordered fractions gives density $e^{-z}z^m$ on their product domain, constant in the fractions. Merging all the labels in increasing order and recording their letters therefore gives the required uniform word.

On (1), $S_k=k+W(k)+O(R)$ uniformly for $k\le m+1$. In particular $S_{m+1}=m+W(m)+O(R)$. As $m\asymp b$, division gives, for $0\le k\le m$,
$$
mU_k=k+D(k/m)+O(R),\qquad D(t)=W(mt)-tW(m).
$$
The quadratic error is $O(s_b^2/m)=O(\ell^2)$. At the sentinel $U_{m+1}=1$ the same formula holds with $k$ on the right replaced by $m$.

Let $C_a(t)$ count this letter's labels at most $t$. If $k=C_a(t)$ then $U_k\le t\le U_{k+1}$, whence $|k-mt|=O(s_b)$. In both bounding formulas we may replace the argument of $D$ by $t$ at cost $O(R)$ by (1). In fact any argument change of $O(s_b/b)$ costs $O(R)$, since the Brownian time change is $O(s_b)$ and the linear correction is $O(\ell^2)$. Thus, writing $B_a=-D/\sqrt m$ for the independent standard Brownian bridges,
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
