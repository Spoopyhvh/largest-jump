# The largest jump in a permutation

## Paper I · Bounded jumps beyond the critical window

**[Read the paper (PDF)](output/pdf/Conjectures-1-2.pdf)** · [Manuscript](papers/conjectures-1-2/paper.md) · [Finite checks](papers/conjectures-1-2/verify.py)

How many permutations remain if we limit both the length of an increasing subsequence and the distance between neighboring values? This paper gives a proposed proof of **Conjectures 1 and 2** in [Scott Schubr’s fourth edition, §10](https://research.luminaryoddities.org/LO-2026-0648/v/4/files/permutations_bounded_jumps_no_long_increasing_subsequence_ed4.pdf#page=22).

For fixed $d\ge 3$, choose a uniform permutation of $1,\ldots,n$ with no increasing subsequence of length $d+1$. Let $J_n$ be its largest absolute jump, $P_n(m)=\Pr(J_n\le m)$ and $v=n/m^2$.

* **Conjecture 1.** As $m$ and $v$ both tend to infinity, $\log P_n(m)\sim-\gamma_d v$, where $\gamma_d=\pi^2d^2(d^2-1)/3$.
* **Conjecture 2.** If also $v\sqrt{(\log m)/m}\to0$, then $P_n(m)\sim K_d v^{(d^2-1)/2}e^{-\gamma_d v}$. The first page gives $K_d$ and the uniform error estimate behind both conclusions.

## Paper II · Sharp convergence for the largest adjacent jump

**[Read the paper (PDF)](output/pdf/Question-3.pdf)** · [Manuscript](papers/question-3/paper.md) · [Checks](papers/question-3/)

**Question 3** asks how fast the distribution approaches Schubr’s limiting law $G_d$. The proposed answer for every fixed $d\ge 2$ is

$$
\sup_{m\ge1}\left|P_n(m)-G_d\left(\frac{m}{\sqrt{2dn}}\right)\right|\asymp_d n^{-1/4}.
$$

This paper can be read independently. Section 2 lists the scales and error terms. Sections 13–14 bound the probability that a jump and the width of the associated walk disagree at a threshold. Sections 15–22 prove the matching lower bound using a fixed drop near a maximum. The existence of a limiting constant remains open here.

## Reproducing the checks

Both papers are research drafts awaiting independent review. The finite checks test identities, counts and estimates used in the arguments. They cannot establish the asymptotic conclusions.

Run from the repository root with Python 3.11 or newer. The scripts use only the standard library.

~~~sh
python check_all.py --paper 1
python check_all.py --paper 2
python check_all.py
~~~

[Recorded output](CHECKS.txt) includes the exhaustive permutation checks and an exact rational check of the ten rows in Paper II’s error table. To verify the checkout in Git Bash or another shell with GNU Coreutils, run `sha256sum -c SHA256SUMS.txt`. Git preserves the stored bytes on Windows through [the repository attributes](.gitattributes).

For a small example, download the repository and open [Explore.html](Explore.html) locally. Of the 513 permutations of six numbers with no increasing subsequence of length four, 111 have largest jump at most three.

## Archive and license

The [archive branch](https://github.com/Spoopyhvh/largest-jump/tree/archive) preserves the earlier collection and its checks. The entire project is available under the [MIT License](LICENSE).

## Acknowledgment

OpenAI Codex served as a research assistant.

