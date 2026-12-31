# Odd-primary homology of matching and chessboard complexes

[52-page manuscript](../../output/pdf/odd-primary-homology.pdf) · [Source](main.tex) · [Related work](../../docs/complete-graphs.md) · [Review](../../research/reviews/chessboard.md)

This is an AI-assisted research draft with internal checks and no external human peer review. The first question is about the homology of **all** matchings of a complete graph. On a board a vertex of the complex is a single square and its simplices are nonattacking rook placements. A matching of size $t$ has degree $t-1$. Coefficients are integral unless specified.

## Where to start

| Pages | Main result | Reading route |
|---|---|---|
| 1–11 | The bottom group and the action modulo three on complete graphs with at least twelve points | Theorems in §1, then the cuts, flow spaces and module arguments in §§2–5 |
| 12–18 | The exceptional 5-primary part at fourteen, and a joint cut criterion for odd primes | [Residue words](../../research/proofs/complete-five.md) and [the nonresidue test](../../research/proofs/complete-nonresidue.md) |
| 19–27 | Full group on the line $n=ph-r(r-1)$, $p=2r-1\ge5$ prime, $h=n-2t\ge r+1$ | [Proof](../../research/proofs/complete-uniform.md) and [review](../../research/reviews/complete-uniform.md) |
| 27–30 | Full primary group on the boards from Karasuma's Theorem C | [Initial theorem](../../research/proofs/chessboard-initial.md) |
| 31–38 | The first size for a fixed prime and fixed numbers of unused rows and columns | [Lower bound](chess-bound.tex), [one minimizer](chess-diagonal-short.tex), [two minimizers](chess-tie.tex), [outer range](chess-outer.tex) |
| 39–43 | Exact support in the stated range, split cuts, growth and residue restrictions | [Integral section](chess-support.tex), [equivariant comparison](chess-residues.tex), [complete graphs](ordinary-first-step.tex) |
| 44–46 | Actual wedge decompositions for [boards](chess-geometric.tex) and [complete graphs](ordinary-geometric.tex) | The two geometric arguments use patching, the nerve lemma and Freudenthal. They are independent of the module calculations. |
| 47–52 | Remaining questions, alternative arguments, verification and sources | Appendix B lists commands for independent tests. |

## The chessboard formula

Fix $x,y\ge2$. The board has $t+x$ rows and $t+y$ columns. For an odd prime $p\le x+y-1$, put

$$
T_p(x,y)=\min_{\substack{a+b=p-1\\a,b\ge1}}(bx+ay-ab).
$$

**[PROVED, internal review]** There is $p$-torsion in reduced degree $t-1$ exactly when $t\ge T_p(x,y)$. At equality the entire primary group is elementary abelian. Each minimizing pair supplies one simple module, with multiplicity one. For $t<xy$ the group is finite and no larger odd prime can occur. The theorem does not settle primes $p\ge x+y$ in the remaining range $t\ge xy$, or determine every primary multiplicity above the threshold.

Some resulting primary ranks at equality are shown below. The dimensions use the path formula, checked by two counts. These are not large boundary-matrix computations.

| Prime | Board | Degree | Ranks of the simple summands |
|---|---|---|---|
| 5 | $9\times11$ | 6 | 55 |
| 5 | $11\times11$ | 7 | 3,025 |
| 5 | $13\times14$ | 9 | 233 and 33,552 |
| 5 | $16\times16$ | 11 | 372,100 |
| 7 | $13\times17$ | 10 | 2,380 |
| 7 | $19\times19$ | 14 | 18,403,635,600 |

For $x=y=3$, $p=5$, a concrete consequence is that the square of side $11+w$ in degree $7+w$ has at least $3025\cdot3^w$ cyclic direct summands of order five. The first increase is stronger by the last calculation of §18.4.

## Reproduction

From the repository root run the following with Python 3.9 or newer and Tectonic 0.17.0.

~~~sh
make paper-complete
make check-complete check-boundary
make check-boundary-review
~~~

All these Python programs use the standard library. The first boundary check counts tableaux, and the last one verifies the signed chain identity directly on small matchings. The two review programs enumerate additional word paths and partitions. Appendix B also gives a separate C++17 verification. There is no dependence of the general proofs on the output of these programs. For the direct 7-primary computation at 23 points see the [standalone note](../../research/proofs/complete-seven.md).

The full-primary calculation uses prior constructions by Renji Karasuma. See the [source comparison](../../docs/complete-graphs.md) before making claims about originality. The two parts of [§7, question (6)](https://zenodo.org/records/25632758/files/odd_torsion_paper.pdf#page=17) concern the initial members of the families treated here.
