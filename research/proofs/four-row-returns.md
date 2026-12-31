# Four rows with an arbitrary graph attached

**[PROVED, computer-assisted]** Let $G$ consist of the disjoint union
of $P_4\square P_n$ and a finite simple graph $H$, together with
any set of edges between the last column and $H$. For $n\ge1$ there
is a homotopy equivalence
$$
M(G)\simeq B\ \vee\
\bigvee_{d\ge0}\ \bigvee^{c_{n,d}}\Sigma^{(3n-d)/2}M(H).
\tag{1}
$$
Use only nonzero coefficients. If $H$ has no edges each indicated
factor is a sphere of dimension $(3n-d)/2-1$. No claim about a
maximal splitting or the homotopy type of $B$ is needed. In particular
the same numbers of summands work for every choice of joining edges.

Here $x$ records length, $y$ records the deficit $3n-2k$ at matching
size $k$, and the series of guaranteed copies is
$$
\sum_{n\ge1,d\ge0} c_{n,d}x^n y^d
= \big[(I-R)^{-1}L\big]_J .
\tag{2}
$$
The rows and columns are $J,D,E$ in order. The entries in the next
table give the coefficients of $1,y,y^2$ in each polynomial. The
last three lines specify the column $L$ separately.

| Entry | Constant | At $y$ | At $y^2$ |
|---|---|---|---|
| $R_{JJ}$ | $x^2+x^4$ | $10x^5+32x^7+13x^9$ | $27x^8+159x^{10}$ |
| $R_{JD}$ | $10x^4+8x^6$ | $14x^7+156x^9$ | $24x^{10}$ |
| $R_{JE}$ | $4x^6+10x^8$ | $4x^9$ | $0$ |
| $R_{DJ}$ | $0$ | $5x^3+5x^5+x^7$ | $3x^6$ |
| $R_{DD}$ | $x^4$ | $7x^5$ | $0$ |
| $R_{DE}$ | $3x^4+x^6$ | $0$ | $0$ |
| $R_{EJ}$ | $0$ | $0$ | $3x^4$ |
| $R_{ED}$ | $0$ | $x+2x^3$ | $0$ |
| $R_{EE}$ | $x^2$ | $0$ | $0$ |
| $L_J$ | $x^2+x^4$ | $6x^5+25x^7+13x^9$ | $15x^8+159x^{10}$ |
| $L_D$ | $0$ | $2x^3+4x^5+x^7$ | $3x^6$ |
| $L_E$ | $0$ | $0$ | $3x^4$ |

For instance, five columns guarantee six copies of $\Sigma^7 M(H)$.
At ten columns (1) gives eight copies of $\Sigma^{15}M(H)$ and
339 copies of $\Sigma^{14}M(H)$. For $H=K_7$ this gives direct
summands $(\mathbb Z/3)^8$ and $(\mathbb Z/3)^{339}$ in dimensions
16 and 15 respectively by the [seven-vertex calculation](continuations.md).
The [growth consequence](four-row-growth.md) gives the leading
coefficient of this lower bound at every fixed deficit.

## 1. From labelled cells to wedge summands

Use the based labelled spaces and column operation $T$ in the
[top splitting](four-row-top-spheres.md). A label is a set of rows,
written as a four-bit integer. A sublevel $Y(S)$ contains the basepoint
and exactly the cells with label contained in $S$. All non-basepoint
cells are taken in dimensions at least three by common suspension,
whose degree we suppress. The five ends and their weights are as in
[the second highest even calculation](four-row-even-second.md).
They are $J=C_0$, a sphere with label 15, the discs $D_+=C_{10}$ and $D_-=C_{11}$
with low labels 12 and 3 and full-label interiors, and $E_+=C_{34}$ and $E_-=C_{35}$.
An end has weight $p_J=0$ or $p_D=p_E=2$. State 1 has model $T J$.

Write $C_i[s]$ for a state shifted up by $s$ in size. A full expansion
of $T^h C_i$ means the direct sum of all its certified outputs after
$h$ steps, retaining multiplicities and adding the shifts. All chain
statements are up to labelled chain homotopy equivalence. The
[geometric pair criterion](four-row-geometric-pairs.md) checks the
lowest homology of each sublevel of the whole expansion against
the degrees of its generators. When it passes, choose a labelled
model for every summand and realize the inclusion of each into the
target up to labelled chain homotopy. The wedge of the inclusions
is a homology equivalence on every sublevel, hence a homotopy
equivalence there. This gives a labelled equivalence. Indeed the
mapping cylinder argument of [the bottom projection, §2](four-row-bottom-lift.md)
produces a sublevel-preserving inverse by induction over cells
in the cylinder, relative to the source.

The argument allows any realization of the prescribed source chains.
In particular two occurrences of an identical shifted summand can
use the same choice of model. Cones on the subspaces avoiding specified
bits commute with wedges, as does forgetting a bit. Thus these
equivalences can be used before further columns, arbitrary new
vertices and edges, and a final erasure of all labels. At every
stage the closure of a cell is contained in its label sublevel.
All stable statements below mean actual labelled equivalences after
enough common suspensions. Each fixed finite strip needs only
finitely many such choices.

## 2. Extracting some outputs when a full expansion fails

We need two maps to a labelled sphere or disc. For a labelled
target $Y$ let
$$
P_{15}Y=Y\big/\bigcup_{S\subsetneq 15}Y(S),\quad
P_M Y=\bigcup_{S\subsetneq 15}Y(S)
  \ \Big/\ \bigcup_{S\not\supseteq M}Y(S)\quad(M=3,12).
$$
Here 15 denotes the full set. On cellular chains the first quotient
retains precisely cells of full label, the second those whose label
contains $M$ and is proper. Labelled chain equivalences induce
equivalences on the two subquotients. This follows by restricting
maps and homotopies to the designated basis subsets and then
passing to the quotients.

Suppose $P_M Y$ has free integral homology and none above size
$p+1$. Every degree-$p$ integral cohomology class on the quotient
is represented by a map to a sphere of that degree, restoring the
common suspension on both sides. Indeed, in actual degree $b\ge3$
represent the class by a map to $K(\mathbb Z,b)$, the first nontrivial
Postnikov stage of $S^b$. For each subsequent stage $j>b$ the lifting
obstruction lies in $H^{j+1}(-;\pi_j S^b)$, zero by universal
coefficients. Lift successively and use the finite dimension of the
source, or the weak equivalence with the limit of the tower. See
[Hatcher, §4.3, Proposition 4.72](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=426).
All the coefficient systems are constant.

For $M=15$ compose with the quotient to realize a projection to
the sphere $J[p]$. For $M=3,12$ use the map on the proper-label
union to the boundary sphere of $D_M[p]$. It respects labels since
all sublevels missing $M$ have been collapsed. Extend over the
full-label cells into the whole disc, which is contractible.
In both cases apply this to the class of the appropriate coordinate
of a labelled chain projection. For the disc only its low coordinate
on proper labels is used. It is a cocycle there because the high
disc generator has full label. This construction gives the correct
homology map on *every* sublevel. For a disc the full target has
zero reduced homology, and on proper sublevels the map agrees with
the prescribed low coordinate whenever the boundary sphere is present.

Suppose the common source of these projections is $Y$ and the selected
summands have wedge $W$. Assume their inclusions are realized by a map
$f:W\to Y$ inducing the prescribed inclusions on sublevel homology.
After one common suspension, use the pinch map on $Y$ and the individual
projections to obtain $g:Y\to W$. Its composite with $f$ induces the
identity in homology at every sublevel. Form the reduced mapping cone
$C_f$, labelling each new cell as its source. The cone sequence at each
sublevel is short exact on reduced homology. Pinching again and using
$g$ and the map $Y\to C_f$ produces an equivalence, after suspension,
from $Y$ to $W\vee C_f$ by the same sublevel argument as in §1.
This requires no assumptions on the attaching maps of the complement.

## 3. Finite checks for the end maps

Use the [integral basis file](../../experiments/certificates/four-row-pairs.json)
and first stops in [the even calculation, §2](four-row-even-second.md).
Starting at end $i$, build up to $a_i=10,6,4$ columns for
$J,D,E$ respectively. Stop on the first positive visit to any
of the five ends, or on a visit to state 1 after at least two
steps. Include the extra step on the two specified disc branches
below. The same procedure may stop at any shorter available horizon.
A branch with no stop at that horizon contributes nothing to our list.

The [verifier](../../experiments/verification/check_four_row_returns.py)
checks the full expansions of §1, with two exceptions. State 31
appears once from $J$, with shift seven before the seventh column.
State 97 appears once from $J$, with shift eleven before the tenth.
In these steps all selected outputs are the following.

| Input | Copies of $J[3]$ | Copies of each $D_\pm[2]$ | Ranks of $P_{15}$ in sizes $3,4$ | Ranks of each $P_3,P_{12}$ in sizes $2,3$ |
|---|---:|---:|---|---|
| $T C_{31}$ | 8 | 2 | 16, 4 | 2, 17 |
| $T C_{97}$ | 22 | 2 | 28, 44 | 2, 113 |

The quotient groups are free and vanish in every other degree.
The selected inclusions meet the sublevel criterion even though
other generators of the full expansion fail it. Thus §2 splits
off these selected outputs. This suffices at a final step of the
cut. For $C_{97}$ this is the only situation.

For $C_{31}$ with two or more columns available, use the certified
**two-step** full expansion of $T^2 C_{31}$. Its sublevel test passes.
Regroup all descendants of a selected first-step output to give
$T J[3]$ or $T D_\pm[2]$, using the full one-step expansions from
$J,D_\pm$. These are legitimate geometric equivalences by §1.
They use the same descendant models and multiplicities. The other
descendants are the usual two-step continuations of the branches
not stopped after one step. This recovers exactly the same list
of stopped branches, simultaneously and without a one-step
realization of the residual at 31.

For the extra stop, among the unstopped branches of each $D_\pm$
after six columns there is exactly one $C_{134}[8]$ or $C_{136}[8]$
respectively. Take one more step on this branch. In each case the projection to $J[3]$ at
that step has a labelled chain section by equation (4) in the
even calculation. Before the shift by eight the groups of the
whole target in sizes $2,3$ have ranks $5,1$, and $P_{15}$ has
only size three of rank fourteen, all free. The section is
spherical by Hurewicz in the second degree of the whole target.
Its full source label imposes no further restriction. The projection
exists by §2, giving the extra direct stop $J[11]$ at length seven.

Altogether the verifier uses 120 different full geometric
expansions and checks the exceptional maps, including the quotient
homology, by integral unit operations. Run

~~~sh
python3 experiments/verification/check_four_row_returns.py
~~~

## 4. Counting genuine terminal visits

For a stop at length $h$, shift $s$ and state $j$ among the five
ends, charge $u=h$. For state 1, the output is $T J[s]$. Charge
$u=h-1$ and reset $j=J$, leaving one column already built for the
next operation. Record
$$
x^u y^{p_i-p_j+3u-2s}.
$$
Every $u$ is positive and every exponent of $y$ nonnegative.
Sum over all stops. The totals going into the two signs of a given
end kind are independent of the sign at the source. Adding them
gives the three columns of $R$ above. The last column $L$ counts
only **actual stops at $J$**, including the extra disc stop.

To justify the distinction, let $n$ columns remain at an end.
For a stop of charge $u$ at a genuine end $j$ the corresponding
wedge summand after building all $n$ columns is $(T^{n-u}C_j)[s]$.
This also holds for a state-1 stop if $n-u\ge1$. In that case the
retained column is the first of the $n-u$ columns. Subsequent
choices use just the equivalence for this smaller problem. Thus
a state-1 stop may precede any nonempty continuation. It **cannot**
be the final symbol because one more column was needed to make
the stop. Conversely every word with final symbol in $L$ fits
within its charged length, by induction on the number of symbols.
To use a cut shorter than another stop on the same list, build
all available columns and apply §3 at that horizon. This realizes
the direct sum of all eligible choices at once.

The paths starting at $J$ and ending in $L$ have generating function
$\sum_{j\ge0}(R^j L)_J$. The endpoint weights telescope along each
path, giving $d=3n-2k$ for total shift $k$. We have thus split off,
after common suspension, $c_{n,d}$ copies of a sphere with full
label and size $k=(3n-d)/2$ in $T^n J$.

## 5. Attachments and desuspension

Install the joining edges, forget the grid bits and install the
internal edges of $H$ using reduced cones. A full label prevents
any joining edge from adding a cell on its summand. The internal
edges of $H$ turn each sphere into the indicated suspended factor
in (1), with the same overall suspension as the original matching
complex. This uses the one-degree shift of the augmented construction
in [the top splitting, §2](four-row-top-spheres.md). In particular
with $H$ empty each such $k$ satisfies
$l_n=\lceil(4n-1)/3\rceil\le k\le\lfloor3n/2\rfloor$ by the
[support theorem](four-row-support.md).

For $n=1,3$ the list is empty. For $n=2,4$ it is exactly the
[even-pattern splitting](four-row-splitting.md). Assume $n\ge5$
and let $r$ be the matching number of $H$. Write $X=M(G)$ and
$A$ for the wedge in (1). Use $\eta=2+\operatorname{conn}$,
with $\eta=0$ for the empty realization. Any graph with a matching
of size $r$ has matching complex of index at least $\lceil r/2\rceil$.
Indeed start with that simplex and add the other graph edges
one at a time. The cone base at each step still has a matching
of size at least $r-2$, giving the claim by induction with the
immediate bases $r=0,1,2$.

Cut the joining edges by Rule 0 of the support proof. A term
selecting $t$ such edges deletes $t$ last-column vertices and at
most $t$ edges of a fixed $r$-matching in $H$. The bound on the
deletion word $W$ of the grid is $V(W)\le1+3t/2$ since the maxima
at $t=0,1,2,3,4$ are $1,2,4,5,5$. By join connectivity its
contribution to the lower bound on $\eta(X)$ is at least
$$
t+(4n-1-3t/2)/3+(r-t)/2=(4n-1)/3+r/2.
$$
Consequently $X$ is at least $c=n+\lfloor r/2\rfloor$ connected
and $A$ at least $a=n+\lceil r/2\rceil$ connected, using integrality,
$n\ge5$ and $l_n\ge n+2$.

A matching with $t$ joining edges uses at most
$\lfloor(4n-t)/2\rfloor$ internal grid edges. Thus
$$
\dim X\le 2n+r+1\le2a+1,\qquad
\dim A\le\lfloor3n/2\rfloor+r-1\le2c+1 .
$$
By [Freudenthal](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=369),
the stable retraction and section desuspend to maps $g:X\to A$ and
$f:A\to X$. Indeed the unit into the looped suspension of a
$b$-connected target is $(2b+1)$-connected, sufficient for surjectivity
from domains of dimension at most $2b+1$. The inequalities persist
under simultaneous suspension. Now $gf$ induces the identity in
homology. The cofiber $C_f$ is simply connected and $c$-connected
by its homology sequence and Hurewicz. Choose models of $A,C_f$
with single vertices below their first possible positive cell
dimensions $a+1,c+1$. All cells of their product off the wedge
have dimension at least $a+c+2=2n+r+2>\dim X$. The retraction and
cofiber map together therefore deform into the wedge and induce
an integral homology equivalence there. Whitehead proves (1).
$\square$
