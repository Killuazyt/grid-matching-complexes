# Homology of the terminal states over the integers

**[FORMALIZED]** The rank recurrence needs the homology of each state
with no further columns. See the [final declarations](../../formalization/lean/ColumnComplete.lean)
and the [definition of the quotient](../../formalization/lean/ColumnHomology.lean).
For each representative $X$ and **every integer** $q$ the result is

$$
 \frac{\{z\in X_q\mid dz=0\}}{d X_{q+1}}
 \ \cong\ \mathbb Z^{\,\mathrm{raw}(\mathrm{ranks},0,q,X)}.
$$

Here $q$ counts matched edges in the unshifted convention. The middle
argument $0$ means no additional columns. For $A_k,B_k$ the only
nonzero rank is $1+\lfloor(2k+2)/3\rfloor$ in degree one. For $G$
the rank is one in degree one. For $E,J_3,J_7$ it is one in degree
zero. The remaining cases $D,C_k$ have no homology. As elsewhere in
the column certificates, row reflection and translation of an entire
state are interpreted separately. For a direct proof with a different
basis see the [review](../reviews/three-terminal/report.md).

## Adding nothing in a new column

The [retractions](column-certificate.md) already provide all the
basis changes needed. Force the next column to be empty. Every new
edge would fill at least one new vertex, hence the empty mask on the
new side admits precisely the old basis without any condition on the
old mask. In the notation for the tables this gives

$$
 X(7)\ \cong\ Y(0)\ \underset{J}{\overset{Q}{\rightleftarrows}}\ Z(0).
$$

In particular one must **not** use $X(0)$ on the left.
The middle object may already include verticals in the finite cases.
None of those verticals survives at mask zero.

* [ColumnBlank](../../formalization/lean/ColumnBlank.lean) checks the
  correspondence of addresses, all signed incidences and the surviving
  $Z$ coordinates, including the ends of the paths. The reduction to
  a bounded pattern uses the same locality as the column proof.
* [ColumnForget](../../formalization/lean/ColumnForget.lean) proves
  inverse additive chain maps on the supported integer vectors. This
  step uses signs, in addition to the cell count.
* [ColumnTerminal](../../formalization/lean/ColumnTerminal.lean)
  identifies $Z(0)$ with functions on a finite interval. For $A_k,B_k$
  write $p=\lfloor(2k+1)/3\rfloor$. The inclusive intervals in residues
  $0,1,2$ of $k$ modulo three are $[1,p+1],[0,p],[0,p+1]$ respectively.
  Thus $k=0$ contributes position one. The finite cases have singleton
  or empty support. All live generators have a single degree, so the
  differential there vanishes.
* [ColumnHomology](../../formalization/lean/ColumnHomology.lean)
  transports the retraction, computes the quotient and connects its
  rank to the literal zero-step value in [ThreeRanks](../../formalization/lean/ThreeRanks.lean).

## What is checked about the quotient

The theorem `input_complex` checks $d^2=0$ on the supported input
vectors. Write $P,L,H$ for projection, lift and homotopy. The equations
are $PL=1$, $Pd=dL=0$ and $LP+dH+Hd=1$. In particular two cycles
$x,y$ have $Px=Py$ if and only if $x-y$ is a boundary. In one
direction the explicit witness is $Hx-Hy$ in degree $q+1$.
The lemmas `same_iff` and `cls_iff` check both this equivalence and its
agreement with equality in Lean's `Quot`.

The closed theorem `terminal_homology` gives an additive bijection.
The operation on classes is required to agree with adding
representatives. Its codomain is `Fin r → Int` with pointwise addition.
Thus the free integral group is certified, including the case $r=0$.
This is a statement about the actual quotient using Lean's standard
library. It does not require a Mathlib homology construction.

## Reproduce and interpret

Run these commands in the repository root.

~~~sh
make check-three-tables-lean
make check-three-terminal-review
~~~

The [runner](../../experiments/verification/three_cutoff/replay_lean.py)
uses a clean directory. The ordinary Lean kernel checks the proof at
arbitrary indices with the standard dependencies `propext`,
`Classical.choice` and `Quot.sound`. The second command is independent
finite evidence from the manuscript. It checks 528 integral bases
using exact determinants.

This removes a separate algebraic assumption at the terminal step.
It gives no license to replace a labelled state by its ordinary
homology before taking a column. See [the occurrence proof](column-iteration.md)
for the direct sum over all terminal occurrences and the precise
scope of the transition checks.
