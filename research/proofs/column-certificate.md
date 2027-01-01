# Integer column reductions in Lean

**[FORMALIZED]** There are explicit signed matrices at **every** index
in [Proposition 4.1](../../paper/states.tex). The Lean proof checks
their types, the cells and differentials of the five objects involved,
sixteen ordinary matrix equations over $\mathbb Z$, their restrictions
to every mask, and the main and extra summands on the output side.
This is an alternative verification of the algebra in the paper.
[The topological argument](../../paper/geometry.tex) requires separate
mathematical reasoning.

## Reading the result

Read [ColumnConclusion.lean](../../formalization/lean/ColumnConclusion.lean)
first. Its three theorems have no certificate hypothesis. The four
further statements in [ColumnComplete.lean](../../formalization/lean/ColumnComplete.lean)
act directly on integer chains. The quantifier
$s$ ranges over the states in [ThreeRanks.lean](../../formalization/lean/ThreeRanks.lean),
including all $A_k,B_k,C_k$ with $k\in\mathbb N$. As in the paper,
only representatives up to top-bottom reflection are needed. The input
letters `J` and `U` denote $J_7$ and $J_3$.

| Theorem | Conclusion |
|---|---|
| `all_models` | At every ordered pair of positions, decoding the cells and differential entries gives the named lists up to permutation, with the exact signs and multiplicities. |
| `all_equations` | The arrows are typed. Each indicated signed sum of ordinary matrix products is the required coordinate of zero or identity. This includes unused coordinates. |
| `all_sublevels` | The same equations hold on retaining only the rows and columns allowed by any mask. |
| `full_columns` | At every state the section, projection and homotopy give a retraction of the raw column to the small output on every sublevel. |
| `full_grading` | The differentials lower degree by one, both maps preserve degree, and the homotopy raises it by one. |
| `input_complex` | The input differential squares to zero on the chains supported in the input. |
| `terminal_homology` | The quotient of cycles by boundaries in every degree is additively isomorphic to the specified free group at zero further columns. |

The verifier uses only Lean 4.37.1 with its standard library. The
printed dependencies of the closed theorems are `propext`,
`Classical.choice` and `Quot.sound`. The claims have been checked
using kernel reduction. No native arithmetic oracle is needed.

### Which matrices?

The table letters $X,Y,Z,W,B$ stand both for five objects and for
their respective differentials, which we write $d_X,\ldots,d_B$.
For the nine variable cases, $X$ is the input, $Y$ is the result of
adding just the horizontal edges, $Z$ is the reduced principal state
without the indicated end cells, $W=V(Z)$ adds the two vertical cones,
and $B$ is the desired output with all summands. The end cells and
positions are listed in [the finite proof](finite-columns.md).
For the six singletons, $Y=TX$ includes the verticals, $Z$ is already
the desired output, and $W,B$ are empty. In particular `SingleC0`
treats $C_0$ and `C0` treats $C_k$ with positive $k$ divisible by three.

The remaining letters have types
$J:Z\to Y$, $Q:Y\to Z$, $K:Y\to Y$, $M:B\to W$, $I:W\to B$.
Only $K$ raises degree by one. All five maps preserve every sublevel.
With the right factor acting first the equations are

$$
\begin{aligned}
d_U^2&=0 &&(U=X,Y,Z,W,B),\\
d_YJ&=Jd_Z,& d_ZQ&=Qd_Y,\\
QJ&=1_Z,& JQ+d_YK+Kd_Y&=1_Y,\\
KJ&=0,& QK&=K^2=0,\\
d_WM&=Md_B,& d_BI&=Id_W,\\
IM&=1_B,& MI&=1_W.
\end{aligned}
$$

Here $I$ denotes a map, and $1_U$ denotes the identity. See
[ColumnEquations.lean](../../formalization/lean/ColumnEquations.lean),
definitions `form`, `product` and `target`. The product in an
entry with output position $i$ and source position $j$ is

$$
 \sum_{k=0}^{N-1}\sum_{m=0}^{49999} X(i,k;r,m)Y(k,j;m,c)
$$

for any specified pair of matrix letters $X,Y$. The two indices $r,c$
are cell codes. A live cell code is $10000o+100t+10q+S$, where
$o=0,\ldots,4$ names the object in the listed order, $1\le t<100$
is a type in that object, $q$ is the matching-size degree before a
common shift, and $S$ is the three-bit label. Padding adds zero rows
and columns. The identity on any live basis is thus a projection
when written in the padded coordinates. Distinct occurrences of
the same cell type at different positions remain distinct.

### What makes the computation finite?

1. [ThreeColumnData.lean](../../formalization/lean/ThreeColumnData.lean)
   is the complete numerical input. It contains fifteen functions
   of a marked pattern with values in lists of cells and signed
   arrows. A negative coefficient uses `true`. Each arrow has to
   land at a live row of mask contained in that of the live source,
   with the correct object and change of degree.
2. [ColumnModels.lean](../../formalization/lean/ColumnModels.lean)
   gives a second description by named generators. Its functions
   `horizontal` and `vertical` implement the two signed boundary
   rules on individual cells. A differential face is at the same
   position or one step to the left. The comparison also rules out
   faces to the left of position zero. Shortening each blank run
   $g\ge2$ to $2+((g-2)\bmod d)$ preserves the relevant distances,
   the residues and the admissibility tests. This is proved in
   `row_correct`, `col_correct` and `pass`. The three capped gaps
   are digits below five, giving $3\cdot 5^3=375$ possible input
   codes per table. All codes are covered, with checks on the
   admissible ones. See the [independent transcription review](../reviews/three-tables).
3. [ColumnTables.lean](../../formalization/lean/ColumnTables.lean)
   cancels matching paths with opposite signs, keeping their
   multiplicities. `folding` proves that this preserves the integer
   sum at each coordinate. `multiply` in `ColumnEquations` identifies
   that sum with ordinary matrix multiplication. No cancellation
   between different coordinates or tests is allowed.
4. A matrix product sums over an extra position. Its entries need
   not be unchanged when a blank gap grows. The vanishing second
   difference in [MarkedGap.lean](../../formalization/lean/MarkedGap.lean)
   gives a rigorous cutoff of 17 positions in $A,B$ and 29 in $C$.
   See the [gap argument](finite-columns.md#why-a-finite-check-suffices).
   The proofs of `verifyAB` and `verifyC` use that argument with the
   actual order and period of the marks. In each of the 120 variable
   sizes and six singleton cases, every ordered pair is checked.
   This is 19,248 position pairs in total. The number of columns in
   the grid is unrestricted.
5. [ColumnStatement.lean](../../formalization/lean/ColumnStatement.lean)
   applies these theorems to the precise sizes and residues of the
   manuscript. [ColumnRestriction.lean](../../formalization/lean/ColumnRestriction.lean)
   proves that no nonzero path starting at an allowed column can
   run through an excluded intermediate cell.
6. [ColumnCounts.lean](../../formalization/lean/ColumnCounts.lean)
   checks that the output principal cells are the shifted input of
   the next state, including the one unused address when the array
   grows. `outputA`, `outputB`, `outputC` and `special_outputs` give
   the actual lists of cells. In $A,B$ the surplus positions form
   intervals of length $\lfloor(2k+2)/3\rfloor$. In $C$ the number
   of positions of colour different from two increases by two
   every three steps. Removing the anchor leaves
   $\lfloor2k/3\rfloor$. These are `counted_AB` and `counted_C`,
   using the same functions `s` and `c` as the [rank proof](normalized-ranks.md).

## Chain maps on the entire column

A separate [review of the original table proof](../reviews/three-cones)
points out the need to check precisely which generator a differential
wire names. [ColumnBijection.lean](../../formalization/lean/ColumnBijection.lean)
rules out the default name zero and proves uniqueness within an object
and position. Combined with typing, this makes the omission of degree
and mask in a wire harmless.

Here is the calculation to be verified. For a singleton
use $J,Q,K$ directly. Otherwise extend $J,Q$ to the cones over each
permitted subcomplex, acting on $c_vx$ by $c_vJx,c_vQx$. Extend
$K$ by **minus** $c_vKx$. All three lifts are defined by the mask
condition. For example,

$$
 (d\widehat K+\widehat Kd)c_vx
 =-Kx+c_vdKx+Kx+c_vKdx
 =c_v(1-JQ)x.
$$

Then $\widehat J M:B\to V(Y)$ and $I\widehat Q:V(Y)\to B$ have
composite $1_B$ on the small object. On the large object the
difference from its identity is the boundary of $\widehat K$.
The [independent report](../reviews/three-tables/report.md)
spells out the interpretation and ordinary homology of the states.

**[FORMALIZED]** The additional proof acts on arbitrary integer
vectors, with support on the live coordinates and zero padding.
The space of chains in $V(Y)$ consists of triples $(x,u,v)$ with $x$
a chain of $Y$, $u$ supported on masks contained in $4$ and $v$ on
masks contained in $1$. For a restriction to $U$, all three are
supported in $U$ and the two extra components are zero unless $U$
contains the corresponding vertical. The differential is
$(d_Yx+u+v,-d_Yu,-d_Yv)$. This formula exhibits the role of the sign.

| File | Purpose |
|---|---|
| [ColumnActions](../../formalization/lean/ColumnActions.lean) | Multiply arbitrary integer vectors using the sixteen equations. Show that the padded identities act as identities on the designated vectors. |
| [ColumnCones](../../formalization/lean/ColumnCones.lean) | Give the triple formulas and prove that the lifted retraction respects the differential and every mask. |
| [ConeCodes](../../formalization/lean/ConeCodes.lean) | Compare all layers of $W$ with $V(Z)$ using an explicit change of addresses. |
| [ConeReindex](../../formalization/lean/ConeReindex.lean) | Prove that conversion in either direction preserves every mask and that the functions are inverse on live vectors. |
| [ConeRows](../../formalization/lean/ConeRows.lean) | Prove that change of address commutes with the two differentials, using the signed row comparisons. |
| [ColumnMaps](../../formalization/lean/ColumnMaps.lean) | Compose the section and projection and verify additivity, both chain equations, the inverse and homotopy equations, and three vanishing composites. |
| [ColumnGrading](../../formalization/lean/ColumnGrading.lean) | Check degrees for every homogeneous integer chain, including cone components. |

Run [the full replay](../../formalization/lean/README.md#all-column-tables)
to check all seven conclusions. The comparison of $W$ and $V(Z)$
is needed only in the split cases. In the singleton cases the
conclusion uses the original arrays directly.

## Scope

The model lists need to be read against the definitions in the
paper. This includes the naming of the two copies of a surplus pair,
the convention for translating degrees, and the interpretation of
reflection. See [the terminal calculation](terminal-homology.md) for
the ordinary homology proof and [the window proof](column-windows.md)
for the algebraic hypotheses of the direct realization. The
[change of tables](column-iteration.md) includes the signs in the
translation and reflection of a column.
The identification of the column operation on the actual grid
and the geometric realization are distinct mathematical steps. The result above
certifies the integer matrices and named models. It does not
certify the homotopy type of a space in Lean.
