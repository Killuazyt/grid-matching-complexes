# Reviews leading to the 51-page manuscript

**1 January 2027 UTC.** Five AI readers, six reports. The reader
of the main classification also checked the second interpolation
draft. The reports address mathematical correctness in their named
scopes. They supply neither external human review nor an assessment
of priority. For the latter see the [source comparison](../../../docs/three-row-audit/exterior.md).

The [resulting revision](https://github.com/Killuazyt/grid-matching-complexes/tree/f2c3644d5b09a23bc815b37199492f1272580816/paper)
retains both counterexamples and the all-length classification.
The sharpening with the most effect on what one has to compute is
[Theorem 9.6](../../../paper/uniform.tex). If the larger exterior
has $M$ matchings including the empty one and the joining edges,
then the integral groups through **$3M+16$ columns** suffice. This
works for both spaces, their relative pair, and the kernel, image
and cokernel of the inclusion. The number $M$ may be exponential in
the number of edges. No claim of optimality or polynomial time is
intended.

## Reviewed versions and actions taken

| Report | Material checked | Outcome |
|---|---|---|
| [Main proof](core/report.md) | 47 pages, §§1–6 and relevant finite checks in §12 | Retained the proof. Stated the degree support inclusively. Inserted the ordinary cone before the based collapse. Gave a deterministic rule for one possible CW count. |
| [Integral groups](kernels/report.md) | 47 pages, §§9.4–9.6 and dependencies, also the separate two-chart proposal | Stated the reduced and relative conventions throughout §9. Distinguished map groups over coefficients from coefficients on integral map groups. Retained the simultaneous exponent hypothesis. Replaced the older estimate. |
| [Naturality](images/report.md) | 47 pages, §11 and its inputs | Corrected the ambiguity about the four-cycle in the abstract. The source is the **disjoint union**. Specified the selected summand for injectivity and the filtration argument before using arbitrary coefficients. |
| [Order and interpolation](uniform/report.md) | First chart argument, then the 337-line interpolation draft | Replaced the two charts and the interpolation estimates by a direct dimension estimate on integral relations. [Another count](uniform/threeM.tex) uses the relations at the first two segment degrees. |
| [Second reading](second/report.md) | Same 337 lines, also the generic kernel argument and the proposed $6M+16$ bound | Checked the determinant proof, the earlier cutoff and the replacement. Confirmed that the lower example concerns general signed presentations. |
| [Linear version](linear/report.md) | Preceding draft of §§9.7–9.8 with $6M+16$ | Adopted the [stronger proof](linear/strengthening.md) for $3M+16$ using compatible acyclic pairs and the boundary between periods. |

The [first estimate](kernels/stopping-bound.md), its
[improvement](kernels/addendum.md) and the [intermediate](uniform/replacement.tex)
[alternatives](uniform/linear.tex) are research history. Use the
[paper](../../../paper/uniform.tex) for the current claims.
In particular the common minor in Lemma 9.8 controls torsion
simultaneously in every degree, whereas a bound for one fixed
degree by itself would leave infinitely many degrees unchecked.
The [Lean theorem](../../../formalization/lean/GridTheorem.lean)
concerns the ordinary three-row **grid** with reduced integral
homology and no exterior. The topological realization and the
linear bound are mathematical arguments outside that theorem.

## Reproduce the comparisons

At the repository root with full Git history, give a new directory
to the reconstruction script. It exports only the paper subtree of
the fixed revision, applies the recorded differences with zero fuzz
and checks the reviewed source files by SHA-256. It leaves the
working tree untouched when the destination is outside it.

```sh
R=research/reviews/three-row-cutoff
sh "$R/packet/recover.sh" ../reviewed-paper-sources
make check-three-interpolation-review
```

In the new directory, `47/paper` holds the source before the
uniform section. In the recorded build environment running
`./paper/build.sh` from `47` regenerated a byte-identical PDF,
SHA-256 `da6a82fd319211e15989446308014aabc16900882cce64b800df9abd767774fd`.
The folder `first/source` is the first chart submission.
`second/paper/uniform.tex` is the interpolation draft and
`linear/paper/uniform.tex` the subsequent linear draft. The script
also checks all the inputs listed by the first chart reader.
Line numbers in the reports refer to these specific versions.

The Make target runs 17 Python programs using the standard library.
Run with assertions enabled. Both Python 3.9.6 and 3.12.14 passed.
Scripts are formatted for publication, with entry-point guards and
relative paths. Here are some separate checks of the arguments.

* The ten-column deletion search uses 381 different nonterminal
  splits in its chosen derivation. Replaying the choices on grid
  edges gives $273z^{10}+2z^{11}$. The two cycles of 6,912 terms
  each have pairing matrix $I_2$. See the [choices](core/ten_choices.json)
  and [graph checker](core/graph_checks.py).
* Across 308 finite transition inputs, 109,655 disk pairs and
  69,411 retained cells account for 288,721 input cells. The checks
  also compare all 168 nested pairs of lower ideals and compute
  the integral $K_7$ example by elimination.
* The [mixed coefficient check](kernels/check_pullback.py) examines
  1,572 pullbacks and gives counterexamples to two simplifications.
  In particular, the exponent of the kernel alone need not be a
  sufficient target exponent.
* The [four-cycle check](images/verify_diagrams.py) includes all
  4,096 boards at one column. Two forks together force an obstruction
  involving multiplication by three. A single fork would miss it.
* The [presentation tests](uniform/results.txt) cover 7,133 pencils,
  58,032 homogeneous blocks and a separate series of mixed grid maps.
  The [second tests](second/stress_uniform.py) include sharp starting
  degrees, mixed examples and the large primary order construction.
  These computations are finite checks. The proofs for unbounded
  lengths and exponents are in the paper.
