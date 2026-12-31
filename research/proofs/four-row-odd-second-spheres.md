# The second highest spheres of every odd four-row strip

**[PROVED, computer-assisted]** Put $X_n=M(P_4\square P_n)$.
For $m\ge1$ let $a_m,b_m$ be the ranks of $\widetilde H_{3m}$
and $\widetilde H_{3m-1}$ of $X_{2m+1}$, respectively. Then
$$
X_{2m+1}\simeq
\left(\bigvee^{a_m} S^{3m}\right)\vee
\left(\bigvee^{b_m} S^{3m-1}\right)\vee Z_m,\qquad
\widetilde H_j(Z_m)=0\quad(j\ge3m-1).
$$
See [the odd top series](four-row-odd.md) and
[the odd second series](four-row-odd-second.md) for the ranks.
Together with the [even case](four-row-even-second.md), the two
highest groups therefore split off as spheres at every length where
they occur. The single-column case is $X_1\simeq S^0$.

We use integral homology throughout. On labelled chains we use sizes,
one more than simplicial dimensions. A translation by $s$ raises sizes
by $s$, with the standard signs for translation of a chain complex.
The verifier can retain the same internal differential on translated
blocks by reorienting the cell corresponding to $x$ by the sign
$(-1)^{s\deg x}$, where $\deg x$ is its size before translation.
For based labelled spaces we suppress common suspensions of each end.
All arguments producing representatives work after sufficiently many
such suspensions. We desuspend only at the end.

## 1. The five ends and the required induction

Use the notation of [the even second-highest proof](four-row-even-second.md).
The five possible ends $C_i$ have indices $i=0,10,11,34,35$.
Use $J=C_0$, $D_+=C_{10}$, $D_-=C_{11}$. A disc $D_\pm$ has a
low generator of size zero with label $M=12,3$ respectively, and
a full-label generator of size one with boundary the low generator,
after orienting the top cell. The indices $12,3$ denote the row sets
$\{3,4\},\{1,2\}$ in bit-mask notation. The weights $p_i$ are
$0,2,2,2,2$. Write $T$ for column transfer, $H$ for its horizontal
part and $G_h(A,B)$ for gluing with $h$ ordinary columns between
the ends. We seek spherical representatives for the homology of
$G_h(C_i,C_j)$ at deficit
$$
d=p_i+p_j+3h-2k=3
\tag{1}
$$
for each integral size $k$. The result at $d\le2$ is already known
from the even calculation.

The cuts at the two ends have lengths $L_i=10,7,7,4,4$. For
$h<L_i+L_j$ use exactly the initial induction of §4 of the even
calculation, now testing all nonzero groups at $d\le3$. The same
192 pairs suffice. The checker records 174 applications of Hurewicz,
12 uses of the [ordinary geometric pair theorem](four-row-geometric-pairs.md)
and 20 proofs by the selected maps from the ends.

Suppose $h\ge L_i+L_j$. The previously selected returns, including
the extra disc returns, have geometrically realized chain inclusions
up to labelled chain homotopy, and lower the gap while preserving
or decreasing the deficit. Thus induction and the known $d\le2$
result give spherical generators on every summand using at least
one such return. We must account for the pairs of residual ends
in §1 of the [odd second-highest calculation](four-row-odd-second.md).

For a residual branch $A$ of shift $s$ at width $a$ from $i$ put
$c_A=2s-3a-p_i$. We use width six at an ordinary branch of a disc
end, leaving its last column in the gap, and width seven at the
exceptional kernel branches. For residuals $A,B$ with free gap $g$
we must realize the group in size $k'$ where
$$
2k'=3g-3-c_A-c_B .
\tag{2}
$$
All such groups are free, and their ranks $r_{AB}(g)$ are known
by that calculation. In fact the argument holds for each individual
component over every field. The vanishing at larger sizes follows
from the residual bounds in the even proof. In particular these
assertions hold even if $g$ is smaller than the minimum needed to
build a specific pair of parent strips.

## 2. Which residual ends have geometric inclusions?

We need maps from the residuals into their parent expansions, with
the prescribed chain inclusions. The [basis certificate](../../experiments/certificates/four-row-pairs.json)
gives the chain decompositions. The test of §1 of the geometric pair
proof realizes all ordinary steps up to the indicated cuts. As there,
when encountering state 31 use the full two-step decomposition.
The verifier checks that there are always two columns available.
If the first step would have stopped a branch, its descendants in
the next step are simply unused in constructing the residual maps.
Testing a two-step target is valid because the intermediate expansion
holds on chains. For the five starting ends there are 120 distinct
geometric steps, counting length and starting state.

One exception occurs from $J$ at the tenth column, where we must
expand $T C_{97}[11]$. Among the certified summands of $T C_{97}$
take out all returns $J[3]$ and $D_\pm[2]$. We use **one** labelled
geometric object $Y$ for all the others together. Its offset is $-8$
before accounting for the shifts of its internal summands. This
grouping leaves 71 types of geometric end. The individual algebraic
types are still the 72 types of the rank calculation.

Here is a construction of the required map from $Y$. By
[the cellular model lemma, §1](../lemmas/product-obstructions.md)
replace the target by a labelled cellular model having exactly the
certified signed direct sum as its chains. Its size is at most four
at label 15 and at most three at every proper label. We first
construct the labelled projections to the returns.

* A projection to $J[3]$ is a cellular degree-three cocycle on the
  quotient by all proper sublevels, restoring common shifts on
  spaces. Map the corresponding cells to the sphere by these degrees
  and extend across the cells one higher by the cocycle equation.
* For the low cell of $D_\pm[2]$, start on the union of proper
  sublevels and collapse the cells whose labels do not contain $M$.
  The chain projection gives a degree-two cocycle on this quotient,
  since the disc interior has full label. The same construction
  gives the map to the boundary sphere. Extend across cells of
  label 15 in the contractible disc. On chains a difference from
  the desired projection is possible on the full-label cells.
  For each such cell of size two take the difference of the low-cell
  coefficients times the upper generator as a homotopy. This corrects
  size two, and then size three as well by injectivity of the disc
  differential. There are no other target degrees.

Take these maps together into the wedge of returns by a suspension
pinch. This realizes the direct sum projection on chains. Take its
mapping cone and the map to the suspension of the source collapsing
the target. After allowing the one extra suspension, this is a
geometric map from $Y$ into the original object. On chains it gives
the inclusion of the kernel up to labelled chain homotopy. Indeed
the cone of a split projection is the translated kernel plus the
contractible cone of the identity. A labelled homotopy of the
projection changes the cone by the usual triangular chain
isomorphism compatible with the map to the suspended source.
This construction does not split the individual summands of $Y$
on spaces.

Use the same cone construction for the extra return $J[3]$ of
$T C_{134}$ or $T C_{136}$ from a disc end. There the single
projection was specified explicitly in the even proof, all cells
have size at most three, and the projection has a labelled chain
section. This gives geometric maps from the two exceptional kernels
$A_{134},A_{136}$, denoted by indices $-134,-136$ in the checker.

It follows that every residual pairing can be handled using its
own geometric ends and then mapped into the full strip problem.
The direct sums on chains determine the images independently of all
choices of the cellular maps. We shall also use maps from smaller
pieces directly into the parent strip without geometrically splitting
the residual ends.

## 3. Finding additional disc summands over the integers

For a finite free labelled chain complex $X$ and mask $M=12$ or $3$
let $D_M[t]$ denote the corresponding disc translated by $t$. We
give the rank test used to find a maximal family of such disc
summands. Write $U=X(M)$, the sublevel of labels contained in $M$.
Write $P_M$ for the quotient of the union of proper sublevels by
all its cells whose label does not contain $M$. Thus $P_M$ has
basis indexed by $M\subseteq L\subsetneq15$. Let
$$
F:X_{t+1}\longrightarrow X_t/U_t,\qquad
G:X_{t+1}\longrightarrow (P_M)_t,\qquad
B:(P_M)_{t+1}\longrightarrow(P_M)_t
$$
be the differential followed by projection, the differential
retaining **only** the rows of label exactly $M$, and the quotient
differential, respectively. Define
$$
\rho_M(X,t)=
\operatorname{rank}\begin{pmatrix}F&0\\G&B\end{pmatrix}
-\operatorname{rank} F-\operatorname{rank} B .
\tag{3}
$$

A labelled map from $D_M[t]$ is specified by an upper-cell image
$b\in\ker F$. Its low-cell image must be $db$. Up to labelled chain homotopy,
a map to $D_M[t]$ may be normalized to vanish on the full-label
generators of size $t$. Subtract the chain homotopy given on each
such generator by its low-cell coefficient times the upper disc cell.
This normalization does not affect the composition with a map from
the disc, since $db$ belongs to $U_t$. A normalized map is specified
by a functional $f$ on $(P_M)_t$ annihilating
$\operatorname{im} B$, extended by zero to other size-$t$ generators.
Its upper-cell coefficient on a generator of size $t+1$ is the
functional applied to its boundary, necessarily zero at proper labels.
The chain equation one size higher holds by the square-zero identity.
The composition is the scalar $f(Gb)$. Thus (3) is the rank of
the composition pairing, since it computes the rank of
$\ker F\to\operatorname{coker} B$ induced by $G$.

In every application of (3) the checker performs integral unit
elimination on all three matrices and requires zero remaining matrix.
Hence $\operatorname{coker} B$ is free, the kernel and cokernel
constructions commute with change of field, and the rank of the
induced map is the same over every field. Its nonzero Smith factors
are therefore all one. We may choose maps from $\rho_M$ copies of
the disc and maps back with composite the identity. Thus we get a
labelled chain direct summand of this multiplicity. The two masks
are incomparable, so any map from one of the two translated discs
to the other at the same shift is zero. Both selections work
simultaneously.

Equivalently we can do this computation in the labelled chain
homotopy category. The composition pairing is unchanged on taking
homotopy classes, since a nullhomotopic labelled endomorphism of
$D_M[t]$ is zero. Indeed a homotopy from the low cell to the upper
one is excluded by the labels. Thus its rank is invariant under
labelled chain homotopy equivalences and additive on sums. For a
complement left after selecting earlier disc copies, the rank is
obtained by subtraction. The integral pairing on that complement
still has all its nonzero Smith factors equal to one. To see this,
use actual chain direct sums before contractions and take the
pairing of maps in both directions. Transport across a chain
homotopy equivalence preserves composites and the split copies.
The remaining maps can be restricted by the complementary
projections, and the composition pairing is block diagonal. An
integral pairing with primitive image remains so on a direct sum
factor. Equivalently, a pairing admitting an identity minor up to
integral basis change of its full rank cannot have a nontrivial
Smith factor in any direct summand.

## 4. Additional returns and their geometry

For each algebraic residual $A$ look at $T^h A$ for $0\le h\le4$.
At each age $h$ consider disc summands of shift
$$
t=(3h-c_A-3)/2
\tag{4}
$$
when this is integral. Their new offset $c_A+2t-3h=-3$ means a
return of cost one, since the disc potential is two. In the
original problem (1) one such return leaves deficit two. Two
opposite-end returns leave deficit one.

Choose new copies in the complement of all descendants of earlier
copies. This is possible by §3. Only ages differing by two or four
occur for a given $A$. For a disc of either sign, (3) applied to
its two-column expansion at shift three gives no discs. At four
columns and shift six it gives one of the original sign and none
of the other sign. Subtract exactly these contributions before
selecting new discs. Counting each of the 72 algebraic input types
once, the numbers of new disc copies are

| Age $h$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| New copies | 14 | 82 | 28 | 52 | 8 |

The labelled chain maps from the new discs are geometrically
realizable after suspension. For each selected disc, write $X$ for
its whole geometric target at that age. For a component of $Y$ use
the whole $T^hY$ target and add the component shift to $t$.
The checker tests
$$
H_i(X(M))=0\quad(i<t-1),\qquad
H_i(X)=0\quad(i<t).
\tag{5}
$$
The [disc lemma](four-row-top-spheres.md) applies whenever these hold.
Only $Y$ at age three fails the second test, for both signs.
There $t=7$, the full homology has ranks 2 and 1360 in sizes six
and seven and no other groups. Each of the two sublevels has ranks
346 and 6 in those same sizes. In particular the first test holds
and $H_{t+1}(X)=0$.

For this exception use the vertical edge of the last column on the
two rows complementary to $M$. The inclusion $X(M)\to X$ is
nullhomotopic. Indeed add that edge last. The sublevel avoiding
both endpoints is the base of the cone just added. The order can
be changed by permuting cone coordinates on spaces. The low-cell
cycle of the prescribed disc map is spherical in $X(M)$ by the
first test of (5). Extend its representative over the disc using
the nullhomotopy. The cellular image of the extended cell differs
from the prescribed image, after accounting for the chain homotopy
on the boundary, by a cycle of size $t+1$. This is a boundary by
the vanishing just checked. This proves the required labelled
chain homotopy, as in the ordinary disc lemma.

These maps can be constructed separately even for different
algebraic components of $Y$. Their induced maps on chains are the
chosen simultaneous summand inclusions. Appending further columns
and gluing preserve that property.

## 5. The long gaps

For $g\ge8$ we have space for every selected age at both ends.
Let $S_A$ be the multiset of new returns $(h,i)$ of §4 for $A$,
where $i=10$ or $11$ records the sign. We claim
$$
r_{AB}(g)=
\sum_{(h,i)\in S_A,\ (r,j)\in S_B}
\mathbf 1_{\{i\ne j,\ g-h-r\equiv3\pmod4\}} .
\tag{6}
$$
The right side has period four. The left side has period four
already for $g\ge5$ by the vector identity in
[the odd second-highest proof, §4](four-row-odd-second.md).
The verifier compares both sides at $g=8,9,10,11$ on all unordered
pairs of algebraic types. This gives 10,512 successful comparisons.

Every counted term produces a primitive spherical class. Write
$g-h-r=4l+3$, necessarily with $l\ge0$. Apply $l$ times the
four-column disc inclusion of shift six from
[the top splitting, §3](four-row-top-spheres.md) at the left disc.
Use the rank-one top group of the remaining three-column pairing
of opposite discs, in size six. It has a spherical generator by
that same argument. The compositions have the required size by
(4), since each four-column loop shifts by six. To see directness
at different ages, reserve four columns at each end. Each earlier
selection then occurs as its entire family of descendants, and all
later choices were made in the complementary branch. These are
simultaneous labelled direct sums on chains. The loops within each
pair also give primitive direct summands by their certified chain
inclusions. The residual group is free, so equality of its rank
with the rank of this direct summand proves integral generation.
This proves the long-gap assertion.

## 6. Short gaps

For $0\le g\le7$ work with the 71 geometric ends of §2. Use the
following tests in order, keeping the internal summands of $Y$
together whenever a space is needed.

### Returns from a single end or from either end

For each algebraic pair $A,B$ try a cut $g=u+v$. Use all new
returns from $A$ of ages at most $u$ and from $B$ of ages at most
$v$. Count the dimension obtained by these choices by adding
the two one-sided counts and subtracting the two-sided count. This
is exact inclusion-exclusion on a simultaneous chain direct sum.
For a selected left disc $D_i$ at age $h$ the term is the dimension
of $G_{g-h}(D_i,B)$ at twice the size
$$
3(g-h)-c_B .
$$
Use the symmetric formula on the right. For two selected discs
and remaining gap $q$ the required size is $(3q+3)/2$.
Nonintegral sizes contribute zero.

The checker computes a one-sided count by expanding the disc
through at most six columns using the basis certificate. At most
one more column is placed on the remaining end. Formula (9) of the
odd second-highest proof applies to each resulting summand, since
vanishing at higher sizes holds in the original residual pair and
is inherited under these direct sum inclusions. The two-sided count
uses the initial disc-pair calculation of §1.

If the result equals $r_{AB}(g)$ then all required classes are covered
by these maps. In fact their direct sum image is free and primitive
in the free group of (2). For spherical representatives take a
selected disc at **one** end, paired with the entire original
opposite end $C_j$ and the remaining columns. This is a deficit-two
problem, solved by the even calculation. Its generators map by
the geometrically realized disc inclusion into the original
target. The chain image contains the contribution in question
including its prescribed opposite component. Thus a geometric
inclusion of that individual opposite component is unnecessary.
This works for each algebraic pair separately and different cuts
can be used for different pairs.

### Hurewicz and the product test

If the preceding test fails on any component, evaluate the whole
geometric residual pair. Its chains have the direct sum over
algebraic components and all sizes are adjusted by their shifts.
For each component pair evaluate the whole homology by integral
unit cancellation with $\lfloor g/2\rfloor$ columns placed at the
first end and the rest at the second. If there is no homology
below the required size minus one, Hurewicz gives all sphere
representatives.

For the remaining pairs write $A,B$ for the whole geometric ends
and put one column at $A$. Use the disjoint-label product
$$
G_g(A,B)=\Pi\big(H(TA),\,T^{g-1}B\big).
\tag{7}
$$
This description is valid on spaces. In the product of a seam
cone with the other end, its interior is permitted just when
the opposite cell omits the endpoint used. Thus the disjoint
subcomplex gives precisely the cone added for that crossing in
the definition of $G_g$. Repeat for the four independent rows.
By [the cellular model lemma](../lemmas/product-obstructions.md)
we may use the exact cancelled chain models of the two factors
and the specified algebraic blocks of $Y$.

The remaining pairs are listed below with the end placed first
in (7) shown on the left.

| First end | Second end | Gap |
|---|---|---:|
| $Y$ | $Y$, or one of $125,129,131,132,133,135,139,140$ | 1 |
| $139$ | $140$ | 1 |
| $Y$ | $A_{134},A_{136}$ | 2 |
| $A_{134}$ | $125$ | 2 |
| $A_{136}$ | $129$ | 2 |

For each pair, all homology below the required size minus two
vanishes and the groups are free. Apply the two-degree test of
the cellular model lemma. The checker lifts integral cycles and
cocycles through the signed contractions. It verifies that no
two-step differential paths join the respective supports and that
all the required coefficient sums vanish over the integers.
This includes comparisons across different blocks of $Y$.
The maximum number of cells in one algebraic pair is 158,424.
There are 1,192 comparisons of ordered cells for which the
coefficient sums have terms.

The short-gap counts including zero groups are

| Method | Cases |
|---|---:|
| New disc inclusions or zero | 20,131 |
| Hurewicz | 303 |
| Two-degree product test | 14 |

The total $20,448=8\binom{72}{2}$ covers every unordered pair
with repetition for all eight gaps. These arguments and §5 handle
all residual contributions. The remaining earlier returns were
covered by induction in §1, so all classes at (1) have stable
sphere representatives.

## 7. Splitting the spheres

At $n=2m+1$ the desired dimension is $d=3m-1$.
For $n\le20$ the geometric pair theorem already proves the result.
Otherwise put $l_n=\lfloor(4n+1)/3\rfloor$. The
[connectivity theorem](four-row-support.md) gives
$(l_n-2)$-connectivity. Since $d\le 2(l_n-2)$, the representatives
desuspend by [Freudenthal](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369).
First split off the top spheres as in
[the top splitting, §5](four-row-top-spheres.md), taking the remaining
space to be the homotopy cofiber. It has dimension at most $2n-1$,
is $(l_n-2)$-connected and has zero homology above $d$. Project
the representatives to this space. Its highest group is now free
and spherical. The retraction and product argument of that same
section applies again, since $d+l_n-1>2n-1$. This gives the stated
wedge decomposition. $\square$

Run the [checker](../../experiments/verification/check_four_row_odd_second_spheres.py)
from the repository root. It uses the
[product module](../../experiments/verification/four_row_product.py)
and the same pair certificate as the rank calculation. The
[internal review](../reviews/four-product.md) gives the controls
and a second choice of integral cycle and cocycle bases.

~~~sh
python3 experiments/verification/check_four_row_odd_second_spheres.py
~~~
