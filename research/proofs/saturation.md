# Maximal matchings in boxes with open and periodic sides

**[PROVED, internal review]** Let $G$ be a finite Cartesian product of paths and cycles, with $N$ vertices.
Drop factors of size one. Let $s(G)$ be the minimum size of a maximal matching.

**Theorem.** If at least two factors remain, or one is a cycle, then
$s(G)\ge\lceil N/3\rceil$. For a single path the answer is
$\lceil(N-1)/3\rceil$, also valid for one vertex. For products of paths with
at least two nontrivial factors, equality in the lower bound holds if
$3\mid N$.

In particular the $\lceil N/3\rceil-1$ skeleton of the matching complex
is pure in the first case. Purity alone gives no connectivity assertion.

## Averages over faces

Fix a maximal matching $F$ and write $U$ for the independent set of
unmatched vertices. Treat $P_2$ as regular of degree one and each cycle
as regular of degree two. Call the longer paths open. Take faces $A$
by fixing any subset of the open coordinates at either end. Let
$D_A$ be the sum of the regular degrees plus twice the number of free
open coordinates. Write $B\prec A$ for one further such restriction. Put

$$
 u_A=|U\cap A|,\qquad f_A=|\{e\in F:e\cap A\ne\varnothing\}|,\qquad
 \Delta_A=u_A-f_A.
$$

Counting incidences within $A$ from unmatched to matched vertices gives

$$
 D_A u_A-\sum_{B\prec A}u_B
 \ \le\ D_A f_A-\sum_{B\prec A} f_B,\qquad
 D_A\Delta_A\le \sum_{B\prec A}\Delta_B. \tag{1}
$$

Indeed the left side counts all neighbours of unmatched vertices in $A$.
A matching edge with just one end in $A$ contributes at most the degree of
that end in $A$. For an internal matching edge in direction $i$, each
available step in another coordinate produces two adjacent translates of
the ends, at most one of which is unmatched. Along $i$ there are at most
two outward incidences, losing one for each end at a path boundary.
For a cycle of length three count the two incidences even if they hit the
same vertex. In direction $P_2$ there are none. This proves (1).

If a regular coordinate is present, induction gives $\Delta_A\le 0$.
Otherwise the starting faces are points, so $\Delta_A\le1$. Since
$\Delta_G=N-3|F|$, it remains to exclude $\Delta_G=1$ when there are at
least two open coordinates.

## Excluding equality

Suppose $\Delta_G=1$. Equality propagates down (1) to every face and
each individual edge estimate is tight. All corners are unmatched. In
any face the following rules hold.

1. Both available collinear extensions of a matching edge are unmatched.
   Each available parallel translate by one perpendicular step contains
   exactly one unmatched vertex.
2. A vertex matched out of the face has only unmatched neighbours in it.

In a two-dimensional face all internal matching edges are parallel.
Indeed, from a horizontal matching edge take a parallel translate in
the next row. Its matched vertex has a matched neighbour in the old row.
It cannot be matched out of the face by rule 2, nor vertically by rule 1
and disjointness. Thus the new row contains another horizontal matching
edge sharing exactly one column with the first. Continuing up and down
gives a horizontal pair in each row $y$, with left endpoints $a(y)$
differing by one between successive rows. Their union is connected.
A vertical matching edge would similarly give a disjoint connected set
meeting both extreme columns. This is impossible, since $x-a(y)$ changes
by at most one on a grid step and goes from nonpositive to nonnegative
on any left-to-right path.

Use coordinates starting at zero. At least one neighbour $e_i$ of the
origin is matched to $2e_i$. Indeed if $e_j$ is matched to $e_j+e_i$
with $j\ne i$, then $e_i$ must be matched, cannot use the same endpoint,
and cannot be matched out of the $ij$ face by rule 2. Fix such an $i$.
Every $ij$ face through the origin thus has only $i$-directed internal
matching edges. On the $i$ axis every matched vertex belongs to an
$i$-directed pair, and both ends are unmatched. Rule 1 and independence
force alternating single unmatched vertices and matched pairs, so its
length is $1\bmod3$.

Consider the parallel line one step along $j\ne i$ from that axis.
No vertex $X$ of this line can be matched out of the $ij$ face. Otherwise
write $H=X+e_k$ for its mate, $k\notin\{i,j\}$. In the face with
$k$ coordinate zero all neighbours of $X$ are unmatched by rule 2.
Rule 1 in the full box now forces all neighbours of $H$ in directions
other than $k$ to be matched. In particular $Y=H-e_j$ is matched, say
to $W$. The $ik$ face prohibits a $k$ edge at $Y$. A $j$ edge is
impossible since $Y$ is at coordinate zero in direction $j$ and $H$
is taken. In every remaining direction the translate of $YW$ by $e_j$
has both ends matched, a contradiction to rule 1.

Thus this line too uses only $i$-directed pairs. Both ends are matched
since they neighbour unmatched corners. Its length must be $2\bmod3$,
a contradiction. This proves the lower bound.

For an open side divisible by three use consecutive triples in each
parallel line. Match the first two vertices of each triple on one class
of the bipartite product of the remaining factors and the last two on
the other class. The unmatched set is independent. On a single path
use the last two vertices of each triple and also pair the final two
vertices if the remainder has length two. These constructions prove the
claimed equalities. $\square$

## Equality when a cycle is present

Suppose $3\mid N$. If some cycle factor has length divisible by
three, the lower bound is attained. Give the product of the other
factors a proper three-colouring. For example add proper
three-colourings of the factors modulo three. On each copy of the
chosen cycle leave unmatched exactly the positions congruent
to the colour of that copy. Pair consecutive remaining vertices.
This is a matching with an independent unmatched set. If all cycles
are even, the same conclusion holds by the preceding bipartite
construction along any path side divisible by three, or by the
cycle construction.

**Equality criterion.** For any product of paths and cycles with
$3\mid N$,
$$
 s(G)=N/3\quad\Longleftrightarrow\quad
 \text{all cycles are even, or some cycle length is divisible by three}.
$$
The construction proves sufficiency. For necessity assume a maximal
matching has size $N/3$, no cycle length is divisible by three,
and there is an odd cycle. In (1) treat every path, including
$P_2$, as open. This is allowed because its two end faces each
remove a direction at the corresponding end. An internal $P_2$
edge loses both outward steps. There is positive regular degree
in all faces, so every $\Delta_A\le0$. Since $\Delta_G=0$,
equality propagates to every face. In particular both local rules
above are in force.

Fix a corner in the path coordinates. The remaining face $T$ is
the product of all cycles. If no matching edge leaves $T$, then
$\Delta_T=0$ gives $|T|=3f_T$, impossible. Thus at some point
$x$ of $T$ a matching edge leaves it along a path coordinate $i$.
Give this path the levels $0,\ldots,\ell-1$ starting at the chosen
corner. Denote by $x_j$ the corresponding vertex at level $j$.
In what follows $y$ ranges over **all** neighbours of $x$ in the
full level zero hyperface, including other path directions.

We claim that the matching repeats in blocks of three along these
lines. Suppose at level $a$ the edge $x_a x_{a+1}$ is in the
matching and every $y_a$ is unmatched. This holds initially with
$a=0$ by rule 2 in the whole level zero hyperface. By rule 1
every $y_{a+1}$ is matched. It can only be paired with $y_{a+2}$.
Indeed the backward step is unavailable, and a step towards
$x_{a+1}$ would use an occupied vertex. A further step away in
that same direction would have the matched $x_{a+1}$ as a
collinear extension. If the proposed pair instead used a third
coordinate, translate that pair one step from the $y$ line to the
$x$ line. The resulting edge has both ends matched, since the
second is another neighbour of $x_{a+1}$ at the same level. This
again contradicts rule 1. Thus the level $a+2$ exists, and
$x_{a+2}$ is unmatched by the collinear extension rule.

If level $a+3$ exists then each $y_{a+3}$ is unmatched by the same
rule, and $x_{a+3}$ is matched by independence. Its only possible
mate is $x_{a+4}$. This proves the induction, including the fact
that $3\mid\ell$. For each $y$ lying in $T$, at the opposite
corner the last two levels of the $y$ line are paired. We can
therefore start the same proof in reverse from that line.

It follows by propagation along any walk in $T$ that the lines
over successive vertices alternate between two patterns. The
first has its initial two levels paired and its last level
unmatched. The second has its first level unmatched and its
last two levels paired. An odd closed walk is impossible. This
contradicts the odd cycle factor and proves necessity. $\square$

For a single cycle there is also a short parity argument. Consider
a face leaving the cycle and one path free, with all other path
coordinates fixed at endpoints. At each cycle position consider
the matching edges parallel to the path, ordered by their lower
endpoints. A translation to the next cycle position matches
each such edge with an edge sharing just one of its two levels.
In fact exactly one translated endpoint is matched. It has a
matched neighbour at the previous position and so cannot be
matched out of the face by rule 2 or along the cycle by rule 1
and disjointness. Reverse translation gives the inverse
correspondence. The order is preserved since distinct lower
endpoints differ by at least two and each moves by one. If the
lists were nonempty their least elements would make a closed walk
in an integer interval of length equal in steps to the cycle
length. For an odd cycle this is impossible. The corner cycle
can have no edge leaving it and must be tiled by triples.

In particular $s(P_3\square C_b)=b+1$ if $b$ is odd and $3\nmid b$,
and $b$ otherwise. For the upper bound pair the last two columns
by three edges between them, and use one vertical pair in each
of the other $b-2$ columns, alternating the exposed end. The
unmatched vertices are independent. This is an example where the
maximal matching minimum exceeds the size index controlling
[homotopical depth](periodic-depth.md).

The [independent enumeration](../../experiments/verification/check_saturation.py)
computes the minimum directly, without the incidence estimate, by
matching the first available vertex or requiring each of its
remaining neighbours to be matched later. A vertex already required
to be matched cannot be left out. This tests 139 small products and
the cylinders of height three through circumference 17. A [second search](../reviews/periodic_saturation.py)
uses only the local necessary conditions on the ambient graph and
its codimension-one faces. It tests eight larger products with two
or three cycles, including $P_3\square C_4\square C_4\square C_5$.
This is a supplementary check, independent of the propagation step.

## Further consequences and scope

One may replace the regular factors above by any finite simple
$k$-regular graphs of positive degree satisfying the following local
condition. For each edge $uv$, the bipartite graph between copies of
$N(u)\setminus\{v\}$ and $N(v)\setminus\{u\}$, using actual adjacencies,
has a matching of size at least $k-2$. Indeed, among the $2(k-1)$
incidences in that direction, at most $k$ can then reach unmatched
vertices. The other coordinates are unchanged. In directions where the
local matching is perfect this saves one more unit per internal matching
edge of that direction. In particular, for the $d$-cube, (1) improves to
$dN\le (3d-1)|F|$.

For arbitrary finite graphs $s(G)$ equals the edge domination number.
To see this take a minimum edge dominating set with fewest intersecting
pairs. If $uv$ meets another chosen edge at $u$, a private edge needing
$uv$ for domination must be incident with $v$, say $vw$. No other
chosen edge touches $v$ or $w$. Replacing $uv$ by $vw$ preserves
domination and reduces the number of intersecting pairs, a contradiction.

## Literature check

* [Klostermeyer and Yeo, *Edge Domination in Grids*, Theorem 2](https://combinatorialpress.com/article/jcmcc/Volume%20095/vol-095-paper%208.pdf#page=3)
  already prove the $\lceil mn/3\rceil$ lower bound for open rectangles
  with both sides nontrivial. Their weighted counting includes the local
  parallel-edge observation and additional work to exclude equality in
  the weaker estimate. Their theorem also treats independence of minimum
  edge dominating sets in the divisible case.
* [Miller and Yane, *A Saturation Problem in Meshes*, author version,
  Theorem 17](https://sites.miamioh.edu/millerz/files/2025/03/a-saturaion-problem-on-meshes-revision.pdf#page=20)
  give $(m^r-m^{r-1})/3$ for $P_m^{\square r}$ and the forbidden star
  $K_{1,2}$, equivalently the minimum size of a maximal matching.
  The face recurrence removes the boundary term and allows unequal side
  lengths. The journal record is [DOI 10.1142/S1793830925500569](https://doi.org/10.1142/S1793830925500569).
  This comparison uses the theorem numbering of the author version.
* [Forcade, *Smallest maximal matchings in the graph of the d-dimensional
  cube*](https://doi.org/10.1016/0095-8956%2873%2990059-2)
  already obtained the stronger cube bound above, also recalled on
  [p. 3 of Miller and Yane](https://sites.miamioh.edu/millerz/files/2025/03/a-saturaion-problem-on-meshes-revision.pdf#page=3).

A targeted search on 31 December 2026 under minimum maximal matchings,
edge domination, and star saturation in grids, meshes and cylinders found no general statement covering
the full result above. This is a limited bibliographic check, with no
claim of priority.
