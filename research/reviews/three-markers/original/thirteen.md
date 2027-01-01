# Width thirteen, four theta spheres, and the missing four classes

Use the ordinary matching complex throughout. The arguments below give
an integral triangular family of 140 embedded spheres in dimension 13,
and four complementary integral classes invisible to *every* maximal
simplex cochain of that degree. The 140 spheres can be chosen so that
eight prescribed products occur as both row and column of the pairing.

## Replacing a grid edge by a four-edge path

The following operation acts on edges of the underlying graph.
Suppose a simplicial sphere $K\subseteq M(H)$ uses the edge
$e=uv$ as one of its vertices. Replace $e$ in the graph by a path
of four edges, named $e_0,e_1,e_2,e_3$ in order from $u$
to $v$, with all internal vertices new. Regard the old vertex
$e$ of $K$ as $e_0$. Take the suspension with apices
$e_1,e_2$, and stellarly subdivide the simplicial edge
$e_0e_1$, introducing $e_3$. The result is a sphere in the
matching complex of the new graph.

Indeed the subdivision removes the forbidden pair $e_0e_1$.
The two suspension apices never appear together. The new vertex
$e_3$ has neighbors only among $e_0,e_1$ and the old link of
$e$. These grid edges are disjoint from $e_3$, since an old edge
in the link avoided both $u$ and $v$. In particular $e_2$
does not occur with $e_3$. All remaining pairs satisfy the matching
condition directly. The intermediate suspension is an abstract sphere
and only the subdivided sphere is asserted to lie in the target.

Whenever $e$ is unmarked, the old marked facet joined with either
$e_1$ or $e_2$ survives the subdivision. With a path indexed
from zero, replacing its unmarked edge of index $i$ therefore adds
either mark $i+1$ or mark $i+2$. Every old mark strictly to the
right shifts by three. This operation independently proves the
fourteen-cycle claim as well.

## The local theta sphere

Start with the theta graph having three internally disjoint paths
$P,Q,R$, each of length two between a common pair of terminals.
It is $K_{2,3}$. Its matching complex is a six-cycle. The two
edges of a marked matching must lie on different paths and at different
terminals. Extend $P$ and $Q$ twice each by the preceding
operation. The resulting graph $\Theta(8,8,2)$ has 17 vertices,
18 edges, and a five-sphere in its matching complex.

For clarity the following table gives each required local path
transformation, including all intermediate marks. A pair $(i,h)$
means that the current unmarked edge of index $i$ is replaced
and its new internal edge of index $i+h$ is selected. Here $h$
is either 1 or 2.

    Initial marks    First step   Five-edge marks    Second step   Eight-edge marks
    0                (1,2)        03                 (4,1)         035
    empty            (0,2)        2                  (4,1)         25
    1                (0,2)        24                 (3,2)         257
    0                (1,1)        02                 (4,1)         025

For the first theta marker start with $P_0,R_1$, use rows one and two
on $P,Q$, and leave $R$ fixed. For the second start with
$P_1,Q_0$, use rows three and four, and again leave $R$ fixed.
Both initial pairs are edges of the six-cycle. In each case the resulting
sphere uses all 18 edges of the graph and contains the specified marker
as a facet.

## Four explicit embeddings

In the following lists the paths run from $a_7$ to $c_7$.
The common paths are

    P   a7 a6 a5 a4 b4 b5 b6 c6 c7
    R   a7 b7 c7

There are two choices of the other path.

    Q0  a7 a8 a9 a10 b10 b9 b8 c8 c7
    Q1  a7 a8 b8 b9 b10 c10 c9 c8 c7

Use marks $P:035,Q_0:25,R:1$ in the first case and
$P:257,Q_1:025,R:\varnothing$ in the second. The three paths
have no common vertices other than the two terminals. Complete
the first graph by the following factors.

    Left cycle   a1 b1 c1 c2 b2 b3 a3 a2           035
    Left path    c3 c4 c5                           1
    Right cycle  a11 b11 b12 c12 c13 b13 a13 a12   025
    Right path   c9 c10 c11                         0

For the second graph reflect *only* the right cycle and right path
in the middle row, keeping their orders and mark indices. Finally
reflect both complete graphs and their marks in the middle row.
Each completed graph covers all 39 vertices and gives the join
$S^5*S^2*S^2*S^0*S^0\cong S^{13}$.

The four marked matchings are maximal. For example the first one has
free vertices

    a   2 5 8 12
    b   10
    c   1 3 6 8 11 13

and the second has

    a   2 6 11 13
    b   4 7 10
    c   1 3 8 12.

The marker in each case uses a vertical edge in column 3 identifying
the side of the left cycle and a vertical edge in column 11 identifying
the side of the right cycle. The other three supports each fail at
one of these tests. The independent checks of all free sets and all
support exclusions are made in geometry140.py.

## The ordinary 136 pairs

The ordinary library here consists of three eight-cycles and five paths,
or two eight-cycles, one fourteen-cycle and three paths, each path on
three vertices. The word “ordinary” in this paragraph designates only
these two families of coverings. All matching complexes in this note
allow arbitrary matchings. There are 204 and 82 coverings, respectively.
Generate all simple paths and cycles of the given lengths in the grid
and enumerate disjoint coverings by taking the next piece through the
first uncovered vertex.

On each path choose either edge. On each cycle of length $m$
take the circular gaps $2,3,\ldots,3$ and allow all cyclic shifts.
Retain the unions whose unused vertices are independent in the grid.
This gives 4,298 distinct whole-grid markers. A supported marker of
size 14 which is maximal in the whole grid must be maximal on every
piece and of the minimum possible size on each cycle. Consequently
there is no extra supported marker beyond these local choices.
The fourteen-cycle sphere can be chosen separately for the desired
row of a given column.

Sort the 286 covers by increasing number of retained markers,
breaking ties by the integer mask of the support. Within column
$i$, indexed from 1, use bits $5(i-1)$ and $5(i-1)+1$
for the two vertical edges in top-to-bottom order. Use the next
three bits for the outgoing horizontals in the same row order.
Keep a cover precisely when its binary marker incidence column
is independent of the ones already retained. This selects 136.

For the current set of selected covers remove simultaneously every
cover having a marker absent from all the other current supports,
choosing the least such marker mask to resolve a tie. In successive
rounds the removal counts are 72, 28, 16, 8 and 12. This explicitly
orders all 136 pairs. Each of the four theta markers is absent from
*every* one of the 286 initial supports. Put those four pairs first.
The script checks the final $\binom{140}{2}=9730$ directed exclusions.
The binary calculation only selects a list of columns. The support
checks prove the triangular assertion integrally, and the marked
facet deletion argument splits off 140 actual sphere summands.

## A simultaneous prescription of eight rows and eight columns

The optional variant extension.py uses the same cover enumeration.
Let $T_+$ be the ten-column support

    L1.025 A3.1 Q4.136 A6.1 R8.025

in the notation of marker_certificate.py and let $T_-$ be its
reflection. The free masks are 2 and 0. The four three-column pairs
are explicitly defined by the function three() of extension.py.
Their markers are the two alternating vertical triples and the two
maximal horizontal triples. Each is private among these four supports.

Place all eight prescribed products $T_\pm*H$ first when selecting
a binary column basis. Keep the same selection rule for the rest.
At each triangular removal round restrict the allowed marker of
each prescribed support to be its prescribed marker. All 136 ordinary
columns are still removed, now in layers of 64, 32, 18, 10 and 12.
The theta pairs remain first. These eight corresponding rows and
columns form a diagonal unit submatrix. The code returns the full
ordered list of pairs as well as the eight fixed pairs. Restricting
the triangular matrix to any common subset of row and column indices
preserves its diagonal units. If eliminating the prescribed block by
a Schur complement, entries through a prescribed index can only run
from a later to an earlier index in the original order, so the
remaining triangularity and diagonal units persist.

## A local cycle invisible to maximal matchings

Write $X_i=a_i b_i, Y_i=b_i c_i$ for the vertical edges and
$A_i,B_i,C_i$ for outgoing horizontal edges in the three rows.
Use the join orientation in factor order. Set

$$
 I_i=X_i-Y_i,\qquad D_i=(X_i-A_i)*(Y_{i+1}-C_i),\qquad
 \alpha=I_1*I_2*I_3+D_1*I_3+I_1*D_2.
$$

All three summands are cycles. The vertical triples
$X_1Y_2X_3,Y_1X_2Y_3$ cancel, while no summand includes a middle
horizontal. These facts exclude all four maximal matchings of size
three, which are the two alternating vertical triples and
$A_1C_1B_2,B_1A_2C_2$. The following cocycle detects the class.

$$
 \eta=[A_1,C_1,X_3]^*+[B_1,C_1,X_3]^*.
$$

Each triangle has only one four-edge extension. The common extension
is the oriented simplex $[A_1,B_1,C_1,X_3]$, in whose boundary the
two terms have opposite signs. The first triangle occurs once in
$D_1*I_3$ with sign +1. The second is absent. Thus
$\langle\eta,\alpha\rangle=1$.

At width $10j+3$ take one copy of $\alpha$ and $j$ ten-column
spheres with independently chosen signs. Each product is invisible to
all maximal matching cochains because each term of $\alpha$ has an
extension within its own three columns. To obtain detecting cochains,
use the indicated ten-column markers to the left of $\alpha$ and
their left-right reflections to its right. The supports themselves
are invariant under left-right reflection. Take the product of these
marker cochains with $\eta$, extended by zero away from the concatenated
simplices. Each joining seam has a full adjacent column in the
ten-column marker on at least one side. Thus every extension of a
simplex in the support of this cochain is internal to the three-column
block. Cancellation in the coboundary follows from that of $\eta$.

These cochains and cycles pair with a triangular matrix of diagonal
units. At identical positions of $\alpha$ the signs are distinguished
by the private vertical edge $b_7c_7$ and its reflections. Suppose
the cochain's copy of $\alpha$ occurs later than the competing
cycle's. At the earlier position a ten-column $+$ marker in the
cochain competes with a three-column block followed by a ten-column
support shifted by three. The marked edge $a_{10}b_{10}$ is absent
in the shifted $+$ support, and $b_7c_7$ is absent in the
shifted $-$ support. Neither is in the preceding three-column
block. The reflected argument handles a $-$ marker.
This gives $(j+1)2^j$ independent integral invisible classes with
a split pairing. At $j=1$, using the rank 144 from either the
supplied rank formula or the independent calculation below, the
geometric family of 140 attains the maximum dimension of the marker
span over every field.

## Independent integral elimination at width thirteen

The much smaller geometric certificate above suffices for the lower
bound. The optional script rank140.py checks the integer rank directly,
and also measures the restriction caused by excluding a ten-column
support at one or both ends. The following description fixes the
orientation and proves the elimination rules used there.

Keep the possible grid edges as vertices of a conflict graph, ordered
by the bit numbering above. In any branch choose a minimum-degree
remaining pivot $p$, breaking ties by increasing edge index.
Among the faces with no remaining neighbor of $p$, pair by toggling
$p$. All other faces have a first chosen neighbor $f$ in the
decreasing order of residual degree and then decreasing edge index.
Partition these faces according to that first neighbor. Force $f$
in its branch, forbid the earlier neighbors, remove its closed
neighborhood, and recurse. An empty residual graph yields one critical
face for the forced choices. An isolated pivot pairs all faces in its
branch.

This matching is acyclic. Give each face the index of its first
chosen pivot neighbor, using a final index for the case of no such
neighbor. Along unmatched downward incidences the index can only
increase. Along the reversed matched incidences it is unchanged.
A directed cycle would therefore stay in one branch. The none-chosen
branch only toggles the pivot upward and otherwise deletes vertices,
and the remaining branches are handled by induction.

Canceling matched incidences over the integers uses only signs.
On cochains at a fixed cardinality a lower member of a pair projects
to zero. A critical simplex projects to its own basis vector. For an
upper member $F=C\cup\{e\}$ of a pair, use the coboundary relation
for $C$ to project by

$$
 P(F)=-[F:C]\sum_{G\supset C,\ |G|=|F|,\ G\ne F}
                         [G:C]P(G).
$$

Here $[G:C]$ is the ordinary incidence sign in increasing edge
order. The recursion terminates by acyclicity. More explicitly,
these are elementary cancellations of unit entries in the cochain
complex. Quotient by each paired lower basis cochain and its
coboundary, an acyclic two-term summand after the corresponding
basis change. For pairs in a fixed dimension the other upper terms
occur in a triangular dependency order by acyclicity. The remaining
critical coboundaries are obtained by projecting the original
coboundaries on critical generators. Equivalently the same recursion
is substitution in all the triangular relations just displayed.

The only critical cardinalities are 13 and 14, with 1,518 and 525
generators. The projected coboundary rows have 381 unit pivots and
all other rows reduce to zero. The 11,626 maximal matchings of
cardinality 14 add exactly 140 unit pivots and leave a quotient free
of rank four. All rank steps use exact integers. The script requires
around a gigabyte of memory for the cached projections. This is a
cross-check of the geometric construction and is unnecessary for
its use.
