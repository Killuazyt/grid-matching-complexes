# Referee reports on the 39-page manuscript

**1 January 2027.** Three fresh AI readers worked separately from
the same frozen source, without earlier reports, project programs or
web searches. Two checked the main classification from the integral
transitions through the unsuspended realization. Two checked the
attachment argument in §9. These readers share a model. Their work
is internal mathematical review. The separate
[literature comparison](../../../docs/three-row-audit/exterior.md)
addresses priority.

| Reader | Scope | Outcome |
|---|---|---|
| [Core](core/report.md) | §§1–6, including the two obstructions, all eight transitions, positive sums and relative Hurewicz | No unresolved objection. A separate small deletion certificate and two explicit cycles give the exact wedge at ten. |
| [Topology](topology/report.md) | §§6–10, using the labelled equivalences of §4 | Confirmed the image calculation, common splitting, obstruction and full board result. Also found a converse on integral homology in the range from four through ten. |
| [Integral](integral/report.md) | §§2–6 and §9 | Confirmed the proof subject to the clarification below on reduction of an injection. Checked the degree bound $3aM+16$ and the comparison across residues. |

## Result and response

For $G_n=P_3\square P_n$ with both boundaries open, the [published project
draft](https://github.com/Killuazyt/grid-matching-complexes/blob/a2346a15b75f05fe336897a403ddd34abddd7610/output/pdf/three-row-matching-complexes.pdf)
has an all-length proof of the actual sphere wedge in consecutive
dimensions $n-1$ through $n-1+\lfloor n/10\rfloor$. The first failure
of a single dimension is at ten. Its integral homotopy type is
$\bigvee^{273}S^9\vee\bigvee^2S^{10}$. The negative answer to
Conjecture 4.1 and the first failure were already known. See
[the earlier public records](../../../docs/three-row-audit/public-events.md).

We made the following changes between the frozen copy and
[a2346a1](https://github.com/Killuazyt/grid-matching-complexes/tree/a2346a15b75f05fe336897a403ddd34abddd7610/paper).

* In the exceptional $B$ calculation a noncycle is projected by first
  subtracting a filling of its boundary. In the initial four-column
  decomposition the 18 three-cells have labels $1,3,4,5,6$ with
  multiplicities $1,7,1,2,7$.
* For $0\to A\to B\to D\to0$ the kernel after reduction modulo $p^a$
  is the image of $D[p^a]\to A/p^a A$. It may be a proper quotient
  of $D[p^a]$. The bound used in the proof remains valid. The text
  now specifies this quotient. We also specified the graded copies
  used to define the extension.
* We added the short-chain argument for a board without a disjoint
  pair and specified the retraction order at two columns. We added
  references for nonrectangular boards, previous disconnected cases,
  the right filtration and the earlier project result for small matching
  number. The verification section distinguishes the six singleton
  contractions from the three variable families.
* The [draft corollary](packet/sharp.tex) was given separately to the
  integral reader after the main text. It is outside the 39-page
  manuscript. Its support statement requires a nonzero statistic.
  The lower bound uses the fact that every coefficient of $R/Q$
  from degree ten on is a positive **even** integer.

## Recovering the reviewed text

Run from the repository root. The [patch](packet/reviewed.diff)
runs from the linked public revision to the copy read by the referees.
The [hashes](packet/manifest.sha256) cover fourteen TeX sources and
the bibliography.

~~~sh
p="$PWD/research/reviews/three-row-a2346a1/packet"
d=$(mktemp -d)
git archive a2346a15b75f05fe336897a403ddd34abddd7610 paper | tar -x -C "$d"
(cd "$d/paper" && patch -sf -p1 < "$p/reviewed.diff" && shasum -c "$p/manifest.sha256")
~~~

With the build settings of that revision the frozen PDF had SHA-256
`d7a5e9010d810de5deef7f598625eb0372e0d5acb2990c880f317e5245b0ef80`.
The independently rebuilt revised PDF had SHA-256
`7de1519cd7e9022e2999f7cc70a62bb6eab194c0ffdd03c087f41ca5a95551a9`.

## Reproduction

~~~sh
make check-three-long-review
~~~

All five programs passed on Python 3.9.6 and 3.12.14 with the standard
library. Markdown delimiters, whitespace and guards against disabled
assertions have been standardized. These computations are finite
checks. The proofs use the mathematical arguments in the reports.

* [Grid](core/grid.py) uses two orders of actual edge insertion, all
  eight restrictions and lengths one through seventeen. All 272
  comparisons passed.
* [Ten](core/ten.py) checks both oriented joins, their marked cochains
  and a deletion derivation with 229 branching subproblems at ten.
  [Arithmetic](core/arithmetic.py) checks the polynomial identities,
  coefficients through 100 and two binomial sums through 55.
* [Boards](topology/check.py) checks the formulas on 3,432 boards and
  3,224 augmented strips with signed integral boundaries.
* [Integral](integral/check.py) checks the marker, both sums through
  60, insertions of ordinary segments, all 20 order ideals of the mask
  lattice on 35 inputs, and asymmetric inclusions over two fields and
  modulo four. The report distinguishes direct matrices from longer
  state calculations.

The eighteen commands printed in §11 are unchanged by the patch.
They were run separately against a clean export of
[30972e4](https://github.com/Killuazyt/grid-matching-complexes/tree/30972e4d87461e6158c37d6b095aa816406d2ffa),
including the complete Lean assembly. The two longer rank tables were
byte-identical to the committed CSVs. The extra continuation test also
passed. That code revision predates the five referee programs above.
