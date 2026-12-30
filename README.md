# The largest jump

> **Archive of the original ten papers.** The [current edition](https://github.com/Spoopyhvh/largest-jump) focuses on two standalone permutation papers. The original files below remain available under the [MIT License](LICENSE).

Mathematics sprint · 29 December 2026 · Research drafts for independent review

This repository presents proposed proofs for three questions about the largest gap between neighboring entries in a permutation. It also includes shorter notes on graph theory and generating functions. These drafts are open for independent review.

**[Read all ten papers (116-page PDF)](output/pdf/Complete-collection.pdf)** · [Main paper](output/pdf/Jump-problem.pdf) · [Four-page graph proof](output/pdf/One-cycle-graphs.pdf) · [Verification results](CHECKS.txt)

In the full collection, select **All ten papers** on page 1 to jump to the index on page 66. Page 3 lists the proofs for the permutation problem.

To try the puzzles, choose **Code → Download ZIP**, extract the folder and open [Explore.html](Explore.html) for the six-number puzzle or [Seven.html](Seven.html) for the graph coloring puzzle. Both work offline.

## Three questions about permutations

Arrange 1 to 6 so that no four numbers appear in increasing order, even with skips. Exactly 513 arrangements qualify. Of those, 111 keep all neighbors within three of one another. For instance, in **6 3 4 5 2 1** the largest jump is 3, and the longest increasing subsequence is 3, 4, 5.

[Scott Schubr, edition 4, §10, page 22](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22) asks what happens as the number of entries grows. The problem and the limiting distribution come from that [preprint](https://research.luminaryoddities.org/LO-2026-0648).

Choose a permutation of $1,\ldots,n$ uniformly among those with no increasing subsequence of length $d+1$, with $d\ge2$ fixed. Let $J_n$ be its largest absolute jump between adjacent entries. For a positive integer $m$, write $P=\Pr(J_n\le m)$ and $v=n/m^2$. The draft gives the following answers.

| Source question | Proposed result | Where to start |
|---|---|---|
| Conjecture 1 | $\log P\sim-\gamma v$ whenever $m,v\to\infty$, with $\gamma=\pi^2d^2(d^2-1)/3$. For $d=3$ this gives $\gamma=24\pi^2$. | [B, p. 4](bounded-jumps/PAPER.md) |
| Conjecture 2 | If also $v\sqrt{(\log m)/m}\to0$, then $P\sim K v^{(d^2-1)/2}e^{-\gamma v}$ with the exact constant stated on page 4. The first two conjectures were posed for $d\ge3$. | [B, p. 4](bounded-jumps/PAPER.md) |
| Question 3 | The largest absolute error over all jump limits between the fraction and $G_d(m/\sqrt{2dn})$ is bounded above and below by positive multiples of $n^{-1/4}$. Thus $\theta_d=1/4$ for every fixed $d\ge2$. | [A, p. 49](bounded-jumps/SHARP-RATE.md) |

The bounds for Question 3 leave open the existence of a limiting constant. All three results are asymptotic. They do not promise a particular accuracy at the sizes in the puzzle.

### Why a quarter power appears

The proof encodes a permutation by two sequences of colors. Matching the first occurrence of a color in one sequence to the first in the other, and similarly for the second and later occurrences, recovers the permutation. The numbers of copies seen so far typically differ by about $\sqrt n$. This makes a match look about $\sqrt n$ slots ahead or behind. Counts over that shorter distance fluctuate on the scale $\sqrt{\sqrt n}=n^{1/4}$. After dividing by the scale $\sqrt n$ of the jumps, this gives $n^{-1/4}$.

That reasoning suggests an exponent. The work in the proofs is to show that the fluctuations survive taking a maximum and averaging over permutations. The lower bound compares the expected maxima before and after adding an independent Gaussian fluctuation. The upper bound counts how often a walk comes close enough to the cutoff for a local fluctuation to change the outcome.

### Guide to the proof sources

Page numbers refer to [the main paper](output/pdf/Jump-problem.pdf). The Markdown files contain the mathematical source. Local links between notes also work in the PDF. Labels in square brackets refer to other notes in the set.

| Pages | File | Role |
|---|---|---|
| 4–15 | [B](bounded-jumps/PAPER.md) | Both tail conjectures, canonical matching, joins and walk estimates |
| 16–23 | [W](bounded-jumps/WINDOW-RATE.md) | Comparison across several scales and a first bound in the central range |
| 24–26 | [M](bounded-jumps/MULTISET.md) | Uniform shuffles with fixed color totals coupled to Gaussian bridges |
| 27–30 | [G](bounded-jumps/GAUSSIAN.md) | Two time shifts, the missing variance and a strict gain in the maximum |
| 31–45 | [Q](bounded-jumps/QUARTER-POWER.md) | Both bounds up to powers of the logarithm |
| 46–48 | [F](bounded-jumps/FIXED-DROP.md) | Control of fluctuations near a high maximum |
| 49–57 | [A](bounded-jumps/SHARP-RATE.md) | The final two-sided bound within constant factors |
| 58–66 | [D](bounded-jumps/DYCK-GAP.md) | An independent discrete lower bound for the exponent when $d=2$ |

## Reproduce the checks

Extract the entire archive. In its top-level directory, use Python 3.11 or later with assertions enabled. No extra packages, network access or GPU are required.

~~~text
python check_all.py --jumps
python check_all.py
~~~

The first command runs only the permutation checks. The second runs all the mathematical checks and certificates. The full local run is recorded in [CHECKS.txt](CHECKS.txt). Python 3.12 was used. The last decimal places in floating-point checks can vary by platform. The exact integer checks and the two finite certificates use integer or rational arithmetic.

The permutation checks cover every permutation through length 8, direct counts in a specified length-9 case, word matching, affine reflection, eigenvectors, bridge restrictions, covariance identities and the exponents in the error bounds. The explorer independently enumerates all permutations for each selected size from 3 to 8. These tests check finite statements. The general asymptotic conclusions require the proofs.

## Additional investigations

The following notes are independent of the jump problem. Each states its own assumptions and limitations.

* **[Graphs with one cycle](output/pdf/One-cycle-graphs.pdf)** · [Source](graph/unicyclic-extrema.md). For the last question of [Mukherjee and Ray, Problem 6.6](https://arxiv.org/pdf/2611.10985v4#page=23), the draft classifies all feasible positive vertex and leaf counts for which there is a least or greatest connected zero forcing polynomial. A [previous counterexample](https://github.com/the-omega-institute/trureturing/issues/30379#issuecomment-6877469887) already ruled out universal existence. A [separate result](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/) gives a general counting formula.
* **[Two leaves and one cycle](output/pdf/Two-leaf-graphs.pdf)** · [Source](graph/two-leaf-unimodality.md). For every such graph, the counts of winning sets first weakly increase and then weakly decrease as the size grows. This proves the two-leaf case of the unimodality question in [Problem 6.6](https://arxiv.org/pdf/2611.10985v4#page=23).
* **[Branching attachments](output/pdf/Branching-trees.pdf)** · [Source](graph/root-unimodality.md) · [Supporting lemma](output/pdf/Paired-arms.pdf) · [Lemma source](graph/paired-arms.md). A second proof covers all graphs in which every nontrivial attachment to the cycle branches, plus several cases with a single path attachment. The two notes use the same finite sums. One indexes them by degree and the other by number of terms. Direct checks give unimodality for all 2,846 one-cycle graphs through order 11. The proofs leave the general case open.
* **[All connected graphs](output/pdf/Connected-graphs.pdf)** · [Source](graph/connected-extrema.md). A classification for one precise version of [Problem 6.7(2)](https://arxiv.org/pdf/2611.10985v4#page=23), with both the order and leaf count fixed.
* **[Trees with a fixed number of leaves](output/pdf/Tree-residues.pdf)** · [Source](graph/residue-stability.md). [Conjecture 6.4](https://arxiv.org/pdf/2611.10985v4#page=23) for 6 through 33 leaves and every sufficiently large order, using a symbolic reduction and a finite certificate. The five-leaf case is prior work. General leaf counts remain outside this proof.
* **[Marked piles and involutions](output/pdf/Marked-piles.pdf)** · [Source](oeis/PAPER.md). A combinatorial derivation of the bivariate continued fraction requested in [Barnabei, Castronuovo and Silimbani, §9](https://arxiv.org/html/2609.39952v1#S9), with a fixed-point variable and a proof of non-D-finiteness at positive weights. The [unweighted case has prior work](https://lefttosolve.com/p/oeis-a399659).
* **[Two poles of A399659](output/pdf/Two-poles.pdf)** · [Source](oeis/TWO-POLES.md) · [221 exact terms](oeis/A399659-0-220.txt). A finite certificate locates the two leading poles and distinguishes residues from the constants multiplying the exponential terms in the [OEIS entry](https://oeis.org/A399659). The first multiplier starts with 0.16242815939391331231.
* **[Weighted powers](output/pdf/Weighted-powers.pdf)** · [Source](identities/WEIGHTED-POWERS.md). A rationality criterion for one family in [Stanley’s coefficient-count question](https://mathoverflow.net/questions/431075/a-conjectured-rational-generating-function). It deals with alternating ordinary and polynomially weighted powers of the same base. It leaves the general classification open.

## Acknowledgment

OpenAI Codex served as a research assistant.

