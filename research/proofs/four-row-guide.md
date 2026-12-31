# Four-row proofs and verification guide

Write $X_n=M(P_4\square P_n)$, $l_n=\lfloor(4n+1)/3\rfloor$
and $u_n=\lfloor3n/2\rfloor$. A chain of size $k$ represents
simplicial degree $k-1$. The documents separate mathematical
arguments from finite hypotheses checked by short programs.

## Reading paths

| Question | Arguments and dependencies |
|---|---|
| Which dimensions occur, and how connected are the links? | [Support and links](four-row-support.md) proves the interval $l_n-1,\ldots,u_n-1$ and the four-row case of Jonsson's depth prediction. |
| What is the top rank? | [Even lengths](four-row-top.md) uses the support bounds and two pattern cycles. [Odd lengths](four-row-odd.md) adds the labelled-chain rules of [bottom rank](four-row-bottom.md) and gives a rational series. |
| Does top homology split geometrically? | [Explicit geometric splitting](four-row-splitting.md) supplies even lengths. [All top spheres](four-row-top-spheres.md) uses the odd ranks, the [short-strip proof](four-row-short.md), and selected subcomplexes in the [pair certificate](four-row-pairs.md). |
| What is the rank one degree below the top at even length? | [Even second highest groups](four-row-even-second.md) uses the geometric pair theorem and the two upper weight tables. It also proves that these spheres split off and excludes torsion one further degree down. |
| What about odd lengths one degree below the top? | [Odd second highest groups](four-row-odd-second.md) uses the five-end calculation and the upper truncation of the odd top-rank proof. Together the two second-highest series give torsion-freeness in the highest three degrees at every length. [Odd spheres](four-row-odd-second-spheres.md) proves splitting by [the product test](../lemmas/product-obstructions.md). |
| Are there recurrences at every fixed distance from the top? | [Double-ended blocks](four-row-uniform.md) give rationality and a uniform torsion annihilator. [Exact denominators](four-row-denominator.md) gives a shortest eventual recurrence. [Propagation](four-row-torsion-propagation.md) is conditional on finding torsion. See [the internal review](../reviews/four-uniform.md). |
| How large are the ranks close to the top? | The [two-term expansion](four-row-asymptotic.md) applies at every fixed distance over all fields. The [inclusion corollary](four-row-attachments.md) bounds how many classes can be lost by joining edges. |
| What survives arbitrary attachments? | [Geometric returns](four-row-returns.md) splits off many full-label spheres simultaneously. [Growth](four-row-growth.md) counts the resulting factors in total and near the top. |
| Which top classes are certain to survive? | [The leaf test](four-row-boundary.md) gives the maximum kernel, using the disc starts and geometric returns. |
| What happens if the strip closes up? | [Small cases](four-row-closures.md) include order three. [Nine columns](four-row-nine.md) gives order nine by three seam calculations. The [trace formula](four-row-trace.md) determines eventual rank recurrences for both types of seam. |
| Arbitrary partial permutations | [The 57-page paper](../../paper/four) includes the ranks at all 208 nonempty seams, [Moore space counts](four-row-moore-growth.md) and first losses. See the [review](../reviews/four-row-closures.md). Run `make check-four-seams check-four-seams-review`. |
| What is known at the bottom? | For $n=3q+1$, [bottom rank](four-row-bottom.md) uses the support bounds. [Block spheres](four-row-bottom-spheres.md) gives explicit maps for all but at most two classes. [Full bottom projection](four-row-bottom-lift.md) realizes all classes using the bottom transfer and the geometric preliminaries of the top splitting. |
| Other bottom groups | [Lengths divisible by three](four-row-lower.md) gives the eventual sextic. [Closed strips at length one modulo three](four-row-cyclic-bottom.md) handles all permutations. The [Moore projection](four-row-moore.md) uses a separate width and terminal check. |
| How far do the two-layer splittings go? | [Extended ranks and consequences](four-row-extended.md) gives free homology through 25, and shows lengths 21, 22, 23 and 25 are wedges. Use `make check-four-extended-compare` for both seam presentations. |
| Can the deficit increase with length? | [Moving pole and saddle](four-row-moving-pole.md) proves a change in the proportion of explicit spheres. [Sharp losses](four-row-seam-loss.md) computes the actual kernel asymptotics. [Thresholds](four-row-thresholds.md) treats the dependence on characteristic. See [the review](../reviews/four-moving.md). |
| What are the finite integral ranks? | [Pair calculation](four-row-pairs.md) proves freeness and gives [all multiplicities through length twenty](../../experiments/results/four-row-pair-ranks.csv). It uses §1 of the bottom-rank proof. [One-sided ranks through thirteen](../../experiments/results/four-row-ranks.csv) provide a separate check. |
| What is the finite homotopy type? | [Geometric pair calculation](four-row-geometric-pairs.md) proves the wedge decompositions through length twenty by the pair certificate, the support bound and §§1–2 of the top splitting. The sole exception to its short-width test, at length nineteen, uses the full bottom projection. |
| Can the first three-degree odd case be checked by cohomology operations? | [Steenrod-square calculation](four-row-sq2.md) checks all 43 columns at length thirteen and includes a nonzero control. This is an independent route at that length. |

## Running the checks

The [geometric audit](../reviews/four-geometry.md) covers how
the inclusions and projections are realized. The [two near-top
series](../reviews/four-second.md) have further checks of the
terminal matrices and polynomial identities.

Use Python 3.9 or later from the repository root. All primary verifiers use
the standard library. Individual checks import shared routines from
[the verification directory](../../experiments/verification/) and
the scripts [edge cones](../../experiments/scripts/edge_cones.py),
[strip components](../../experiments/scripts/strip_components.py)
and [four-row integer reduction](../../experiments/scripts/four_row_chains.py).
The pair programs and the second-highest calculations read the [basis certificate](../../experiments/certificates/four-row-pairs.json).
The geometric pair verifier also compares its result with the
checked-in rank table.

~~~sh
python3 experiments/verification/check_four_row_support.py
python3 experiments/verification/check_four_row_cycles.py
python3 experiments/verification/check_four_row_top.py
python3 experiments/verification/check_four_row_bottom.py
python3 experiments/verification/check_four_row_odd.py
python3 experiments/verification/check_four_row_pairs.py
python3 experiments/verification/check_four_row_top_spheres.py
python3 experiments/verification/check_four_row_bottom_spheres.py
python3 experiments/verification/check_four_row_bottom_lift.py
python3 experiments/verification/check_four_row_geometric_pairs.py
python3 experiments/verification/check_four_row_even_second.py
python3 experiments/verification/check_four_row_odd_second.py
python3 experiments/verification/check_four_row_odd_second_spheres.py
python3 experiments/verification/check_four_row_returns.py
python3 experiments/verification/check_four_row_asymptotic.py
python3 experiments/verification/check_four_row_uniform.py
python3 experiments/verification/check_four_row_denominator.py
python3 research/reviews/four_uniform_extra.py .
python3 experiments/verification/check_four_row_boundary.py
python3 experiments/verification/check_four_row_closures.py
python3 experiments/verification/check_four_row_trace.py
python3 research/reviews/four_trace.py .
python3 experiments/verification/check_four_row_scaling.py
python3 experiments/verification/check_four_row_seam.py
python3 experiments/verification/check_four_row_lower.py
python3 experiments/verification/check_four_row_cyclic_bottom.py
python3 experiments/verification/check_four_row_moore.py
~~~

Two optional longer cross-checks use a one-sided transfer on the
original graph. The first outputs the rank table. The second also
writes and removes temporary pivot records during the run.

~~~sh
python3 experiments/verification/check_four_row_table.py --through 13
python3 experiments/verification/check_four_row_sq2.py
~~~

For the small positive-control example alone, add
`--control-only` to the last command.

## Example resource measurements

These are indicative wall times and maximum resident set sizes
from a sequential run in separate CPython 3.12.14 processes on
macOS. Each process ran single-threaded. Times vary by machine.
Both CSV outputs matched the checked-in files byte for byte.

| Suffix of check_four_row script | Seconds | MiB |
|---|---:|---:|
| support | 0.02 | 17.5 |
| cycles | 0.01 | 15.0 |
| top | 0.09 | 17.8 |
| bottom | 0.15 | 18.6 |
| odd | 3.93 | 43.3 |
| pairs | 8.12 | 72.7 |
| top_spheres | 0.09 | 22.8 |
| bottom_spheres | 0.01 | 14.9 |
| bottom_lift | 0.28 | 18.3 |
| geometric_pairs | 8.52 | 72.7 |
| even_second | 8.30 | 69.7 |
| odd_second | 34.10 | 105.8 |
| odd_second_spheres | 46.67 | 211.8 |
| table through 13 | 43.10 | 467.9 |
| sq2 with control | 60.26 | 472.2 |
