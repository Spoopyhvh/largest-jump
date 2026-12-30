# Comparing two groups of pendant paths

*Companion lemma · 29 December 2026 · AI-generated proof draft for review*

This note supplies a coefficient comparison for the [unimodality argument](root-unimodality.md) concerning [Mukherjee and Ray, Problem 6.6](https://arxiv.org/pdf/2611.10985v4#page=23). It applies to arbitrary positive path lengths and arbitrary sizes of the two groups.

## 1. The paired comparison

Write $H_a=1+t+\cdots+t^{a-1}$ for $a\ge1$. Here the index counts the number of terms. In a nonempty list $I$ of arm lengths put
$$
 A_I=\prod_{a\in I} H_a,\quad
 K_I=\sum_{a\in I} A_{I-a},\quad B_I=\sum_{a\in I} t^a A_{I-a},
 \quad F_I=A_I+B_I .
$$
The notation $I-a$ deletes just the chosen occurrence, so equal lengths are counted with multiplicity. Use the empty product convention. The polynomial $F_I$ counts ways to omit a suffix of each arm, allowing at most one whole arm to be omitted.

Take two nonempty lists $I,J$. Put $F=F_I F_J$, $C=F_{I\cup J}$, with union interpreted as concatenation, and $D=1-t$. Write $X_k$ for the coefficient of $t^k$ in $X$.

**Paired lemma.** The sequence $(DC)_k/F_k$ is nonincreasing on the whole support of $F$. Equivalently the coefficients of
$$
 R=B_I B_J+t C
$$
divided by the corresponding coefficients of $F$ are nondecreasing. Indeed $F=C+B_I B_J$ and $F-R=DC$.

Call $X\preceq Y$ when two nonnegative coefficient lists satisfy $X_iY_j\ge X_jY_i$ for every $i<j$. This means that $Y$ lies farther to the right in likelihood-ratio order. We use sequences positive on an interval and zero elsewhere. For such sequences the comparison is transitive. To see this, the two ends of the supports move weakly right, and on their common interval one multiplies the ratio inequalities. One can add comparisons with a common side using nonnegative weights.

<!-- page -->

## 2. A single list

Multiplication of both sides of a comparison by a log-concave polynomial with interval support preserves the comparison. Indeed, in the new cross difference the coefficient multiplying $X_u Y_v-X_v Y_u$ for $u<v$ is
$$
 L_{i-u}L_{j-v}-L_{i-v}L_{j-u}\ge0,\qquad i<j,
$$
where $L$ is the common multiplier. The inner indices are closer together with the same sum. This follows from the decreasing ratios of consecutive positive coefficients. The same argument gives closure of log-concavity under convolution, by comparing a polynomial with its one-step shift.

Each $A_I$ is log-concave. Each $F_I$ is also log-concave with interval support. For one arm this is a list of ones. For two arms it is the product $H_{a+1}H_{b+1}$ with its final coefficient removed. For at least three arms the center of a star with these subdivided edges is required in a connected zero forcing set. Otherwise a set in one arm cannot force two remaining arms. The nonempty prefixes can be extended and at most one arm can start empty. Thus $F_I$ is the reversal of the connected zero forcing polynomial of that tree, ignoring zero padding. Apply [Mukherjee and Ray, Theorem 4.1 and Corollary 4.2](https://arxiv.org/pdf/2611.10985v4#page=8).

For a list of size $m$, abbreviate its polynomials by $A,B,F_I,K$. With reversal taken in degree $\deg A+1$,
$$
 F_I^*=tA+K=F_I+(m-1)DA.
$$
This follows from symmetry of each $H_a$ and $K-B=mDA$.

**Single-list comparison.** The signed coefficient ratios of $DA$ to either $F_I$ or $F_I^*$ are nonincreasing. On the initial range where $(DA)_k\ge0$,
$$
 \frac{(DA)_k}{(F_I)_k}
 =\left(1-\frac{A_{k-1}}{A_k}\right)\frac{A_k}{(F_I)_k}.
$$
Both factors are nonnegative and nonincreasing. For the second, $A\preceq B$ follows term by term from $H_a\preceq t^a$. For the denominator $F_I^*$ transform a ratio $u$ by $u/(1+(m-1)u)$, an increasing function here. Reversal changes $DA$ to $-DA$ and exchanges the denominators, proving the result also on the negative range.

<!-- page -->

## 3. Removing the longest arm

Write $U=A_I A_J$. Use the reversal $C^*$ of $C$ in degree $\deg U+1$. Let $P$ denote the positive part of $DC^*$, obtained by replacing negative coefficients by zeros. Log-concavity makes its positive support an initial interval. For any two distinct arm occurrences $a,b$ of the combined list, we claim
$$
 P\preceq t^a U_{-a,-b}, \tag{1}
$$
where the indicated factors have been removed from the product.

Choose a longest arm $s$ of the combined list and write $U_0,K_0$ for the $A,K$ of the remaining list. Directly,
$$
 C^*=H_s(t U_0+K_0)+U_0,
 \qquad DC^*=(U_0+K_0)-t^s(tU_0+K_0).
$$
Put $V=U_0+K_0$ and $W=tU_0+K_0$. As $V=W+DU_0$, the single-list comparison gives $V\preceq W$. Also $W\preceq t^s W$ by log-concavity. Hence $(t^sW)_k/V_k$ increases on the support of $V$. Truncating $1-(t^sW)_k/V_k$ below at zero proves $P\preceq V$.

Each summand of $K_0$ is obtained by replacing one factor $H_c$ of $U_0$ by $1$, so $V\preceq U_0$. It remains to compare $U_0$ to the right side in (1).

* If $s$ is the occurrence $a$ or $b$, then $U_0$ is $U_{-a,-b}$ times the other factor. That factor ends strictly before degree $a$, since its length is at most $a$ in either case.
* Otherwise cancel the common factors for the purpose of the comparison. We have $H_aH_b\preceq t^aH_b\preceq t^aH_s$ since $b\le s$. Restoring the common log-concave factors preserves the comparison.

This proves (1). In particular it applies separately to every term of $B_I K_J$ and $K_I B_J$. This step allows a large imbalance between the lengths of the two paths.

<!-- page -->

## 4. The two signs of the difference

For the nonnegative range of $DC$, we need $C_k/F_k$ nonincreasing. The individual ratios of $B_I$ to $F_I$ and $B_J$ to $F_J$ increase by §2. Their product, averaged over $i+j=k$ with weights $(F_I)_i(F_J)_j/F_k$, gives $(B_I B_J)_k/F_k$. This average increases by the following elementary coupling.

As $k$ increases by one, the distribution of $i$ moves to the right. Indeed its weights have an increasing likelihood ratio by log-concavity of $F_J$, and summing the cross inequalities across any cutoff gives stochastic order. The same holds for $j$. The latter statement also says the new $i$ is stochastically at most the old $i$ plus one. Use the same uniform quantile for both $i$ values. Then $i$ increases by zero or one, so neither coordinate decreases. Thus the average increases as required and $C_k/F_k=1-(B_I B_J)_k/F_k$ decreases. As in §2, multiply this ratio by $1-C_{k-1}/C_k$, nonnegative and nonincreasing in the range at issue.

**Reversal.**

For the negative range reverse in degree $\deg F=\deg U+2$. Then $DC$ becomes $-DC^*$ and $F$ becomes $F_I^* F_J^*$. It is enough to show $P\preceq F_I^* F_J^*$. Put $m=|I|$, $n=|J|$, $h=mn/(m+n)$. Expansion using $K_I-B_I=mDA_I$ and its counterpart gives
$$
 F_I^*F_J^*-hDC^*
 =t(C^*-hDU)+\frac n{m+n}B_I K_J
              +\frac m{m+n}K_I B_J. \tag{2}
$$
The polynomial $C^*-hDU$ is nonnegative since it is a convex combination of $C^*$ and $C$, with $h\le m+n-1$. By the single-list comparison it lies to the right of $C^*$. Using log-concavity and then shifting both sides gives
$$
 P\preceq C^*\preceq t C^*\preceq t(C^*-hDU).
$$
The first comparison follows by taking the positive part of $1-C^*_{k-1}/C^*_k$. Equation (1) handles the other terms of (2). On the positive support of $P$, adding back $hDC^*=hP$ preserves the comparison. Beyond it the desired cross inequalities follow from nonnegativity of $F_I^*F_J^*$. This proves the paired lemma. $\square$

**Checks.** The accompanying program [verify_pairs.py](verify_pairs.py) checks the signed coefficient ratios, the reversal identity and the decomposition (2) with integer arithmetic. It includes repeated lengths and groups of unequal sizes. These tests are separate from the proof.

**Scope.** This is an AI-generated proof draft without external peer review or formal verification. Its role is the comparison at the two ends of a gap. The separate graph argument specifies the class of graphs covered.

