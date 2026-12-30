# A fixed local drop at a high maximum

Research note · 29 December 2026 · AI-generated draft for review

Use the notation and hypotheses of [Lemma G3](GAUSSIAN.md). Write $I_*=[r,b-r]$, $I=I_*\cap\mathbb Z$ and $w=h+k\asymp\sqrt n$. Use continuous bridge realizations between the indicated samples.

**Lemma F.** For each fixed $C_5$ there are constants $A<\infty$ and $p_0>0$ such that, uniformly in the allowed data for large $n$, with probability at least $p_0$ the first maximizing slot $\tau$ of $S$ on $I$ satisfies
$$
 S(\tau)\ge m_x+C_5\sqrt b,\qquad
 S(\tau)-S(\tau')\le A\sqrt w
 \quad\text{for every }\tau'=\tau\pm w\text{ in } I.
\tag{F}
$$
At least one such neighbor exists since $b-2r>2w$. By the two-slot argument of Lemma G2, on this event a win by this block gives conditional expected gain at least $c\sqrt w$ from the independent noise.

## 1. Oscillations near an ordinary maximum

Let $X^*=\max_{I_*}X$. Partition $I_*$ into cells of length $w$ with a possibly shorter last cell. Enlarge each cell by $2w$ at either end to $[u,v]\subset[0,b]$. Put $U$ equal to the largest oscillation on $[u,v]$ of $X$ or any coordinate of $P,Q$, divided by $\sqrt w$. Here oscillation means maximum minus minimum.

For any fixed $K\ge0$ and $z\ge1$ we claim
$$
 \Pr\{\text{some cell contains } t\text{ with } X(t)\ge X^*-K\sqrt w
       \text{ and has } U>z\}\le C_K e^{-c z^2}.
\tag{F1}
$$
The same bound applies to an ordinary copy of $X$ with just its own oscillation. For a fixed cell, $\Pr(U>z)\le C e^{-cz^2}$ by Brownian reflection on an interval of length at most $5w$ and the linear correction representing a bridge. The deterministic variation there is $O(w\log n/\sqrt b)=o(\sqrt w)$.

<!-- page -->

## 2. Integrating the exterior constraints

For a cell put $a=(u-r)_+$ and $a'=(b-r-v)_+$. When $a>0$ define $Z=|X(u)-X(r)|/\sqrt a$, otherwise $Z=0$. Define $Z'$ analogously at the right. These variables have uniformly bounded moments of every fixed order by the scalar bridge law and $|m_y-m_x|=O(\sqrt b)$.

Condition on the vector paths throughout $[u,v]$ and their values at $r,b-r$. If the cell contains a qualifying point, the left exterior path over $[r,u]$, when present, must stay below $X(u)+D$ where $D=(K+U)\sqrt w$. The right path must stay below $X(v)+D$. Conditional on the observations these pieces are independent scalar bridges of variance rate $4/d$, by the bridge Markov property. Reflection bounds the left probability for $a>0$ by
$$
 \min\left(1,\frac{2D(D+Z\sqrt a)}{(4/d)a}\right)
 \le C\sqrt{\frac{w}{a\vee w}}\,(1+K+U+Z)^2 .
$$
The rightmost bound also holds for a missing piece. Apply the corresponding right bound, multiply and average with the indicator of $U>z$. Cauchy–Schwarz and the uniform moment bounds give a per-cell probability at most
$$
 C_K e^{-cz^2}\frac{w}{\sqrt{(a\vee w)(a'\vee w)}}.
$$
For cell $j$ among $N$ cells numbered from one, the fraction is at most $C/\sqrt{j(N+1-j)}$. These bounds sum to a constant times $C_K e^{-cz^2}$, proving (F1).

Let $S^*=\max_I S$. Take a continuous maximizer of $X$ and round to a nearest slot of $I$. That slot and both its shifted arguments are in the enlarged cell of the maximizer. Thus $S^*\ge X^*-4\sqrt w\,U$ for that cell. Integrating (F1) with $K=0$ gives
$$
 \mathbb E S^*\ge\mathbb E X^*-C\sqrt w .
\tag{F2}
$$

<!-- page -->

## 3. Transfer to the shifted maximum

Put $Y=S+R$, $Y^*=\max_I Y$. By Lemma G1 there is an ordinary bridge copy $\widehat X$ with $\mathbb E\max_I|Y-\widehat X|=o(\sqrt w)$. In particular $\mathbb E Y^*\le\mathbb E X^*+o(\sqrt w)$. The slot $\tau$ is chosen from $S$ alone, before the independent noise is added. Hence (F2) yields
$$
 0\le\mathbb E[Y^*-Y(\tau)]=\mathbb E Y^*-\mathbb E S^*
 \le C\sqrt w .
$$

There is a fixed $\rho>0$ such that $S^*\ge m_x+C_5\sqrt b$ with probability at least $\rho$. At the middle slot the mean of $S$ differs from $m_x$ by $O(\sqrt b)$ and the independent $P$ contrast alone supplies variance at least $cb$.

By Markov's inequality choose fixed $K$ so that $Y^*-Y(\tau)\le K\sqrt w$ except with probability $\rho/8$. Except with probability $o(1)$ the coupling error is at most $\sqrt w$ and the continuous maximum of $\widehat X$ on $I_*$ exceeds its slot maximum by at most $\sqrt w$. The latter follows by reflection on unit intervals and a union bound. Thus $\widehat X(\tau)$ is within $(K+3)\sqrt w$ of its continuous maximum on these events. By (F1) choose fixed $z$ so that, with additional failure probability at most $\rho/8$, its drops to either available neighbor are at most $z\sqrt w$.

Conditional on $S$, each $R(\tau')-R(\tau)$ is centered normal of variance $2w/d^2$. Choose fixed $z'$ so that both absolute differences are bounded by $z'\sqrt w$ except with probability $\rho/8$. Intersecting these events by a union bound proves (F) with $A=z+2+z'$ and $p_0=\rho/2$. No independence between $\widehat X$ and the chosen slot is required. The conclusion (F) concerns $S$ alone. In using it one conditions only on this event, without the auxiliary restrictions on $R$ or $\widehat X$ used to prove its probability. $\square$

**Provenance.** This AI-generated proof draft has not been externally peer reviewed or formally verified.
