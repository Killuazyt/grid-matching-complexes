# Reviews of the three involutions

**[PROVED, internal review]** [Manuscript](../../../paper/symmetry)
and [PDF](../../../output/pdf/three-row-symmetries.pdf), 1 January 2027.
These are independent AI examinations of successive mathematical claims.
The early reports assess formulations preceding the complete TeX draft.
Their symbols $R,C,H$ refer to $\rho,\kappa,\eta$. A size $q$ in a
matrix calculation represents reduced homology in dimension $q-1$.
In particular the labels 8 and 10 on quotient matrices at length
10 correspond to dimensions 7 and 9.

| Review | Main purpose |
|---|---|
| [Fixed spaces](fixed/report.md) | Independently derive the four central constructions, including low lengths and an integral check on edge-orbit complexes. |
| [Initial source comparison](prior/report.md) | Separate previous geometry from new calculations and extract consequences of the older auxiliary tables. The program here accompanies the derivation. |
| [Graded characters](graded/report.md) | Check signs, commutation and the exceptional pairings. Give the short acyclicity proof and independent whole-grid and raw-half algorithms. |
| [Integral actions](actions/report.md), [quotients](actions/quotient.md), [geometric realization](actions/geometric.md) | Test integral gluing, exact mixed signs, the passage to fixed sets and equivariant cells, and two methods for integral quotient chains. These three reports belong to one investigation. |
| [Full draft](blind/report.md) | Starting from the TeX alone, challenge the two geometric proofs, fixed and quotient spaces, short grids and signs. The reviewer wrote separate scripts. The file [compare.py](blind/compare.py) was added afterwards to compare the independent boundaries with the paper's calculator. |
| [General precedents](related/prior.md) | Look for deductions from existing equivariant topology and identify the limits of the priority assessment. |

The full reading found two necessary clarifications in §8. A formula
for quotient torsion requires $n\ge2$, and the arc in the unreduced
suspension is collapsed before smashing. The current manuscript
includes both fixes. We made the suspension convention explicit,
specified the basepoint of a degree correction, and distinguished the
norm from the counting polynomial. We added the Arnold and Swan
comparisons, and the second abstract action in the example on p. 2.

## Reproduce from the repository root

Use Python 3.9 or later with assertions enabled. The programs need only
the standard library. Each target can also use `make PYTHON=...`.
The following are bounded tests. No statement at arbitrary length
rests on extrapolation from them.

* `make check-three-symmetry` compares the calculator to transition
  paths through 160, checks the alternating series by polynomial
  identities, compares raw fixed Euler counts through 150 and tests
  integral fixed and quotient groups alongside the calculator.
* `make check-three-actions` compares independent action matrices with
  the claimed traces and number of rank-one summands at all lengths
  through 44 for $C,H$ and 24 for $R$. It also computes orbit homology
  in short lengths.
* `make check-three-symmetry-review` runs the shorter tests of the
  first three investigations. `make check-three-symmetry-long` includes
  that target, then runs whole-grid Morse elimination through 11,
  raw half comparisons through 15, larger incremental matrices, and
  a direct 24-column fixed complex.
* `make check-three-orbits` checks 3,960 central complexes on 44
  states, tests the full lift at 24 and 25, compares a second
  quotient calculation with the path predictions and runs
  [independent integer elimination](actions/quotient_morse.py)
  for all three actions through eleven columns. The
  [full reading](blind/report.md) also records the optional longer
  fixed-space eliminations through 24.

At 24 columns in dimension 25, the two calculations for column reversal
give rank 5,048, trace $-28$ and 32 rank-one summands, including
two trivial and thirty sign summands. The remaining 2,508 regular
summands have rank two each. Trace and ordinary rank would miss the
two opposite-sign pairs. At ten columns two independent programs give
the same torsion groups in the column quotient by integral unit
elimination on subdivisions of the original grid complex.

See [priority](../../../docs/three-row-audit/symmetry.md).
The scripts have been reformatted, given checks against disabled
assertions and tested from their published locations. No external
human review or equivariant proof assistant verification is implied.
