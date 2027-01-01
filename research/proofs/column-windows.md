# The algebraic conditions for a direct four-column realization

**[FORMALIZED]** The Lean theorems here concern the matrices for
one transition, the list of occurrences obtained by iteration and
the start of the [geometric proof](../../paper/geometry.tex).
The relevant [independent audit](../reviews/three-windows/report.md)
also gives two counterexamples to strengthening the local hypothesis.

## Why the top label matters

In the realization lemma a summand occupies degrees $d,d+1,d+2$,
with $d\ge2$. To attach its top cell at a label $s$, one must
represent its cellular boundary by a sphere in the lower skeleton
at that same label. The necessary input in the proof is vanishing
of $H_d$ at each such $s$. The summand can have $H_d$ at other
labels. When there is no cell in degree $d+2$, just the interval
condition is used.

All our top labels at that distance have mask 7. For each of them
the program supplies a filling of **every** bottom vector at 7
using cells one degree higher. For each input the conclusion
concerns both its X complex and the **entire** reduced output
of the transition, including extra branches.

| Lean file | Mathematical statement |
|---|---|
| [ColumnWindow](../../formalization/lean/ColumnWindow.lean) | For each of fifteen tables the entries at 375 possible layer codes obey the degree bounds and the signed pivot rule. The implication `covered` passes to arbitrary pairs of positions. |
| [ColumnFill](../../formalization/lean/ColumnFill.lean) | For any full bottom vector $v$ in the wider windows, the chosen homogeneous lift $y$ satisfies $\partial y=v$. The theorem `windows` packages the local vanishing hypotheses. |
| [ColumnBranches](../../formalization/lean/ColumnBranches.lean) | With multiplicities, translations and reflection flags retained, the rank or return sum over all terminal occurrences equals `ThreeRanks.raw`. After four columns every accumulated size shift is at least three. |
| [ColumnStart](../../formalization/lean/ColumnStart.lean) | Computes the translated cell counts, the full top mask, the rank weight in dimension three and occurrence-wise lifts of all full two-chains at four columns. |
| [ColumnComplete](../../formalization/lean/ColumnComplete.lean) | Supplies the actual table evidence to prove `full_windows` and `start_filling`, with the preceding retractions and ordinary homology calculations. |

The argument for the lift is integral. In $A$ take the filling
$\gamma_{i+1}$ except at the last vertex, where one takes $\nu$.
In $B$ take the corresponding $\gamma_{i+1}$ with nonzero boundary.
The exceptional $\gamma_1$ of mask 5 is excluded. Use $e_3$ in $D$
and $e_1$ in $G$. The test checks the signs, degrees and masks on the
actual rows. It retains exactly one positive incidence at the row's
own position and none at other positions. Thus copying the bottom
coefficients into the prescribed cells gives a right inverse.
The test covers vertices of the output as well as the input.

## The starting wedge

The nine occurrences are $A_3[3]$, three pairs
$(J_3\oplus J_6)[4]$ and $(D\oplus\overline D)[3]$.
Translate down one from matching size to cell dimension.

| Part | 2-cells | 3-cells | 4-cells | Full third rank |
|---|---:|---:|---:|---:|
| $A_3$ | 3 | 8 | 2 | 3 |
| Six points before translation | 0 | 6 | 0 | 6 |
| $D$ and its reflection | 2 | 4 | 2 | 0 |
| Total | 5 | 18 | 4 | 9 |

A bottom chain on a shift-four block has to be zero. The other
blocks have the right inverses above. At every later step each
translation is nonnegative, so all cellular bottoms stay at least
two. The proof applies the local lemma separately after each step.

At ten columns $C_3[10]$ has a top cell of mask 5, coming from the
edge of colours 4 and 1. In the same sum $A_9[9]$ has nonzero
$H_8$ at mask 5. The vanishing would therefore be false on the
whole sum. At twelve the extremal cells already differ by three
dimensions. See the [audit](../reviews/three-windows/report.md)
for details.

## Scope and reproduction

~~~sh
make check-three-tables-lean
make check-three-windows-review
~~~

The first command uses Lean 4.37.1 and no Mathlib. The second uses
Python 3.9 or later and the standard library. The latter reads the
numeric tables, checks the identification with the next input on
125 cases and composes the maps on actual grid matchings through
five columns. It tests both choices of reflection and shift parity.
Dropping the translation sign fails at three columns. Dropping the
reflection sign fails at five.

The rank statement in `degree_three` is the terminal weight
evaluated at matching size four. Its interpretation uses [the
terminal calculation](terminal-homology.md) and additivity.
The occurrence list and the comparison of named cells are separate
theorems. In this version the identification of the integer vectors
between one reduced output and the next direct sum is made in the
written argument. Transport of signs through the actual column
operation, the comparison with the grid and the passage to spaces
also use the manuscript. No general topological theorem is asserted
by these Lean files.
