# Two visible ten-spheres in a grid of thirty vertices

**[PROVED]** A hand proof of the counterexample and simultaneous
sphere summands for every length. **[PROVED, computer-assisted]**
A separate small calculation of the entire homotopy type through ten.
**[FORMALIZED]** The integral cochain obstruction and the finite
deletion derivations specified [below](#what-lean-proves).

Take all matchings of $G_n=P_3\square P_n$ with the open Cartesian
boundary. Write $M_n$ for their complex. A matching of $k$ edges has
dimension $k-1$. We prove, without using the [classification](../../paper),
that $M_{10}$ has two ten-spheres as wedge summands. This alone
disproves [Chauhan, Sharma and Shukla, Conjecture 4.1](https://arxiv.org/pdf/2609.27366v1#page=22).
The negative answer at ten was already public in
[SCOPE, 18 October 2026](https://github.com/SCOPE-Science/SCOPE2026/blob/213b68b61c092f4355816dd0f2f5120641e70332/2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/RESULT.md#L3-L13).
See the [priority audit](../../docs/three-row-audit) and
[replay over the integers](../reviews/three-row-ade4516/integer-replay.md).

[Zixuan He, Theorem 1 and (1)](https://worldresearchstate.com/research/papers/WRS-P005521/v/1/paper.pdf#page=2)
already uses the same signed local cycle and an extremal face of a join
to produce a split integral class at every width divisible by twelve.
See [exact overlap and checks](../../docs/three-row-audit/wrs). We do not
claim the first integral counterexamples or the perimeter construction.
[Remark 2.3 and Figure 2](../../paper/witness.tex) give a different
marking of He's layout compatible with both ten-column pieces.

## The sphere on an eight-cycle

Number the consecutive edges of a simple eight-cycle $0,\ldots,7$.
In its matching complex take the eight triangles

$$
\{i,i+2,i+5\}\qquad(i\bmod 8)
$$

and the four triangles $024,046,135,157$, where a digit denotes one
edge. Take all subfaces. These triples consist of disjoint edges.

This subcomplex is a triangulated $S^2$. Write $E_j=2j$ and
$O_j=2j+5$ modulo eight, with $j$ taken modulo four. The first
eight triangles are precisely

$$
 E_jE_{j+1}O_j,\qquad O_jO_{j+1}E_{j+1}.
$$

They are the side band of a square antiprism. The remaining four
triangles fill the even and odd squares along their diagonals $04$
and $15$. The whole matching complex has tetrahedra. Only the indicated
triangles and their faces enter the sphere. Mark the triangle $025$.
On a three-vertex path the two edges give an $S^0$. Mark the second
edge in the listed order.

## A direct certificate at ten columns

Call the top, middle and bottom rows $a,b,c$. For instance $b_3$ is
the middle vertex of column three. Take the following five pieces.
Join the last vertex back to the first on each cycle. Index the
eight edges in order, starting at zero.

| Piece | Vertices in order | Marked edges |
|---|---|---|
| Cycle | $b_3,b_2,a_2,a_1,b_1,c_1,c_2,c_3$ | $b_2b_3,\ a_1a_2,\ c_1c_2$ |
| Cycle | $b_6,b_5,b_4,c_4,c_5,c_6,c_7,b_7$ | $b_5b_6,\ b_4c_4,\ c_6c_7$ |
| Cycle | $c_9,c_{10},b_{10},a_{10},a_9,b_9,b_8,c_8$ | $c_9c_{10},\ b_{10}a_{10},\ b_8b_9$ |
| Path | $a_3,a_4,a_5$ | $a_4a_5$ |
| Path | $a_6,a_7,a_8$ | $a_7a_8$ |

The five vertex sets partition the grid. Hence choices of simplices
from different pieces are compatible, even with all unused grid edges
present. Their join is a subcomplex

$$
 V_+=S^2*S^2*S^2*S^0*S^0\cong S^{10}\subseteq M_{10}.
$$

Let $F_+$ be the union of the eleven marked edges. The eight vertices
it misses are exactly

$$
 b_1,\ a_3,\ c_3,\ c_5,\ a_6,\ b_7,\ c_8,\ a_9.
$$

No two are adjacent in the grid. Thus $F_+$ is a maximal matching
in the **whole** grid. In particular it is a ten-dimensional facet.
Its last column is completely covered and only $b_1$ is left at
the first column. Reflecting the grid across the middle row gives
$V_-,F_-$. The edge $b_4c_4$ of $F_+$ occurs in no simplex of $V_-$.
The reflected edge $b_4a_4$ of $F_-$ is absent from $V_+$.

There are two immediate consequences.

1. Orient the spheres by giving their marked simplices coefficient
   $+1$ in the indicated order. The alternating cochains dual to the
   marked simplices are cocycles, by maximality. Their evaluation on
   these fundamental cycles is the identity matrix. In particular
   $\widetilde H_{10}(M_{10};\mathbb Z)$ contains $\mathbb Z^2$ as a
   direct summand, and the same pairing works over every field.
2. Delete the two **open** facets from $M_{10}$, retaining their
   boundaries. Each boundary inclusion factors through its own
   punctured sphere. That space is contractible. Indeed a sphere
   minus a point in the open simplex retracts by radial projection
   onto the sphere minus the open simplex. The other deleted simplex
   did not meet this subcomplex in its interior. Reattaching the two
   disks therefore splits off two ten-spheres up to homotopy.

For the second assertion the remaining complex is connected. More
generally if the graph contains a matching of size at least four,
then any two incident edges are disjoint from a common edge of
that matching, since their union has just three vertices. The
one-skeleton of the matching complex is connected and the indicated
deletions preserve it.

## Many lengths at once

The use of maximal simplices to detect fundamental classes and the
use of ordered exclusions to split spheres have precedents in
[Adamaszek, Lemma 2.2 and Propositions 3.1 and 4.3](https://arxiv.org/pdf/1109.4914v2#page=3).
In the line graph of $G_n$, every edge in an induced matching consumes
three grid vertices disjoint from those of all other pairs. The usual
cross-polytope witnesses from this construction have dimension at most
$n-1$. The eight-cycles above permit a higher dimension.

Read any word in the letters $+,-,I$ from left to right. The first
two letters each use ten columns and the corresponding sphere and
face. The letter $I$ uses a single column as a vertical path with
its two-point matching complex. Within every maximal run of $I$,
choose its edges so that the uncovered vertices alternate top,
bottom, top, bottom, starting at the top.

A word using $j$ large pieces and $n-10j$ single columns gives a
sphere $V_w$ of dimension $n+j-1$ and a marked face $F_w$ of
size $n+j$. It is a facet in $M_n$. At a seam after a large
piece no vertex on its right edge is free. At a seam immediately
before a large piece only the middle vertex on the new piece can
be free. Consecutive singles have different free rows. These checks
exclude every possible additional edge.

Fix $n\ge3$ and put **all** words of length $n$ in columns, allowing
different $j$, in lexicographic order $+<-<I$. No word is a proper
prefix of another as each letter uses a positive number of columns.
For $u<v$ the face $F_u$ is contained in no simplex of $V_v$.

* At a difference $+$ versus $-$ use the private edge $b_4c_4$
  counted from the start of the first different piece.
* At a large piece versus $I$ the former marks a horizontal edge
  from its first column to its second. No such edge crosses the
  one-column piece of the later word.

Delete open marked facets in this order. When each is deleted its
sphere is still present. As at ten, the attaching map is null
in the space immediately after the deletion. All deleted facets
have dimension at least two. Reversing the deletions gives the
following **simultaneous** wedge summand of $M_n$,

$$
 \bigvee_{j=0}^{\lfloor n/10\rfloor}
 \bigvee^{\,2^j\binom{n-9j}{j}} S^{n+j-1}.
$$

There are $n-9j$ letters of which $j$ are large, each with two signs.
This proves failure for every $n\ge10$. The numbers are lower bounds.
The general classification is needed to count all spheres.

**Extra check from the [independent review](../reviews/witness-dcec81f).**
The exclusions work in both directions, so any deletion order would do.
For opposite signs this follows by reflection. At a difference between
a single column and a large piece, count consecutive single columns
starting at that location. If there are at least four, look at local
columns three and four. The single columns mark opposite verticals
there, whereas the large piece uses only the lower verticals in those
columns for $+$, or only the upper ones for $-$. If the run has
length $r=1,2,3$, another large piece must follow since at least ten
columns remain at the first difference. In that next piece the seam
after local column $10-r$ carries a marked horizontal edge. This is
visible at seams 9, 8 and 7 in the table and also after reflection.
It crosses the end of the other word's first large piece and cannot
belong to that sphere. Thus in each dimension the marked cocycles
and product cycles give a diagonal pairing with entries $\pm1$.

## An arbitrary right-hand graph

For $\ell\ge10$ join the last column of $G_\ell$ to a disjoint
finite simple graph $H$ by any subset of possible edges. Write
$T=\mathcal M(H)$. Use the words for $\ell$ ending in a large
piece. There are $2^j\binom{\ell-9j-1}{j-1}$ such words for $j\ge1$.
For each such word the entire last column is covered, so the link
of its marked face is exactly $T$. All of $V_w*T$ lies in the
matching complex of the new graph by disjointness of the two graphs.

Delete the faces containing $F_w$ in the same order. Earlier deletions
leave $V_w*T$ intact because their marked grid faces cannot occur
there. In particular the link is still $T$ at the deletion step. If
$k=\ell+j$ then restoring the deleted faces attaches a contractible
subcomplex $\Delta(F_w)*T$ along $\partial\Delta(F_w)*T$. The attaching
inclusion factors through $(V_w\setminus\mathring F_w)*T$, which is
contractible. This is a pushout along subcomplexes, so the restored
space splits, up to homotopy, as the previous space wedged with the
suspension of $\partial\Delta(F_w)*T$. For nonempty realization of
$T$ this is $\Sigma^k T$. For edgeless $H$ the simplicial join with
$\{\varnothing\}$ leaves its other factor unchanged and gives
$S^{k-1}$ after suspension. Again the one-skeleton stays connected.

This proves directly the two $\Sigma^{11}T$ summands for $\ell=10$
(two $S^{10}$ when $H$ is edgeless) and the stated lower counts for
longer strips. The general
[attachment theorem](../../paper/continuations.tex) has larger
multiplicities in general.

## A small upper calculation

To check minimality and the entire ten-column wedge without the
infinite transition argument, consider any subset $S$ of grid edges.
Use the matching complex on those edges. We construct a CW model with
one basepoint and $[z^k]U(S)$ additional cells of dimension $k-1$
for $k\ge1$ when $S$ is nonempty. Different choices can give different
models. These three rules suffice.

1. $U(\varnothing)=1$ is a formal convention for the empty matching.
2. If some edge of $S$ meets no other edge in $S$, the complex is a
   cone, so take $U(S)=0$.
3. For $i\in S$ leaving a nonempty deletion, let $N[i]$ be all grid
   edges meeting $i$, including $i$. Use

   $$U(S)=U(S\setminus\{i\})+zU(S\setminus N[i]).$$

For rule 3 the complex is a mapping cone of the inclusion from the
link to the deletion. With nonempty link, transfer this map up to
homotopy to the two CW models and use cellular approximation. This
may be an unbased map. Its mapping cone has the same homotopy type
by homotopy invariance of the homotopy pushout. The cone contains an arc joining the image of the chosen
link vertex in the deletion to the cone apex. Collapse that
contractible subcomplex. The deletion retains
its own basepoint, and exactly the other cells of the link give
new cells, shifted up by one. This works even for disconnected
models. An empty link instead adds an isolated vertex, as encoded
by the formal constant term.

For the edge numbering, choices and the check see
[the script](../../experiments/verification/check_threshold.py).
Number the vertices from zero by $3c+r$, with column $c$ and row $r$
also starting at zero. In each of the ten columns use the pairs
$(r,d)=(0,1),(0,3),(2,3),(1,1),(1,3)$ in this order to list the
edges $(3c+r,3c+r+d)$, dropping those leaving the rectangle. Edge
indices start at zero. Keep the original indices for shorter grids.

In a nonempty problem, choose the edge meeting the fewest live edges,
counting itself, breaking ties by smaller edge index. Delete its other
neighbours in decreasing order of their original live counts, breaking
ties by smaller index. At each deletion recurse on the current link.
The final deletion branch is a cone on the chosen edge. For precisely
these four live masks use a single split on the specified edge and
recurse on both sides instead.

| Live mask, hexadecimal | Edge index |
|---|---:|
| `7fffff398000` | 38 |
| `7f12ff398000` | 26 |
| `7fffffce0000` | 35 |
| `7f237fce0000` | 27 |

Every branch removes at least one edge. The exceptional choices
keep the cell counts small. They have no other role in validity.

| $n$ | $U$ at the complete strip |
|---:|---|
| 1 | $z$ |
| 2 | $2z^2$ |
| 3 | $5z^3$ |
| 4 | $9z^4$ |
| 5 | $16z^5$ |
| 6 | $31z^6$ |
| 7 | $55z^7$ |
| 8 | $94z^8$ |
| 9 | $163z^9$ |
| 10 | $273z^{10}+2z^{11}$ |

Through nine, the one non-basepoint cell dimension gives exactly
the predicted wedge, including two points at length one. At length
ten, the two ten-cells are the only possible sources of the top
homology of this model. The pairing already gives rank at least
two. Thus the integral cellular differential from the two ten-cells
is zero. Their attaching maps into the wedge of 273 nine-spheres
are nullhomotopic by Hurewicz. This recovers the entire wedge using
a finite calculation independent of the paper's transitions.

## What Lean proves

Use the [standalone file](../../formalization/lean/StripWitness.lean)
and the [reproduction guide](../../formalization/lean/README.md).

* `ThreeStripTree.grid_spec` checks the 47 edges against all pairs
  of vertices at Manhattan distance one.
* `StripWitness.two_maximal`, `alternating_cocycles`, `pairing_matrix`
  and `independent` verify the two maximal faces, the signed cochains,
  all four products of the pairing matrix, and independence modulo
  coboundaries on all legal 11-edge lists. Ordered simplices are lists
  of edge indices. The boundary sign convention deletes successive
  entries with coefficients $+1,-1,+1,\ldots$. Pairing the product of
  the five signed chains uses linearity and the join rule. The proof
  quantifies even over primitives with no alternation requirement.
* `ThreeStripTree.length_1` through `length_10` are generated proofs of
  the entries of the table in the inductive judgement `Cells`. Each
  step checks a cone or split predicate on an explicit live set.
  The rule premises require all masks to use only bits 0 through 46.
  `Cells.valid_mask` proves this bound for every derivation.
  The generator emits 656 splits and 417 cones in total, sharing
  subproblems, and the ten-column run alone visits 147 grouped inputs
  including the empty one. The fixed target statements are checked
  by Lean against the derivations.

The geometric realizations, the topological interpretation of the
cell derivations, Hurewicz and the passage to the full homotopy type
are ordinary mathematical arguments in this note. The formal proofs
do not cover these steps or the general classification.
