# The same 228 minimal graphs in every odd first degree

**[PROVED, computer-assisted for the small inputs]** Fix $k\ge2$.
Consider the joint property
$$
     \nu(G)=2k+1,\qquad
     \operatorname{Tors}\widetilde H_k(M(G);\mathbb Z)\ne0 .
     \tag{1}
$$
We allow parallel edges. Ordinary matching complexes ignore loops.
A minimal graph has no isolates or loops.

**Theorem.** There are exactly 228 subgraph-minimal graphs satisfying
(1), all simple. They are also exactly the minor-minimal graphs,
whether or not parallel copies are retained under contraction.

1. Take $J\sqcup (k-1)P_4$, where $J$ is $K_{3,3}$ with one extra
   vertex joined to two vertices on each shore.
2. Take $T\sqcup(k-2)P_4$ for each of the 227 ten-vertex graphs
   $T$ listed with **type `ten`** in the
   [table](../../experiments/certificates/second-cores.tsv).

The second list **includes** the three rows marked `minimal=0`.
Minimality here keeps the matching number in (1). In the
[degree-two theorem](second-cores.md) the matching number was
unrestricted. At $k=1$ only $J$ is needed. This is a criterion
for subgraph-closed or minor-closed families to avoid (1).
Containment alone does not imply (1) for an individual graph,
even at the specified matching number. For example $K_{11}$ has
matching number five and $H_2(M(K_{11}))=0$ by the
[large-graph formula](second-cores.md#1-reductions-and-an-exact-large-graph-formula).

## Proof

All the listed graphs have (1). The small cases have exactly
one cyclic factor of order three, and disjoint union with a
four-vertex path suspends their matching complexes up to homotopy,
since $M(P_4)$ is the union of an interval and a separate point.
In particular each displayed graph has just one order-three factor
in the degree of (1).

Fix a maximum matching $F$ in a graph with (1). By
[geometric detection](odd-splitting.md#4-a-geometric-test-for-torsion)
there is a matching $W$ of $w$ non-$F$ edges such that, ignoring
isolates, $R=G-V(W)$ is the disjoint union of squares and a
connected graph $D$ on seven or ten vertices having first allowed
torsion. Here a square can have parallel copies and diagonals.
The surviving members of $F$ form a maximum matching in $R$.
Each $e\in W$ meets two distinct members of $F$ and no two members
of $W$ meet the same group. With its two incident members of $F$
it forms a $P_4$. These paths are mutually disjoint. The two
remaining endpoints of each path are unmatched in $R$. Thus none
of these endpoints can be in a square, and at most one among
**all** the endpoints can belong to $D$. That can occur only
in the seven-vertex case. In each square choose a spanning $P_4$.

If $D$ has ten vertices it contains one of the listed graphs $T$.
To see this first suppose its simplification still has torsion
in degree two. It has a perfect matching, so we may delete edges
while preserving both conditions until we reach one of the
227 stopping graphs of [the finite calculation](second-cores.md#2-lists-obtained-by-deletion).
If only parallel copies supplied the torsion, the duplication
formula there gives an edge $ab$ such that deleting $a,b$
leaves seven nonisolated vertices supporting $J$ and one isolate
$x$. Originally $x$ met $a$ or $b$. Thus even the simplification
contains $J\sqcup P_3$, implying positive second torsion by
[the ten-vertex inclusion argument](second-cores.md#3-survival-on-adding-further-edges-in-order-ten).
Again it has a perfect matching and contains a $T$. This gives
the second family.

If $D$ has seven vertices it contains $J$ by the
[first homology theorem](first-torsion.md). If all the paths avoid
$D$, this gives the first family. Otherwise exactly one path shares
a single endpoint $z$ with $J$. Their union on ten vertices has
a perfect matching. Indeed $J-z$ has a perfect matching for
**every** vertex $z$. When the apex is removed use $K_{3,3}$.
When a shore vertex is removed, match the apex to the opposite
shore and use the remaining $K_{2,2}$. Match the four path vertices
in pairs. Omitting the path edge incident to $z$ exhibits
$J\sqcup P_3$ as a subgraph. Thus the same ten-vertex inclusion
argument supplies a $T$ in this union, giving the second family.
In all cases the number of additional paths follows from the
matching number, since $R$ has matching number $2k+1-2w$.

For minimality, a subgraph retaining (1) must preserve the matching
number on each separate component. In a four-vertex path this
forces both outer edges, and the middle edge must also remain,
since without it an isolated edge component makes the whole
matching complex a cone. In $J$ the first torsion criterion
requires the whole graph. In $T$ a proper positive subgraph with
a perfect matching would, by the ten-vertex inclusion argument,
give a positive one-edge deletion retaining a perfect matching.
This contradicts the stopping rule. Thus each listed graph is
subgraph-minimal. Any contraction or vertex deletion in the second
family leaves too few vertices for (1). In the first family it
leaves at most $4k+2$ vertices and no connected component with
ten vertices. It cannot contain either listed type, even allowing
new parallel copies. This proves the minor assertion. $\square$

## Two consequences

* At every $k\ge1$, first allowed odd torsion forces a subdivision
  of $K_{3,3}$ with at most four additional vertices. The same
  exceptional graph $E$ from [the second-degree theorem](second-cores.md)
  shows sharpness for every $k\ge2$, by adjoining $k-2$ paths.
  Thus a planar graph has free integral homology in its first
  allowed degree for **every** matching number. In that degree
  the [geometric splitting](odd-splitting.md) needs no Moore spaces
  at matching numbers at least four.
* For an arbitrary $G$ in (1), its simplification also has (1).
  Apply the small-graph-and-squares projection to the very same
  edges and residual pieces after simplification, retaining the
  members of $F$ as representatives. The edges of $W$ join
  distinct groups, so they survive as distinct non-$F$ edges.
  Simplifying $D$ preserves the required torsion as shown above.
  Conversely, merging parallel edges is a simplicial retraction
  with a section. Thus parallel copies may increase multiplicities,
  but they cannot introduce a new first allowed torsion case.
