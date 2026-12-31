# A path and square certificate for odd matching number

**[PROVED, internal review]** This is a graph-only criterion for the
last question in [Haxell, Narins and Szabó, §5](https://arxiv.org/pdf/1401.0169v3#page=24).
The graph test below for nonvanishing of integral homology is
computer-free. So is the topological interpretation for all bipartite
graphs, and for matching number other than three. For general graphs
of matching number three we use the [finite fundamental group theorem](first-homotopy.md).

Let $G$ be a finite loopless multigraph of matching number $2k+1$.
Fix **any** maximum matching $F$. A square below means a graph on
four vertices containing a $C_4$. Diagonals and parallel copies are
allowed. All indicated paths are subgraphs, with no induced condition.
$P_j$ denotes a path on $j$ vertices. Discard isolated vertices when
examining a remainder.

**Theorem.** The following are equivalent.

1. $\operatorname{conn} M(G)=k-1$.
2. $\widetilde H_k(M(G);\mathbb Z)\ne0$.
3. $\widetilde H_k(M(G);\mathbb F_3)\ne0$.
4. There is a matching $W\subseteq E(G)\setminus F$, of size
   $w\le k$, with the following property. Put $p=k+1-w$ and
   $R=G-V(W)$. At least one of the following tests succeeds.

   * **An edge and squares.** There is an edge $a$ of $R$ meeting
     a different edge of $R$, and $R-V(a)$ is the disjoint union
     of $p-1$ squares, up to isolated vertices.
   * **A small graph and squares.** $R$ is the disjoint union of
     $p-b$ squares and one connected graph $D$ from the table, with $p\ge b$.
     Paths in the same entry are vertex-disjoint.

| $b$ | Order of $D$ | Required subgraph of $D$ |
|---:|---:|---|
| 2 | 6 or 7 | $P_6$ |
| 2 | 7 | $P_3\sqcup P_4$ |
| 3 | 10 | $P_6\sqcup P_4$ |

No accounting for edge weights, signed cancellations or homology
ranks is needed to **apply** this test.

## Proof

We use the [local presentation](odd-presentation.md) and the
[split injection](odd-structure.md). Write $H$ in size grading, so
the group in question is in size $k+1$. A matching of size $m$
gives vanishing below size $\lceil m/2\rceil$ by the star-cluster
argument. In particular the first possible size in $R$ is at least
$p$, as $W$ can meet at most $2w$ members of $F$.

**Projection to a remainder.** There is a surjection
$$
 \widetilde H_k(M(G))\longrightarrow\widetilde H_{p-1}(M(R)).
$$
This holds with arbitrary coefficients. Use the relative complex
for $F$ upstairs and for the surviving members of $F$ downstairs.
An oriented first-size generator containing $W$ lists $W$ first,
in some fixed order, and maps to the remaining ordered list.
Those missing $W$ map to zero. The lists obtained in this way
are exactly all the relative generators in size $p$. This follows
from the criterion of meeting every group, since $W$ contains no
edge of $F$. Boundaries commute up to the constant sign $(-1)^w$,
as terms dropping a member of $W$ disappear. Neither side has
any generators in the preceding relative size.

**Sufficiency.** In the first test, use $a$ and opposite edges of
each remaining square as groups. They form a matching of size
$2p-1$, enough for the size-$p$ presentation even if a larger
matching exists. The ordinary components formed by the other
opposite edges cover $R-V(a)$. Any edge meeting $a$ other than
$a$ itself is compatible with one choice of ordinary representatives.
Indeed it uses at most one site of the remaining squares and
some opposite edge avoids that site. Thus the integral anchor
label is nonzero. When $p=1$, the edge $a$ is just an isolated
point of a disconnected matching complex.

In the second test each square has nonzero reduced degree-zero
homology, even modulo three. In $D$ use alternate edges along
the indicated paths for the base matching and the other edges
for a relative generator. On $P_6$ the base uses three edges,
on $P_4$ two and on $P_3$ one. This uses $2b-1$ base edges and
$b$ other edges, each of the latter meeting a base group which
it alone meets. The sign rule of [the terminal calculation](odd-structure.md#5-the-finite-terminal-cases)
gives nonvanishing modulo three for the simple graph. Merging
parallel copies is a simplicial retraction with a section, so
nonvanishing persists. The join formula over $\mathbb F_3$ gives
nonvanishing in size $p$. Projection now gives assertion 3
upstairs.

**Necessity.** Start with nonzero integral homology in size
$k+1$. We build $W$ successively, keeping nonvanishing in size
$p$ in the current $R$. At each step the surviving set $F'$
has at least $2p-1$ edges. Nonvanishing implies
$\nu(R)\in\{2p-1,2p\}$.

If $\nu(R)=2p$, use [the even graph theorem](line-graph-equality.md#3-the-graph-theorem)
on $R$. Obtain $p$ disjoint paths and squares covering all edges.
At most one of the selected path middles belongs to $F'$.
In fact each such middle costs one unit of the available capacity
$2p$ in the counting proof of that theorem. Put every other path
middle in $W$ and decrease $p$ by their number. After removal, all
unaccounted edges met a deleted middle or still touch the interior
of the one remaining path. If that path exists, take its middle
as $a$ and the first test succeeds. If only squares remain, $W$
is nonempty, since the original matching number was odd. The
current $p$ can even be zero at this intermediate step. Restore
one edge $e$ of $W$ and its two endpoints, raising $p$ by one.
It meets some original group meeting no other member of $W$
before restoration. Indeed the old $w$ edges met at least $2w-1$
distinct groups, so at most one contact out of $2w$ was missing
or repeated. That group supplies an edge different from $e$
and meeting it in the restored graph. Use $a=e$. This yields
the first test.

If $\nu(R)=2p-1$, $F'$ is maximum. The join formula and the
matching-size lower bound show that exactly one edge-containing
component has odd matching number, and that every component has
nonzero homology in its own first possible size. In each even
component choose the path and square description containing
its prescribed portion of $F'$. Move all its path middles, none
in $F'$, to $W$. This leaves only squares in that component
apart from isolates. Leave these squares aside while processing the
odd component. Their first-size groups are nonzero and free,
so subsequent odd-component tests work unchanged after including
the squares.

For a connected odd component with matching number one, nonvanishing
means at least two edges. Either can be the edge in the first test.
For matching number at least three apply [the reduction theorem](odd-structure.md)
in the component.

* A nonzero anchor lets us take the anchor group as $a$. Move all
  ordinary path middles to $W$. A compatible attachment survives,
  since it avoids those middles, so the first test applies.
* A nonzero deletion coordinate lets us add that one non-base
  edge to $W$ and continue with the smaller graph. It reduces
  the tested size by one.
* In the exceptional orders take a relative generator with nonzero
  class. If it uses a parallel copy of a base group as the
  exceptional edge, use this group as an anchor. The other ordinary components must cover off that
  group, since a conflict would kill the class. This is an anchor.
  Otherwise the generator and the base groups form the indicated
  paths. In a triple the two arms use opposite ends of the central
  group, giving $P_6$. An ordinary pair gives $P_4$, and a singleton
  reaching an external site gives $P_3$. This is exactly the table,
  possibly with one extra site outside a six-vertex path.

The process terminates since each recursive deletion removes vertices.
All selected edges are disjoint and outside the original $F$. In the
final test $p\ge1$ so $w\le k$. This proves necessity.

Finally, 3 implies 2 by universal coefficients and the vanishing
below size $k+1$. For $k\ge2$ Hurewicz gives the equivalence of
1 and 2. For $k=1$ use the fundamental group result or the direct
[bipartite argument](odd-presentation.md#the-bipartite-case-k1-without-a-finite-check).
For $k=0$ the complex is discrete. $\square$

The nonvanishing test over $\mathbb F_3$ does not itself bound the
integer exponent. The split injection and the separate small integer
computations give that stronger statement in [the structure proof](odd-structure.md#6-the-resulting-decision-rule-and-exponent).
