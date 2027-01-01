# Matching complexes of three-row grids

[Read the 54-page manuscript](../output/pdf/three-row-matching-complexes.pdf) ·
[Source](main.tex) · [Bibliography](references.bib) ·
[Computations](../experiments/README.md) · [Reviews](../research/reviews/three-row-ade4516) · [Response](../research/reviews/three-row-ade4516/response.md) · [Revision reviews](../research/reviews/three-row-736c636) · [23-page reviews](../research/reviews/three-row-d8f3c69) · [Three reports on the 39-page draft](../research/reviews/three-row-a2346a1)

[Six reports and responses leading to the 51-page revision](../research/reviews/three-row-cutoff) include the exact sources for the 47-page draft.
[Another review and two sets of tests](../research/reviews/three-row-interaction) concern the new Theorem 9.6.

A [fresh review of the 54-page draft](../research/reviews/three-row-3b40443) covers
the two witnesses, the main proof and the extended arguments.
Run `make check-three-54` for its [eight tests](../research/reviews/three-row-3b40443/reproduce.md). See
[the wording of the three questions](../docs/three-row-audit/questions.md)
for the mixed-dimension version on MathDB.

Revised draft, 1 January 2027. The mathematical proof is
self-contained apart from the cited general results. There has been
no external peer review. The project has made no submission.

| Pages | Result | Source |
|---|---|---|
| 1–2 | The classification and comparison with previous work | [Introduction](introduction.tex) |
| 3 | The sign obstruction at seventeen | [Signed count](signed.tex) |
| 4–5 | Two ten-spheres, comparison with He and explicit summands | [Construction and figures](witness.tex) |
| 6–8 | A reduction preserving all eight boundary restrictions | [Chains](chains.tex) |
| 8–13 | Closed families of labelled chain complexes | [States](states.tex) |
| 13–15 | The integral rank series and a finite binomial formula | [Series](series.tex) |
| 15–19 | Realization in the original dimensions starting at four columns | [Geometry](geometry.tex) |
| 19–21 | A common summand for arbitrary attachments | [Continuations](continuations.tex) |
| 21–24 | The exact image and limits on naturality | [Patterns](patterns.tex) |
| 25–30 | Homology of both spaces, the relative pair, kernel, image and cokernel | [Growth](exterior.tex) and [integral modules](integral.tex) |
| 30–33 | Least annihilators, denominator and support | [Mixed coefficients](effective.tex) and [propagation](sharp.tex) |
| 33–40 | Uniform order bound, lower example for general presentations, simultaneous length cutoff | [Linear presentations and generic evaluation](uniform.tex) |
| 40–44 | The entire homotopy type for independent new vertices | [Targets](targets.tex) |
| 44–49 | Natural retractions and two obstructions | [Independent vertices](split.tex) and [exterior edges](obstructions.tex) |
| 49–53 | Finite calculations, proofs in Lean and limitations | [Verification](verification.tex) |
| 53–54 | References | [Bibliography](references.bib) |

SCOPE [previously refuted the conjecture at ten columns](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13).
[He, Theorem 1](../docs/three-row-audit/wrs) also gives an integral family
at multiples of twelve with the same local cycle on an eight-cycle.
We compare these results and earlier signed counts with our full
classification in the [source audit](../docs/three-row-audit). The
[short proof](../research/proofs/ten-column-witness.md) gives a
direct geometric obstruction and describes the separate finite
check at ten. Theorem 1.1 has an all-length proof independent of
the finite checks. A [separate calculation](../research/proofs/uniform-columns.md)
verifies the maps in Proposition 4.1 for all input indices.
The [second response](../research/reviews/three-row-736c636/response.md)
explains the new lifts, the four return factors and the scope of
[the Lean retractions](../research/proofs/column-certificate.md).

For the classification alone, stop at the end of §6. The
[prior-art comparison](../docs/three-row-audit/exterior.md) separates
the earlier counterexample, the formulas answering Question 20,
the known one-leaf case and the general attachment claims.
See the independent checks of the [four-column start](../research/reviews/three-direct),
[images](../research/reviews/three-attachments) and [integral and board arguments](../research/reviews/three-exterior).
The code and tables cited in §§12.1–12.4 are pinned to
[a4c1f95](https://github.com/Killuazyt/grid-matching-complexes/tree/a4c1f959755d0620c84222775880f20cf976a251).
The two commands in §12.5 use [c17bb7f](https://github.com/Killuazyt/grid-matching-complexes/tree/c17bb7f688c1b1992caf8b279cf03324839dacc8).
The [unconditional proof in Lean](../research/proofs/grid-homology.md)
runs from grid matchings to the reduced integral homology in every degree.
A [separate reading](../research/reviews/three-grid) checks the
mathematical interpretation and the first ten values.

From the repository root, with Tectonic 0.17.0 on the path, run

~~~sh
./paper/build.sh
~~~

The script invokes TeX and BibTeX in a new temporary directory, cleans
that directory on exit and writes the PDF under `output/pdf`. Tectonic
may download missing TeX packages on the first run. The default
`SOURCE_DATE_EPOCH` fixes the PDF timestamp at midnight at the start of the
draft date in UTC. Two successive local builds with the same toolchain gave identical
bytes. The pages use Latin Modern fonts. All three figures are drawn in TikZ
from the edge data in the source.

For a short verification run, use `make check`. To check the arithmetic
in Lean see the [formalization](../formalization/lean). The new referee
checks in `make check-three-reviews` use only the Python standard library.
The [review of the 23-page text](../research/reviews/three-row-d8f3c69) adds
`make check-three-paper-review` and reports the complete §8 replay.
Run `make check-three-long-review` to reproduce the 39-page readers'
checks on the classification, integral maps and board formula.
An [earlier diagnostic](../research/reviews/manuscript-review.md) uses SymPy.

[A further supplement](../research/reviews/three-row-interaction) uses
periodic relations to reduce the leading constant of Theorem 9.6
to $8/19$. Its tests run with `make check-three-periodic`.

## Other manuscripts

* [Hilbert functions modulo powers of a prime](profiles) solves
  the inverse problem for the second differences of graded lengths.

* [Three exterior vertices on a three-row grid](tails) finds all
  groups, Moore spaces and natural image criteria for two fixed tails.

* [Maximal matchings and cohomology](markers) computes the rank of
  facet evaluations on four diagonals and asymptotically for each excess.

* [Symmetries of three-row grid matching complexes](symmetry)
  gives the three separate equivariant types and their fixed and
  quotient spaces. It uses the labelled results of §§3–6.

* [The depth of grid matching complexes](depth) treats rectangles,
  cylinders, tori and bounds for higher-dimensional boxes.

* [Matching complexes of three-row strips and cylinders](cylinders)
  treats boundary inclusions, periodic support, ranks and sphere
  summands. The [77-page PDF](../output/pdf/three-row-strips-and-cylinders.pdf)
  uses the first manuscript as a prerequisite.

* [Equality in the connectivity bound for matching complexes](connectivity)
  treats exact and rounded equality, whole-part links and splittings.
  See the [24-page PDF](../output/pdf/line-graph-connectivity.pdf).

* [Torsion bounds for bounded degree complexes](torsion) includes
  the least common annihilators in degrees one and two and the
  onset of torsion at large capacity. See the
  [35-page PDF](../output/pdf/torsion-bounds.pdf).

* [Homotopy summands in matching complexes of planar and regular graphs](universality)
  gives the eight-vertex construction, size and girth estimates,
  and the separate proof of planar minimality. See the
  [39-page PDF](../output/pdf/planar-and-regular-matching-complexes.pdf).

* [Matching complexes of four-row strips with closing edges](four)
  treats top sphere maps, ranks at all partial permutations
  and exponential Moore multiplicities.
  See the [57-page PDF](../output/pdf/four-row-closures.pdf).

The [planar retractions manuscript](paths) constructs a single
stable map on all path partitions and a simultaneous splitting
for partial straight closings. Use `make paper-paths check-paths`.

For complete graphs and complete bipartite graphs see the
[odd-primary manuscript](complete). Its last two mathematical
sections give the geometric edge and square splittings.
