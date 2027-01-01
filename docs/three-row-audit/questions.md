# Three formulations of the three-row question

Checked 1 January 2027 UTC. Throughout, $M_n$ uses all matchings of
the open Cartesian grid $P_3\square P_n$. Its vertices are grid edges.
The empty face is included. The space has no boundary identifications.

| Formulation | Quantifiers | Answer and evidence |
|---|---|---|
| [Chauhan, Sharma and Shukla, Conjecture 4.1, p. 22](https://arxiv.org/pdf/2609.27366v1#page=22) | For every $n\ge1$, all spheres in dimension $n-1$ | **No.** [SCOPE](https://github.com/SCOPE-Science/SCOPE2026/blob/f1e9bc437de5ae0bdb446ffca08fdf91d76280d7/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13) already refuted it at ten. The conjectured description holds exactly up to nine. |
| [MathDB, je01aed97bfe](https://mathdb.com/p/je01aed97bfe/wedge-of-spheres-conjecture-for-matching-complexes-of-3-n-gr) | For every $n\ge2$, a finite wedge with dimensions allowed to vary | **Yes.** [Theorem 1.1](../../output/pdf/three-row-matching-complexes.pdf) proves this even at $n=1$ and gives every dimension and multiplicity. |
| [Goyal, Shukla and Singh, Question 20, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25) | A closed formula for the three-row homotopy type | **An explicit finite sum.** [§5.1](../../paper/series.tex) and the [two binomial formulas](../../research/proofs/finite-multiplicities.md) use no recurrence. The [paper was retracted](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v28i4p16). Its erroneous formula is not used. |

The distinction already matters at ten. A wedge of 273 nine-spheres
and two ten-spheres satisfies the second description while disproving
the first. A mod-two computation showing a nonzero degree-ten group
is sufficient for the negative answer. It alone cannot establish
that the space splits into spheres. Even complete integral homology
does not generally identify attaching maps. The passage to spaces in
[§6](../../paper/geometry.tex) is indispensable.

## What the database establishes

We followed the public [topological combinatorics listing](https://mathdb.com/database?tag=topological-combinatorics)
to the individual record and followed its reference back to
[the September 2026 preprint](https://arxiv.org/abs/2609.27366).
The database includes positive integers $n\ge2$, a finite indexing
set and variable nonnegative sphere dimensions. The preprint's actual
Conjecture 4.1 specifies a common dimension. Cite the two statements
separately. The database entry is evidence of a publicly posed
question. We cannot attribute that precise wording to the preprint's
authors. The three-row case is also part of the broader
[Conjecture 21, p. 25](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p16/pdf#page=25)
on arbitrary rectangles. The latter is outside our theorem.

At access, the database showed an open status with progress and zero
posted solutions. Its mathematical update describes September 2026.
That label supplies no reliable time of first solution, independent
review or guarantee of current status. No solution was posted by this
project. We also searched for the record identifier, the full title,
variant-dimension wording, the original paper identifier, Chinese grid
terms and combinations of all-length homotopy types and ordinary
matching complexes in web and arXiv full text. The later paper on
[perfect matchings](https://arxiv.org/abs/2611.18058) studies a
different complex.

The earlier [SCOPE reports and their archived public events](public-events.md)
and [He’s integral family](wrs) are substantive prior results. None
of those results provides the affirmative all-length wedge theorem.
The [broader search](README.md) has not located an earlier correct
classification. We make no claim of absolute priority. The
[reviewed theorem](https://github.com/Killuazyt/grid-matching-complexes/blob/3b40443e5e81594a7e1abd802d9abd016298e7d0/paper/introduction.tex)
already contained the proof before the database comparison was added.
