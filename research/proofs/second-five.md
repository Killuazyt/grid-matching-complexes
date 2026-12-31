# A direct verification at ordinary matching number five

**[PROOF-CANDIDATE, alternative verification]** See also the shorter
[proof using the odd reduction](second-torsion.md). For every finite graph
$G$ of ordinary matching number five, all torsion in
$H_2(M(G);\mathbb Z)$ is annihilated by three. This is a
second proof independent of the general odd matching number
reduction. It uses only the first homology classification and a
finite search over ten-vertex graphs with supplementary data on
their vertices. In particular the number of vertices of $G$ is
unrestricted.

## 1. Internal and external generators

Ignore loops and isolated vertices. Each duplicate edge adds the
suspension of a matching complex, by the cone attachment described
in [first-homotopy.md](first-homotopy.md). Its contribution to
degree two has torsion annihilated by three by the same result.
If $uv$ is a leaf edge with $v$ the leaf, start with the cone on
$M(G-u)$ with apex $uv$. For each remaining edge $uw$ add the cone
on $M(G-\{u,w\})$ with apex $uw$. Each base lies in the first
cone, and the new cones meet only along their bases. Again the
degree-two assertion follows from the first homology result.
Thus we may work with simple graphs of minimum degree at least two.

Choose a maximum matching $F$. Its five edges provide five blocks
of two vertices each. The subgraph $C$ induced by the ten vertices
is called the core. Other vertices are external and form an
independent set by maximality. As in
[second-ten.md](second-ten.md), collapse the contractible union
of the closed stars of $F$. The remaining faces contain no member
of $F$ and meet all five blocks. The group in question is the
cokernel of the boundary from four-edge matchings to triples in
this relative complex. There are two types of triples.

* A triple of type $B$ is internal. On the blocks its edges form
  a path of length two and a disjoint edge.
* A triple of type $A$ uses two internal edges on four distinct
  blocks and one edge $pv$ from the remaining block to an
  external vertex $v$.

Indeed each internal edge meets two blocks and each external edge
meets only one. A four-edge matching with a surviving boundary
term therefore uses at most two external vertices.

## 2. All boundary templates

Give the core vertices the numbers $0,\ldots,9$ so that the
blocks are $2i,2i+1$. Set $\epsilon(p)=(-1)^p$. For the universal
templates use all forty edges across blocks and all twenty edges
from the core to two distinct independent vertices $10,11$.
Order all edges by their larger endpoint and then their smaller
endpoint. Generate matchings in that order. Rename a solitary
external vertex to $10$. When two external vertices occur,
discard matchings using opposite sites of a single block for the
two external edges. Such a pair together with the other four
members of $F$ would give a matching of size six.

For each ordered triple the following orientation signs simplify
the equations. Start with the product of $\epsilon(p)$ over the
occupied core vertices.

* For $B$, cyclically order the three edges so that the first
  two meet a common block. Omit the factor at the site of that
  block used by the second edge. The cyclic permutation of the
  three edges has positive sign.
* For $A$, the external edge is last. Negate the product if the
  internal edges are in decreasing order of their least blocks.

The program enumerates the $960$ triples $B$ and $480$ triples
$A$ with one named external vertex. For each possible quadruple
it applies the ordinary boundary signs $(-1)^j$ and the above
orientation signs and keeps exactly the terms meeting all blocks.
The nonempty equations have the following counts.

| External vertices | One term | Two terms | Three terms |
|---:|---:|---:|---:|
| 0 | 0 | 2400 | 320 |
| 1 | 3840 | 2400 | 0 |
| 2 | 3840 | 0 | 0 |

The program checks the types and signs of the equations.
The internal equations are $B=B'$ and $B+B'+B''=0$.
For one external vertex they are $A=0$, $B=0$, $A=A'$ or
$A=\pm B$. In the $A=A'$ case the external edge is unchanged.
Two external vertices give only $A=0$. Thus permuting the two
external vertices has no orientation effect that matters to
the reduction. Every template is used only if all its edges are
available. For an internal edge added to a triple, this needs just
one additional edge test. For a binary equation on two triples
their union is the required four-edge matching.

## 3. Eliminating an arbitrary number of external vertices

For a core point $p$ let $V_p$ be its set of external neighbours
and let $N=\{p:V_p\ne\varnothing\}$. First use only the internal
equations and the equations with a single external vertex.
For any $p\in N$ there is a copy of the same $A$ variables and
$A$-equations for each $v\in V_p$, together with identically
signed equations linking those variables to $B$. Within a copy,
collapse the $A=A'$ equations to components. A component with no
link to $B$ gives at most a free cyclic summand per copy, which can
only be removed by further zero equations. Omit all such components
when checking torsion. For a component with a link, every copy is
equal to the same signed $B$ generator. Eliminate those variables,
imposing all signed identifications among the linked $B$ generators
and a zero equation if any member was already zero. Impose also
the direct $B=0$ equations for $p$. This gives a presentation on
the internal coordinates alone, depending just on $C,N$.
On enlarging $N$, this presentation acquires only further equations.

The two-external-vertex templates now have only the following
effect. For an $A$ component at $p$ linked to $B$, collect all
points $r$ at which an additional external edge, disjoint from
one of its members and ending at a different external vertex,
forces that member to vanish. Set the corresponding $B$ coordinate
to zero if some such $r$ permits distinct choices
$v\in V_p$, $w\in V_r$. These zero equations are simultaneous
for all linked copies because each copy has already been equated
to the same signed coordinate. The program stores the pairs
$p,r$ as triggers for that coordinate. A trigger has both
$p,r\in N$ and $p\ne r$.

To obtain a finite test it suffices to enumerate subsets of the
coordinates with at least one trigger and to impose zero on the
selected coordinates. The subset refers to the direct effect
of triggers, even if some coordinates are already forced to vanish
by linear combinations of other equations. We use the following
necessary test for a subset to arise.

Define an equivalence relation on $N$ by $p\sim r$ if $p=r$ or
$V_p=V_r$ is a singleton. For distinct $p,r\in N$, two distinct
choices are possible exactly when $p\not\sim r$. If
$C-\{p,r\}$ has a perfect matching, we must have $p\sim r$,
since adding disjoint external edges would create six independent
edges. In addition, every trigger pair of an unselected coordinate
must be equivalent. Take the equivalence closure of these forced
pairs. Each selected coordinate must have a trigger pair still in
different classes. Otherwise the subset is impossible. The test
may retain subsets not realized by a graph, which only adds checks.

## 4. Integral reduction and enumeration

The [compiled verifier](../../experiments/verification/second_five.cpp)
generates the ten-vertex graphs exactly as in
[second-ten.md, §2](second-ten.md). It starts with all $1044$
seven-vertex orbit representatives, checks $15345026$ extensions
of order ten and obtains $15135731$ cores with a perfect matching,
allowing repetitions. Using any one perfect matching on a core
suffices. Indeed in a graph already admitting no matching of size
six each such matching is maximum and the external vertices are
unchanged. All sets $N$ are tried subject to the requirement that
every core point of degree one in $C$ belongs to $N$, which
follows from the minimum degree assumption. The search starts
with that required set and adds optional points in increasing order.

For each core first merge the internal equalities. For every
tested $N$ impose the identifications and zeros of §3 by signed
union and find, using zero as a distinguished index. An
identification $x=-x$ keeps the equation $2x=0$.
Repeatedly simplify the signed ternary equations.

* If one term is zero, equate the others with opposite signs.
* If two terms cancel, set the remaining term to zero.
* Three equal terms give $3x=0$. If two terms equal $x$ and
  $2x=0$ is known, set the third term to zero.
* A coordinate annihilated by both two and three vanishes.

The loop ends when no more identifications or new order-two
conditions occur. The order-three conditions are used only in
the final rule and retained in the matrix. All these operations
are equivalent substitutions over $\mathbb Z$. In particular
the surviving coordinates still represent original variables
up to sign. Merge their trigger lists. A variable absent from
every remaining equation contributes an independent free summand
and can be omitted from the optional zero tests.

If every coordinate is already killed by three, all supersets of
this $N$ can be skipped. Indeed the remaining changes to the
internal group are quotients, and the omitted unlinked $A$ copies
contribute only free groups or zero. If the presentation at $N$
is a direct sum of generators with either no relation or the
single relation $3x=0$, all optional coordinate zeros preserve
the claim at this $N$. Unless the previous pruning rule applies,
the search still proceeds to larger sets $N$.

For all other presentations, form the integer matrix consisting
of the signed ternaries still needed and any order-two and
order-three conditions. Apply the Euclidean row and column
reduction of [second-ten.md, §2](second-ten.md). Every isolated
nonzero diagonal entry must have magnitude one or three. If the
unmodified matrix has rank equal to the total number of
coordinates, including any omitted free generators, the quotient
is annihilated by three and the same pruning rule applies.
Otherwise test every nonempty subset of optional coordinates.
Setting coordinates to zero deletes their columns in a matrix
whose rows are relations. The implementation instead zeroes those
columns, adding only free factors. Whenever a resulting diagonal
entry has magnitude outside $\{1,3\}$, the test of §3 must
demonstrate that the subset is impossible. Integer coefficient
limits and all table capacities are checked during the computation.

The completed computation has the following counts.

| Check | Count |
|---|---:|
| Sets $N$ tested across the core list | 1840565839 |
| Cases passing beyond direct annihilation by three | 1055267588 |
| Matrices requiring Euclidean reduction | 37313763 |
| Additional nonempty zero subsets tested | 31451737 |
| Subsets rejected by the necessary equivalence test after a bad entry | 1269812 |
| Unresolved bad entries | 0 |

At most twelve optional coordinates occur in any matrix in this
run. The preceding coverage and reduction arguments prove the
assertion. $\square$

## 5. Reproduction

The [driver](../../experiments/verification/check_second_five.py)
uses the graph input helper of the ten-vertex check. From the
repository root run the following.

~~~sh
make tmp/second/five
python3 experiments/verification/check_second_five.py tmp/second/five
~~~

The compiled portion took about 194 seconds with peak resident
size below 21 MiB on the review machine. It reads no precomputed
relations or answers.
