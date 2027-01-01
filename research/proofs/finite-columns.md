# A finite certificate for the three infinite rows

**[PROVED, computer-assisted, internal review]** The three parametric
identities in [Proposition 4.1](../../paper/states.tex) admit labelled
integral chain retractions at **every** index. Here is an alternative
to the [word calculation](uniform-columns.md) using just a table of
signs and a finite bound. The proof of that bound is
[formalized in Lean](../../formalization/lean/MarkedGap.lean). The
[finite matrix check](../../experiments/verification/three_cutoff/check.py)
uses standalone Python. The separate [Lean replay of the concrete
tables](column-certificate.md) now checks the actual equations and
compares the entries with a second model. The identification with the maps of the paper
and their [topological use](../../paper/geometry.tex) have written proofs.

## Why a finite check suffices

Pad every type of cell to an array of $N$ positions, numbered from zero.
A matrix block between two types has entries $X_N(i,j)$ in $\mathbb Z$.
An absent position gives a zero row or column. Use a fixed period
$d\ge1$.

**Locality.** Mark $i,j$ on the interval. In any run of at least two
unmarked positions, insert $d$ blanks, taking each mark to its
corresponding new position. Call an entry local if its value is
unchanged under every such insertion. A sufficient rule is to use only
the order of the marks, allowing equality, and, for each blank run of
length $g$, the value

$$
 u_d(g)=
 \begin{cases}g&g<2,\\2+((g-2)\bmod d)&g\ge2.\end{cases}
$$

The runs here include those before the first mark and after the last,
also when empty. There are at most three runs. In the coincident case
there are just two. All matrices in the certificate use this rule.
Products need separate attention because the number of terms grows.

**Lemma.** For a sum or difference of local blocks and products of
two local blocks, the values obtained by successively inserting $d$
blanks in a fixed run of length at least four form an arithmetic
progression.

**Proof.** Consider $(XY)_N(i,j)=\sum_k X_N(i,k)Y_N(k,j)$. Choose four
consecutive blanks starting at $a$. Insert between the middle two,
just before $a+2$. Each old summand survives unchanged.

* If $k<a+2$, keep $k$. The two old positions starting at $a+2$
  are blank for both pairs $(i,k),(k,j)$, so locality applies.
* If $k\ge a+2$, use $k+d$. The pair of blanks starting at $a$
  gives the same conclusion by inserting there. This sends the
  exterior marks and $k$ to exactly the desired positions.

The first difference is therefore the sum over $k=a+2+t$ with
$0\le t<d$ in the new interval. At the next insertion the first
difference has the same description, using the same $a$. Compare
these $d$ summands individually by stretching the untouched pair of
blanks starting at $a+2+d$. Each $k$ in the comparison stays fixed
and the two exterior marks move exactly as required. Thus the first
difference repeats. The assertion is immediate for local blocks and
is preserved by addition and subtraction, including the finite sum
over intermediate cell types. $\square$

**Cutoff.** Suppose the admissible sizes allow subtraction of $d$
whenever the smaller size is at least four. A residual of the above
form is identically zero if zero at all admissible sizes

$$
 N\le 2+3(4+2d-1)=11+6d .
$$

Indeed, at any greater size at least one run contains $4+2d$
blanks. Remove two periods there. The resulting two smaller sizes
are admissible. The lemma and strong induction force the third
value to vanish. This gives sizes at most 17 for $d=1$ and 29 for
$d=3$. In the Lean file, see `table_local`, `product_linear`,
`block_product`, `cutoffAB` and `cutoffC`. The argument also handles
diagonal entries, missing types and sums with a varying number of
live positions by using the padded arrays.

The split into two stages below is useful. Checking equations on
the composed maps at once could involve more than two local factors.
Even individual entries of a composite can grow with $N$.

## Matching the matrices to the states

Use the [paper's grading and column convention](../../paper/chains.tex).
A shift changes degrees without changing the matrix of the differential.
The three rows being verified, with reflection denoted by a bar, are

| Input $X$ | Output $B$ | Indices |
|---|---|---|
| $A_k$ | $A_{k+1}[1]\oplus(J_3\oplus J_6)^{\oplus s_k}[2]$ | $k\ge0$ |
| $B_k$ | $B_{k+1}[1]\oplus(C_0\oplus\overline C_0)^{\oplus s_k}[2]$ | $k\ge0$ |
| $C_k$ | $C_{k+1}[1]\oplus J_7^{\oplus c_k}[2]$ | $k\ge1$ |

Here $s_k=\lfloor(2k+2)/3\rfloor$, $b_k=s_k+1$,
$c_k=\lfloor2k/3\rfloor$ and $r=k\bmod3$. We use $B$ without an
index for any output.

* For $A,B$ put $p=\lfloor(2k+1)/3\rfloor$ and $N=p+2$. Permit all
  $N\ge2$ if $r=0$, all $N\ge3$ otherwise, and use $d=1$. This
  includes the required indices even though it drops a parity
  condition. The last old position is $N-2$. The last new position
  $p'$ is $N-2$ if $r=1$, otherwise $N-1$. Store each indexed
  generator at its index except that $\gamma_{i+1}$ sits at $i$.
  In the code `a,b,g` mean $\alpha,\beta,\gamma$. Store $\mu,\nu,R_3,r_R$
  at the right end and $L_6,r_L$ at $l=[r=1]$, using the appropriate
  residue for each state. In the $B$ row at residue one,
  $\gamma_1$ still occurs, with label five and zero differential.
* For $C$ take $N=k+1\ge2$ with $N\equiv r+1\bmod3$ and $d=3$.
  For either path use colours $2^{(r+i+1)\bmod3}$ at positions $i$,
  with its own residue $r$. Index an oriented edge by its right end
  and take right minus left. Put the full-label generator `z` over
  the first vertex of colour other than two, at position zero or one.
  Such a vertex exists even for the one-vertex word $4$.

The procedure `column` constructs five complexes.

1. $X$ is the indicated input.
2. $Y$ is the horizontal part of $TX$. The copy `H.name` contains
   the old generators whose masks avoid $H$. Each has label $H$,
   and its old degree $q$ increases by the number of set bits.
   Within a copy keep the old differential. Delete bit number $j$
   in increasing order, starting at $j=0$, with sign $(-1)^{q+j}$.
3. $Z$ is the next principal state shifted by one, omitting
   $\mu,\nu$ for $A$, $L_6,R_3,r_L,r_R$ for $B$, and `z` for $C$.
4. $W$ adds the two vertical cones to $Z$. The cells `V.name` have
   $V=3,6$ and exist when the old mask misses $V$. Take the union
   of the two masks. Write $d(\mathrm v_V y)=y-\mathrm v_V dy$.
5. $B$ restores the omitted cells to $Z$ and adds the other
   summands in the table above.

To count those summands for $A,B$, the new zero-mask vertices
occupy $[r=0],\ldots,p'$. Their number is respectively $p+1,p+1,p+2$
in residues $0,1,2$, hence $b_k$. In $A$ use each except the last
for each of the isolated `y.3` and `y.6` in degree two. In $B$ use
the same interval with the last excluded for mask three and the
first excluded for mask six. Each contributes a unit pair
`u.V` to `y.V` from degree three to two and label seven to $V$.
For $C$, if $k=3h+r$, the new word has $2h+1,2h+1,2h+2$ vertices
of colour other than two. Omit the chosen anchor. This leaves $c_k$
isolated `extra` cells of label seven and degree two.

All live positions, labels and degrees above are determined by
first or second position, last or penultimate position, and, for
the paths, position modulo three. In particular for a last old
vertex at $N-2$ an edge stored at its own index can test the boundary
there, and a $\gamma$ stored one step earlier uses the test $i<N-2$.
The differential uses only equal or adjacent positions. Thus entries
and projections satisfy locality. This also covers any degree or
label violation on the support of a table, by keeping just its
forbidden entries. One can set all arrays to zero at excluded sizes.
An insertion preserves the congruence conditions and cannot cross
the lower bounds with two blanks and at least one mark already present.

## The certificate and its equations

The tag `C0` denotes a positive index divisible by three. It does
not refer to the exceptional complex $C_0$. In `cutoffC` the residue
argument is $(r+1)\bmod 3$, which is the residue of $N$.

Each line of [maps.txt](../../experiments/verification/three_cutoff/maps.txt)
gives a family and residue, a map, a row type, a column type, a sign
and the patterns carrying that sign. A pattern `<abc` or `>abc`
compares the row index $i$ to the column index $j$, and lists the
three capped lengths $u_d(g)$ in left-to-right order. For $i=j$
write `=ac`. All other entries are zero. The program rejects entries
outside their cell sets, duplicate assignments and unused patterns.

The maps $J:Z\to Y$, $Q:Y\to Z$, $M:B\to W$, $I:W\to B$
have degree zero. $K:Y\to Y$ has degree one. Every map respects
inclusion of masks, sending a cell only to subsets of its mask.
All differentials have square zero. With $\partial$ denoting the
relevant differential, the remaining checks are

$$
\begin{aligned}
 \partial J &= J\partial,& \partial Q&= Q\partial,& QJ&=1_Z,\\
 JQ+\partial K+K\partial &=1_Y,& KJ&=QK=K^2=0,\\
 \partial M&=M\partial,&\partial I&=I\partial,&
 IM&=1_B,\quad MI=1_W.
\end{aligned}
$$

These are exactly linear combinations of local blocks and products
of two such blocks. Hence the finite check proves all of them for
arbitrary admissible sizes. The identity of a padded complex means
its live diagonal projection.

Lifting $J,Q$ unchanged to both cone copies and using
$\widehat K(\mathrm v_V y)=-\mathrm v_V K(y)$ is permitted by the
label conditions. On a cone the two terms involving $K(y)$ without
a vertical cancel in $\partial\widehat K+\widehat K\partial$.
Consequently $\widehat J M,I\widehat Q,\widehat K$ give the promised
retraction of $TX$ onto $B$, on every sublevel. Restricting the
horizontal calculation to label zero also gives the ordinary
homology of $X$. Indeed $Y(0)$ is $X$ with labels forgotten and
$Z(0)$ consists of the $b_k$ vertices in degree one for the first
two families, or is zero for the third. The output has degrees
one through three at most and only label seven in degree three.
Its full homology in degree one vanishes by the just-computed
homology of the next principal state and the degrees of the extras.

## Reproduction and scope

~~~sh
make check-three-cutoff
make check-three-cutoff-lean
make check-three-cutoff-regenerate
~~~

The first needs Python 3.9 or later and only the signs in the table.
It checks 120 family, residue and size combinations with 42,050
basis cells in the five models and uses all 3,837 nonzero pattern
assignments. The second checks the general proof with Lean 4.37.1
and `Std`. The third is optional. It regenerates the signs from
[the word formulas](../../experiments/verification/three_uniform)
and compares the file byte for byte. The table shares its origin
with those formulas. No facts about the generator, weighted automata
or minimization are needed here.

The finite numbers in this section do not refer to the length of
the final grid. The cases $J_7,J_3,D,E,G,C_0$ in Proposition 4.1
are separate finite calculations. See the [written proof](../../paper/states.tex)
and `make check-three-uniform`. The [independent audit](../reviews/three-cutoff)
checks all six on the unreduced complexes and repeats the finite proof
from just the table. Run `make check-three-cutoff-review`. Its report
also explains the limitations of the two abstract bounds.
