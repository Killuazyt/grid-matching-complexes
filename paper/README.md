# Matching complexes of three-row grids

[Read the 19-page manuscript](../output/pdf/three-row-matching-complexes.pdf) ·
[Source](main.tex) · [Bibliography](references.bib) ·
[Computations](../experiments/README.md) · [Internal audit](../research/reviews/manuscript-review.md)

Research draft dated 31 December 2026. The mathematical proof is
self-contained apart from the cited general results. There has been
no external peer review. The project has made no submission.

| Pages | Result | Source |
|---|---|---|
| 1–2 | The classification and comparison with previous work | [Introduction](introduction.tex) |
| 2–3 | A counterexample independent of the classification | [Signed count](signed.tex) |
| 3–5 | A reduction preserving all eight boundary restrictions | [Chains](chains.tex) |
| 5–11 | Closed families of labelled chain complexes | [States](states.tex) |
| 11–12 | The integral rank series | [Series](series.tex) |
| 12–15 | Realization and removal of the three suspensions | [Geometry](geometry.tex) |
| 16–17 | Arbitrary attachments, including a torsion example | [Continuations](continuations.tex) |
| 17–19 | Computational checks, limitations and references | [Verification](verification.tex) |

From the repository root, with Tectonic 0.17.0 on the path, run

~~~sh
./paper/build.sh
~~~

The script invokes TeX and BibTeX in a new temporary directory, cleans
that directory on exit and writes the PDF under `output/pdf`. Tectonic
may download missing TeX packages on the first run. The default
`SOURCE_DATE_EPOCH` fixes the PDF timestamp at noon UTC on the draft
date. Two successive local builds with the same toolchain gave identical
bytes. The pages use Latin Modern fonts. The only figure is drawn in
TikZ from the edge data in the source.

For a short verification run, use `make check`. To check the arithmetic
in Lean see the [formalization](../formalization/lean). The additional
referee script has its own optional dependency, listed in the audit.

## Other manuscripts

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
