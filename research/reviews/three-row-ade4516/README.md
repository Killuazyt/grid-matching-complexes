# Three independent readings of the first manuscript

**31 December 2026 UTC. All three AI referees recommend minor revisions.**
Each found the counterexample valid and the all-length homotopy classification
supported by a proof. None found a major mathematical gap. These reports
are internal evidence. There has been no independent human peer review,
journal decision or formal verification of the entire argument.

The object is the ordinary matching complex $M_n$ of the Cartesian
grid $P_3\square P_n$ with open boundaries. All three reports consider
the same [19-page draft](https://github.com/Killuazyt/grid-matching-complexes/blob/ade4516f1cee6a24dbf0e8c1431e78666d61885f/output/pdf/three-row-matching-complexes.pdf)
and refer to these [exact source lines](https://github.com/Killuazyt/grid-matching-complexes/tree/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper).
The PDF has SHA-256
`a10afb279f7cba5a92d4a3c09d6ad44b5a0c02d13bc30364a2deafd105a000c3`.
For the original question see [Chauhan–Sharma–Shukla, pp. 1, 2 and 22](https://arxiv.org/pdf/2609.27366v1#page=22).
Line numbers for this external paper refer to a local plain-text extraction.
Use the page and theorem numbers when comparing editions.

## Protocol and evidence

Three fresh contexts received the draft and the original problem source.
The referees had separate working directories, no previous reviews, no
project code, no communication with one another and no web phase before
returning their mathematical assessments. All are AI agents in the same
system. Shared training and assumptions can lead to correlated errors.
Each read the whole argument, with a different emphasis. Consecutive
lines on one mathematical point are grouped together. The reports retain
their findings, including requests for checks outside their remit.

| Report | Main stress test | New checks independent of project programs |
|---|---|---|
| [A · Integral algebra](algebra/report.md) | Signs, levelwise contractions, changes of basis and return multiplicities | 308 transitions on 288,721 generators, two graph orders to length 150 and a relative image computation |
| [B · Topology](geometry/report.md) | Cellular realization, attaching maps, choice of basepoints, compression and unstable range | 7,392 comparisons on quotients by lower ideals, direct chain computations and four attachment examples |
| [C · Counterexample](refutation/report.md) | The first failure, possible torsion and an independent geometric disproof | Two explicit ten-spheres, dual facets with identity pairing and two different integral Morse reductions |

## What decides each question

1. **The universal statement is false.** With face dimension equal to
   matching size minus one, $\widetilde\chi(M_{17})=-320$. Every wedge
   of 16-spheres has nonnegative reduced Euler characteristic. This
   check requires no assumption about simple connectivity or torsion.
2. **The first failure occurs at ten columns.** The Euler argument
   by itself cannot locate the threshold. Report C exhibits two cycles
   with a unimodular pairing in dimension ten. In a separate calculation
   it finds 275 generators of size ten and four of size eleven. Two
   independent unit eliminations leave the zero differential with
   ranks 273 and 2. Its second order starts from 294 and 23 and has
   21 unit eliminations. The nine shorter lengths agree with the
   single-dimension prediction.
3. **The proof for all lengths is structural.** A quotient or a homology
   table alone would leave the attaching maps uncontrolled. The
   important point in [the realization argument](https://github.com/Killuazyt/grid-matching-complexes/blob/ade4516f1cee6a24dbf0e8c1431e78666d61885f/paper/geometry.tex)
   is to realize each bounded transition on an individual summand.
   The global diagram need not have width two. The common basepoint
   and the sublevel conditions let the maps pass through the next edge
   operation. Freudenthal and the final homology equivalence give the
   unsuspended conclusion. See [B, §§5–7](geometry/report.md) for the
   delicate ranges and limitations, and A and C for cross-checks.
4. **Priority requires a separate search.** The sign test, the sharp
   threshold, the rank series and the actual homotopy type are four
   different claims. None of these reports certifies a priority claim.

**Online follow-up.** After the offline verdicts, the
[earlier SCOPE solution](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13) was located and
[its matrices replayed](../../../docs/three-row-literature.md). This
changes attribution of the counterexample. The reports evaluate proof
validity independently of that discovery. The [integer replay](integer-replay.md)
later extended those precise two orders to signed coefficients.
See the [three source reports and search ledger](../../../docs/three-row-audit).

## Corrections requested on the frozen text

See the [response and revised page numbers](response.md).

| Location | Disposition |
|---|---|
| `introduction.tex` 109–113 | Supply the hypotheses $n\ge2$ and $n\ge3$ of CSS Theorems 1.2 and 1.3 and say reduced integral homology. At $n=1$ top-dimensional vanishing would be false. |
| `chains.tex` 99–129 | Repeat the old degree range and the freeness and support conditions on the restricted vertical homology inside the lemma. |
| `states.tex` 230–237, 280–294 | Specify a projection on the horizontal mask 2. The permitted changes agree on cycles. |
| `geometry.tex` 79–107, 162–218 | Explain top skeletal injectivity, based homotopy on the collar, the comparison for one edge and which side has bounded width. |
| `continuations.tex` 52–63, 88–111 | Spell out pointed inverses and suspensions for disconnected input. Each fixed graph admits the splitting, with no simultaneous natural choice asserted. |
| `verification.tex` 3–67 | Pin the programs, state zero residual after the 21 unit cancellations, and distinguish the representative of the cycle for $K_7$ from its class modulo three. |

### Reproduction

Run from the repository root with Python 3.9 or later, assertions
enabled and no additional packages.

~~~sh
make check-three-reviews
~~~

Each report also gives commands and captured output. Wall-clock times
are incidental. The coordinating reviewer reran the suites on Python
3.9.6 and 3.12.14. One portability issue surfaced in B's extra example
of a single new vertex adjacent to the right column. Native set traversal
can change the integral elimination order. On 3.9.6 it left no nonzero
entry. On 3.12.14 a matrix remained without a unit entry. The initial
assertion stopped, as intended, before claiming homology.

The published [checker](geometry/audit.py) uses a deterministic order
and tests the remaining block over the integers. A nonzero pivot and
the vanishing of the two-by-two minors through it prove rank one.
The gcd of all entries is one, so its unique nonzero Smith divisor
is one. This cancels one generator at each end without introducing
torsion. No residual is accepted for an unextended grid. To repeat the
original set iteration with the additional test use
`python3 -B research/reviews/three-row-ade4516/geometry/audit.py --native-order`.
Both orders on both interpreters give identical ranks. Only B's
reproduction code and output received this mathematical follow-up.
The reports received Markdown formatting and links.

Separately, in a clean export of the reviewed commit, the coordinating
reviewer ran `make check`, `make paper`, the 100-index transition check,
the 22-column edge computation in both directions and the 150-column
component computation. The rebuilt PDF and both long CSVs matched the
tracked bytes. Lean 4.37.1 checked
[GridEuler.lean](../../../formalization/lean/GridEuler.lean) with
warnings as errors. This verifies the combinatorics of the sign test.
The interpretation via Euler characteristic and the topology are
mathematical arguments on paper.
