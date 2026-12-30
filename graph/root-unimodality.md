# A root criterion for unimodality on unicyclic graphs

*Research note · 29 December 2026 · AI-generated draft for independent review*

## Result

For a connected simple unicyclic graph, the **root** of each tree left after deleting the cycle edges is its cycle vertex. A root is **bare** if its tree is trivial, **removable** if its tree is a nontrivial path with the root at one end, and **fixed** otherwise. A **path arm** of a vertex starts with a child and consists of the entire descendant tree at that child, which must be a path starting at the child. Its length counts the vertices beyond the parent. A root is **light** if it has at most one path arm. It can still have any number of branching subtrees.

**Theorem.** The connected zero forcing polynomial is unimodal under any of the following hypotheses.

1. There are no removable roots.
2. There is one removable root and at most one fixed root.
3. There is one removable root $w$ and at least two fixed roots. In some orientation let $u$ and $v$ be the preceding and following fixed roots around $w$, and let $e$ be the distance from $w$ to $v$ in that orientation. Require that $u$ immediately precedes $w$, that $u$ is light, or that every path arm of $u$ has length at most $e$. It suffices for one of these conditions to hold.

The first case includes every graph for which each nontrivial rooted attachment has a branching vertex, possibly the root itself. It allows arbitrarily long gaps, unequal arms and unrestricted branching away from the cycle.

This is a partial answer to the unimodality question in [Mukherjee and Ray, Problem 6.6](https://arxiv.org/pdf/2611.10985v4#page=23). We use the two rooted states and the cycle obstruction described in the [TrureTuring enumeration](https://the-omega-institute.github.io/trureturing-mdbook/Problems/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial.html). We include the details needed here. No publication priority is claimed.

## 1. Omitted vertices and the rooted factors

Count omitted vertices by a variable $t$. Reversing the coefficient list does not affect unimodality. A set of initially blue vertices must induce a connected subgraph. A blue vertex can color a white neighbor only when that is its sole white neighbor.

At least two cycle vertices must be initially blue. Otherwise connectivity confines all initial colors to one attached tree, and the first blue cycle vertex cannot start coloring its two white cycle neighbors. Thus within any attached tree, every initially blue vertex has all its ancestors initially blue. A missing child means that its entire descendant tree is white. Only the parent can start coloring this subtree. The subtree has to be a path starting at the child, as the first branching point would be unable to continue. Also no initially blue vertex can have two missing children. This proves that every fixed root must be selected and that every branching vertex away from the cycle is selected as well.

At a selected vertex with path arm lengths $a_1,\ldots,a_m$, let $H_j=1+t+\cdots+t^j$ and write
$$
 A=\prod_i H_{a_i-1},\qquad
 B=\sum_i t^{a_i}\prod_{h\ne i}H_{a_h-1},\qquad F=A+B.
$$
These factors count, respectively, the possibilities with no completely missing arm, with exactly one, and their union. All partially selected arms are initial segments. At $m=0$ use $A=F=1,B=0$. At $m=1$ we get $F=H_{a_1}$. For two arms $F=H_{a_1}H_{a_2}-t^{a_1+a_2}$. Every $F$ is log-concave with no internal zeros. The cases $m\le2$ follow directly, and for $m\ge3$ this is the reversed starlike-tree formula of [Mukherjee and Ray, §4](https://arxiv.org/pdf/2611.10985v4#page=9), since the center must be selected.

The factors at branching vertices away from the cycle are independent of what happens on the cycle. Once the cycle is colored every remaining omitted path can be forced from its parent or from the last selected vertex on the path. For now suppress all these independent factors. We put them back in §5.

## 2. Comparing coefficients

For a polynomial $P$, write $P_i=[t^i]P$. When $F$ is positive on its support $0,\ldots,M$, say that $P$ is **higher** than $F$ if $P_i/F_i$ is nondecreasing there, with $P$ a polynomial with nonnegative coefficients. This is the likelihood-ratio order, allowing $P$ to extend past $M$. Sums preserve this comparison with a common denominator.

We record three elementary rules.

1. For a log-concave $F$ with no internal zeros, a later shift of $F$ is higher than an earlier shift. The corresponding cross-product inequalities follow by multiplying the adjacent ratio inequalities for $F$. In particular $t^jF$ is higher than $F$ for $j\ge0$.
2. Suppose $P$ is higher than $F$ and $Q$ higher than $G$, with $F,G$ log-concave and positive between degree zero and their degrees. Then $PQ$ is higher than $FG$.
3. Log-concavity with no internal zeros is preserved by products. Multiplying a unimodal polynomial by such a log-concave one preserves unimodality.

Here are proofs of the last two rules. For Rule 2 first restrict the numerators to the respective denominator supports. At rank $k$, choose $i+j=k$ with weights $F_iG_j$. The ratio $(PQ)_k/(FG)_k$ is the mean of $(P_i/F_i)(Q_j/G_j)$. As $k$ increases by one the distribution of $i$ moves stochastically upwards. Indeed the new weights relative to the old ones increase in $i$ by log-concavity of $G$, with any new point at the upper end. Normalization therefore decreases each lower-tail probability. The same holds for $j$. Using the same uniform quantile for $i$ at the two ranks gives $i_k\le i_{k+1}\le i_k+1$, the second inequality by the assertion for $j$. Both coordinates thus increase weakly and the mean increases weakly. An extra monomial $t^u$ in $P$ with $u>\deg F$ contributes a multiple of $t^uQ$. On the denominator support from $u$ onward, compare this first to $t^uG$, then compare $t^uG$ to $FG$ by Rule 1 applied to each shift in $FG$. Below $u$ the added term vanishes. The argument for extra terms of $Q$ is identical, and products of two extra terms start above $\deg(FG)$.

For Rule 3 the matrix with entries $F_{i-j}$, taking coefficients outside the support to be zero, has all two-row, two-column minors nonnegative by Rule 1. These matrices multiply by convolution and the two-row Cauchy–Binet formula preserves nonnegativity of the minors. This proves the product assertion. The first differences of a unimodal list split into a positive part followed by a negative part. Convolution of both parts in absolute value by $F$ gives two nonnegative lists whose later part is higher in the cross-product sense, again by summing the inequalities for shifts. Their difference can therefore change sign only from positive to negative. This proves the last assertion.

## 3. The factor at a blocked endpoint

A selected cycle root with a completely missing arm is called blocked. All other selected roots are free. Use subscripts on $A,B,F$ to identify a particular root. For any root the following polynomials are higher than $F$:
$$
 B,\qquad E=B+tA.
$$
Indeed $B_i/A_i$ is nondecreasing while $A_i>0$. Compare each summand of $B$ to $A$ by applying Rule 1 to the common product over all other arms. This gives the assertion for $B$.

For $E$, the case of no arms is immediate. For $m\ge1$ put $D=(1-t)A$, $M=\deg A+1$, and $P^*(t)=t^MP(1/t)$. Direct reversal gives
$$
 D^*=-D,\qquad F^*=tA+\sum_i A/H_{a_i-1}=F+(m-1)D.
$$
The last identity follows from $1-t^{a_i}=(1-t)H_{a_i-1}$. On the initial range where $D_k\ge0$ and $A_k>0$,
$$
 \frac{D_k}{F_k}=
 \frac{1-A_{k-1}/A_k}{1+B_k/A_k}
$$
is nonincreasing by log-concavity of $A$ and the comparison just proved. The remainder follows by reversal, since if $u=D_k/F_k\ge0$ then
$$
 D_{M-k}/F_{M-k}=-u/(1+(m-1)u).
$$
The nonnegative range precedes the negative one because $A$ is symmetric and log-concave. Consequently $E=F-D$ has the claimed property.

For a light root, $tA$ itself is higher than $F$, directly from the formula for zero or one arm. More generally, for two roots $u,v$ the polynomial
$$
 G_{uv}=B_uB_v+t(F_uF_v-B_uB_v)
       =tA_uF_v+B_uE_v \tag{1}
$$
is higher than $F_uF_v$. When one root is light, take it to be $u$ and apply Rule 2. When both have at least two arms this is the [paired-arm lemma](paired-arms.md), since $F_uF_v-G_{uv}=(1-t)(A_uA_v+B_uA_v+A_uB_v)$. In the companion lemma the subscript on $H$ is the number of terms, so its $H_a$ equals our $H_{a-1}$.

We will also need $B+t^e A$ higher than $F$ for every positive integer $e$. Suppose there is a longest arm of length $s$ and write $A_0$ for the product omitting that arm. Then $t^s A_0$ is higher than $F$. Indeed, on reversal at degree $M$ this asks that $F^*$ be higher than $A_0$. The term $tA$ and each term $A/H_{a_i-1}$ in $F^*$ are higher than $A_0$ by Rule 2, since replacing an interval of degrees $0,\ldots,a_i-1$ by the longer one $0,\ldots,s-1$ raises it in this order. In particular $t^eA$ is higher than $F$ whenever $e\ge s$ by Rule 1 and an expansion in shifts. For $1\le e<s$, write
$$
 F-(B+t^e A)=H_{e-1}A_0-t^s H_{e-1} A_0.
$$
The second term on the right is higher than $F$. The first has nonincreasing ratio to $F$ because it has nonincreasing ratio to $A=H_{s-1}A_0$ by Rule 2, and $A/F$ in coefficient ratios is nonincreasing. This proves the assertion. With no arms it follows directly.

## 4. The possible cycle gaps

Write $C$ for the cycle length and $F_{\rm all}=\prod_{u}F_u$ for the product over cycle roots. Fix an orientation. A full-cycle configuration chooses a term of each factor, remembering individual choices even when degrees agree. A proper connected cycle selection omits a single gap of consecutive vertices. Restore its missing roots and keep every off-cycle choice unchanged. This produces a full-cycle configuration. A removable root $w$ can be in the gap only if its arm is completely absent, the state $B_w$.

For each possible starting vertex $x$ of the gap, the permitted lengths in a given configuration form an interval $0,\ldots,L_x$. In fact shortening at the far end adds a vertex adjacent to the selected arc, and adding blue vertices preserves forcing. For the moment assume there are at least two fixed roots, so that at least two cycle vertices remain selected. Write $P_x$ for the sum over full-cycle configurations of $t^{L_x}$ times the weight of the configuration. In the formulas below multiply by $F$ for every root not displayed. We claim that every $P_x$ is higher than $F_{\rm all}$ except possibly at $x=w$.

If $x$ is fixed then $P_x=F_{\rm all}$. If $x$ is bare and the first occupied root reached is fixed, say $v$, let $d\ge1$ be its distance from $x$ and $u$ the root immediately before $x$. The gap may have length $d$ unless both endpoints $u,v$ are blocked, in which case only $d-1$ is possible as the maximum. Indeed either free endpoint can force through a bare gap, while two blocked endpoints cannot start. Thus $P_x=t^{d-1}G_{uv}$. Equation (1) and Rules 1–2 prove the claim here.

Now suppose the removable root $w$ exists, with arm length $a$. Use the orientation of case 3. Let $v$ be the following fixed root at distance $e\ge1$ from $w$. When $w$ is omitted it cannot force onward on the cycle because its arm is white. The bare vertices on each side must therefore be reached from their respective ends. If the left endpoint of a proposed gap containing $w$ is free, the possible extension from $w$ towards $v$, counting $w$ itself, has maximum-length enumerator
$$
 Q=\begin{cases}
 t F_v,&e=1,\\
 t^{e-1}E_v,&e\ge2 .
 \end{cases} \tag{2}
$$
For $e=1$ a force from the left reaches $w$ through any intervening bare vertices. For $e\ge2$ one can omit through the last bare vertex before $v$ only when $v$ is free, and one can always stop a vertex earlier. Hence $Q$ is higher than $F_v$.

If $x$ is bare and the next occupied root is $w$, let its distance be $d\ge1$ and let $u$ be the root immediately before $x$. If $u$ is fixed, the existence of this bare vertex excludes immediate adjacency on the left. Then
$$
 P_x=t^d A_w F_u F_v+
 t^{d-1} B_w\left(B_u F_v+tA_u Q\right). \tag{3}
$$
If the arm at $w$ is partially or fully selected, the gap stops just before $w$. If the arm is absent and $u$ blocked, a gap reaching just before $w$ has two blocked endpoints. A longer gap containing $w$ cannot be forced through the bare vertices on its left either. Thus the maximum is $d-1$. If $u$ is free use (2). The first term in (3) is higher than its denominator because $tA_w$ is higher than $F_w$. For the second term, $B_w$ is higher than $F_w$. When $u$ is light the bracket is higher than $F_uF_v$ by Rule 2. Otherwise the hypothesis gives $e$ at least the longest arm length of $u$. In that case $tA_u Q$ is either $t^2 A_u F_v$ when $e=1$, or $t^e A_u E_v$ when $e\ge2$, and §3 supplies the needed comparison.

Finally take $x=w$ and call its immediate predecessor $u$. If the arm is selected at all, the gap has length zero. Otherwise when $e\ge2$ the right-hand run of bare vertices must be forced from the right, and that side alone can also color $w$. When $e=1$ at least one of $u,v$ must be free to color $w$. Consequently
$$
 P_w=A_w F_uF_v+B_w R,\qquad
 R=\begin{cases}G_{uv},&e=1,\\ F_u Q,&e\ge2.\end{cases}
$$
In particular the second term is higher than its denominator. The first term will cancel in the next step.

### Fewer than two fixed roots

With one fixed root $v$ restrict all lengths to at most $C-2$. For a bare start with next occupied root $v$ the same rule applies unless its distance is $C-1$. In that exception the maximum is always $C-2$, with a bare last endpoint.

If $w$ exists, all starts between $v$ and $w$ with a bare predecessor still obey (3) with the predecessor bare. Indeed they leave both that predecessor and $v$ selected. For the bare start immediately after $v$, let $d$ be its distance to $w$, so $d+e=C-1$. If $w$ has its arm absent, a blocked $v$ makes the maximum $d-1$. A free $v$ makes the maximum $C-2$. When $e=1$ the selected endpoints are $v$ and $w$, and $v$ starts the force through the bare gap. When $e\ge2$ the other endpoint is bare and can start a force from the right. Thus the polynomial in this case is
$$
 t^d A_w F_v+t^{d-1} B_w(B_v+t^e A_v),
$$
which has the required comparison by §3. For $x=w$ with a bare predecessor the earlier formula holds. When the predecessor is $v$ itself, replace the formula for $P_w$ by $A_w F_v+B_w t^{C-2}F_v$ since the last bare endpoint can force all the way to $w$.

With no fixed roots a bare cycle gives the list $1,C,\ldots,C$ in omission order through degree $C-2$. If there is just the one root $w$ with arm length $a$, all bare starts before $w$ at distances $d\le C-2$ contribute $t^d A_w+t^{C-2}B_w$ each, the start at distance $C-1$ contributes $t^{C-2}F_w$, and $P_w=A_w+t^{C-2}B_w$. Indeed a gap may run through $w$ exactly when its arm is absent. Both directions are then available from the bare endpoints. This again leaves only the first term of $P_w$ to treat.

## 5. First differences

Let $Z$ count omissions with the off-cycle branching factors still suppressed. A gap of positive length has a unique start, whereas length zero occurs just once per full-cycle configuration. Summing the finite geometric progressions yields
$$
 (1-t)Z/t=t^{-1}F_{\rm all}+(C-1)F_{\rm all}-\sum_x P_x.
$$
If there is a removable root, combine the first term on the right with the first part of $P_w$. Since $F_w=H_a$ and $A_w=H_{a-1}$, their difference equals
$$
 t^{-1}F_{\rm all}/F_w.
$$
Its coefficients divided by those of $F_{\rm all}$ are nonincreasing, by comparing the shift by $-1$ of $F_{\rm all}/F_w$ to each of its shifts by $0,\ldots,a$ using Rule 1. Without a removable root the analogous assertion for $t^{-1}F_{\rm all}$ follows directly from log-concavity.

Thus on the support of $F_{\rm all}$, the coefficients of $(1-t)Z/t$ divided by the corresponding positive coefficients of $F_{\rm all}$ are nonincreasing. At degree $-1$ the difference is positive, and above that support every remaining term is nonpositive. The differences $Z_{k+1}-Z_k$ can therefore change sign only from positive to negative. The omitted branching factors preserve unimodality by Rule 3. Reversing the final list proves the theorem. $\square$

The argument leaves open graphs with several removable roots in general, as well as a single removable root separated on both sides from fixed roots with many long arms. This note is not peer reviewed or formally verified.

**Finite check.** Running [verify_roots.py](verify_roots.py) with `--through 11` checks all 4,519,530 nonempty subsets of 2,846 unlabelled unicyclic graphs of orders 3 to 11 by direct coloring. All the coefficient lists were unimodal. For the 2,157 graphs in the theorem’s scope, the gap lengths, coefficient ratios and full polynomials also passed independent checks.

