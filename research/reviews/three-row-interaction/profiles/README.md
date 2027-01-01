# Review and extensions

All results here concern finite presentations over $\mathbb Z[u,v]$ with generators and relations in degrees zero and one. A prime $p$ is fixed for the coefficient realizations. The prescribed data are the second differences in graded degree of the lengths of $W/p^jW$, or only their last positive indices. These data leave the affine terms free.

## Files and proof dependencies

1. [review.md](review.md) audits the original §§1–10. It gives the independent Koszul proof of the torsion-generation and discrepancy identities, the group identification with a relative socle, and the elementary-divisor estimate.
2. [foundations.md](foundations.md) records the zero-path calculation and the lower bound on degree-one columns. Its only other input from this directory is the Koszul argument in the first part of [review.md](review.md).
3. [isolated.md](isolated.md), Theorem 1, realizes every eventually constant sequence of finitely supported vectors of nonnegative second differences, with the smallest possible exponent and elementary discrepancy groups. It includes the regularity corollary and a separate derivation for isolated nonzero levels.
4. [intervals.md](intervals.md) treats separated constant intervals, including an optional infinite final interval. It implies the isolated-level optimization. The lower bound counts the exact-order cyclic factors of $X$ at the first level and the generic kernel at the last level of each finite interval. The construction simultaneously attains every componentwise minimal tuple of generator and relation counts. The scalar-onset specialization is at the end.
5. [arbitrary.md](arbitrary.md) proves an exact optimum requiring no separation assumption for scalar onsets. For a nonzero eventually constant sequence with maximum $S$, exactly $S+1$ degree-one columns are necessary and sufficient. A single construction also attains the smallest possible exponent and uses only degree-zero generators.
6. [literature.md](literature.md) identifies direct antecedents, the hypothesis differences, and limits of the priority search.

## Boundaries of the claims

The lower and upper bounds stated as theorems have proofs for all sizes. The computer checks below only test finite instances of the constructions. They do not certify lower bounds, absence of unseen later terms, or novelty.

* The optimum for one ordinary length function in §8 of the source report includes its affine parameters. The new optimization across coefficient levels prescribes the discrepancies only.
* The four-count theorem uses intervals on which the nonzero data are constant, separated by at least one zero column. For arbitrary adjacent changes the general result minimizes degree-one columns and exponent for a prescribed scalar onset sequence. It does not minimize the number of generators in that full generality.
* Arbitrary arrays of second differences are realized by direct sums. The general column minimum for a scalar onset remains valid for the particular array with one unit at each positive prescribed onset. No such column minimum is claimed for all arrays.
* All simultaneous cardinality bounds concern abstract homogeneous presentations. There is no deduction here that an arbitrary presentation can arise from a geometric or graph attachment.

## Reproduction

Run from this directory with Python 3.9 or newer. Only the standard library is used. The two later scripts import the finite Smith computation from the first script.

```sh
python3 -B verify_isolated.py
python3 -B verify_intervals.py
python3 -B verify_arbitrary.py
```

| Script | Presentations | Homogeneous lengths | Tested range |
|---|---:|---:|---|
| [Isolated levels](verify_isolated.py) | 1,060 | 43,054 | 810 grid cases and 250 seeded randomized cases at up to five levels |
| [Separated intervals](verify_intervals.py) | 882 | 50,758 | 662 grid cases and 220 seeded randomized cases, including an infinite final interval |
| [Arbitrary onsets](verify_arbitrary.py) | 2,168 | 92,156 | Every five-term sequence in $\{0,1,2,3\}$ extended constantly at $p=2,3$, plus 120 seeded randomized cases |

All three runs passed. The tables count runs, so a module occurring more than once is counted again. Each test constructs actual homogeneous relations in monomial coordinates, computes quotient orders by elementary elimination modulo $p^j$, and takes second differences of those orders in base-$p$ logarithms. Degrees run through the largest prescribed length plus two. Coefficient levels run through the final finite endpoint or the start of the final constant part plus two. The seeded cases include $p=5$. See the individual logs [isolated](verify_isolated.log), [intervals](verify_intervals.log) and [arbitrary](verify_arbitrary.log).
