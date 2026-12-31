# Logarithmic Moore realizations and the growth of the planar annihilator

**[PROVED, internal review]** All logarithms below are base two.
For a nontrivial finite abelian group $A=\bigoplus_j\mathbb Z/q_j$
use $q_j\ge2$ and put $M(A,d)=\bigvee_j(S^d\cup_{q_j}e^{d+1})$.
Here $d\ge1$ is a homology degree. We always say *capacity* when
referring to the degree constraint on an edge set.

**Theorem 1.** There is a simple planar bipartite graph $G$ of
maximum degree three or less on at most $2^{41}\log |A|$ vertices
and a degree $d_0\le2^{39}\log |A|$ with
$$
        M(G)\simeq M(A,d_0)\vee W.                                \tag{1}
$$
One can use a plane drawing in a strip of constant width and
length $O(\log |A|)$ on a square grid, allowing subdivisions in
the drawing. The construction of the **graph** in (1) is separate
from those drawing subdivisions. The latter have no role in the
homotopy calculation for (1).

Every $d\ge d_0$ can be prescribed by adding $d-d_0$ disjoint
three-vertex paths. Alternatively, the number of copies of
$M(A,d)$ can be made at least
$2^{\lfloor(d-d_0)/2\rfloor}$ with the same number of added
vertices. Replace pairs of the paths by disjoint hexagons, since
$M(C_6)\simeq S^1\vee S^1$. Indeed this complex has two filled
triangles on the alternating edges and three more edges between
the triangles. Contract the triangles separately. Joining with a
wedge of two circles gives two copies of the double suspension.

**Theorem 2.** Write $b_i^{\rm pl}$ for the least positive common
annihilator of torsion in degree $i$ for all planar multigraphs
and all capacities, as in the [upper bound](annihilator-upper.md).
Then
$$
             \log\log b_i^{\rm pl}=\Theta(i)\qquad(i\to\infty).
                                                                    \tag{2}
$$
The same order of growth holds for the much smaller class of
simple planar bipartite graphs of maximum degree at most three
with ordinary matchings, even with an absolute bound on pathwidth
large enough for the construction. For the unrestricted integer
$b_i$ of [Ai, Ramos and Shi](https://arxiv.org/pdf/2611.27657v2#page=25)
this gives the lower bound $\log\log b_i=\Omega(i)$.

## 1. The layered input

We use [Jin, Xiao, Li and Lei, Lemma 4.1, pp. 8–9](https://arxiv.org/pdf/2612.38458v1#page=8)
(23 December 2026). Their flag model of $M(\mathbb Z/q,1)$ has
$1+\lfloor\log q\rfloor$ ordered layers of at most 46 vertices,
and edges only inside or between successive layers. The input
needed here is that intermediate construction, prior to their
compression. It uses two loops per binary digit, one carrying
the initial generator and one updated by doubling the preceding
prefix and adding the bit. The bounding relations are local in
the layers and the final prefix is killed. See also
[Newman, §3](https://arxiv.org/pdf/1707.09271#page=5) for the
doubling telescope.

Use these complexes in succession for the factors of $A$. Add one
edge joining the last layer of each to the first of the next.
The result is flag since no new triangle crosses one of these
bridges. Collapsing the bridge edges exhibits the homotopy type
of a wedge. More explicitly, each bridge identifies two chosen
points after collapse, and a change of a gluing point in a
connected complex is a homotopy pushout along homotopic point
maps. Thus the resulting complex $K$ realizes $M(A,1)$.
The total number of layers is
$$
         t=\sum_j(1+\lfloor\log q_j\rfloor)\le 2\log |A|.
$$

## 2. Reducing the number of edges in the independence graph

Use the complement $H_0$ of the 1-skeleton of $K$.
Then $I(H_0)=K$ by flagness. Every pair of layers at distance at
least two supports a complete bipartite subgraph. Keeping all of
these edges would give a quadratic cost even before planarization.

Label the layers $L_0,\ldots,L_{t-1}$. For $i=0,\ldots,t-3$
in order take
$$
  P_i=L_i\cup\{q'_{i-1}\},\qquad Q_i=\bigcup_{j\ge i+2}L_j ,
$$
omitting the extra vertex at $i=0$. Replace all edges between
$P_i,Q_i$ by three new vertices $p'_i,r'_i,q'_i$ in a path.
Join $p'_i$ to all of $P_i$ and $q'_i$ to all of $Q_i$.
Each step is legal. The edges from $L_i$ to those later layers
are intact, and $q'_{i-1}$ has all the required neighbours by
its construction. Each step suspends the independence complex
once by the [two-star proof](universality.md#4-three-elementary-suspension-operations).

Assign the three new vertices to layer $i$. In the end $q'_i$
keeps its old-layer neighbours only in $L_{i+2}$. Any others
have passed to $q'_{i+1}$. Consequently the new graph has at most
$h=49$ vertices per layer and its edges span at most two layers
in index difference. With $B=3h^2$ its numbers of vertices and
edges are at most $ht,Bt$. In particular the quadratic size has
disappeared at a cost of fewer than $t$ suspensions.

## 3. Planarizing at linear cost

Draw layer $i$ with rational points of abscissa strictly between
$i$ and $i+1$ and height between zero and one. Use straight edges,
no three points collinear in an interacting group, and no triple
crossings. An edge spans at most two layer steps. The four
endpoints of any crossing belong to a window of at most five
consecutive layers. General position gives at most one crossing
per four vertices. With
$$
        C=\binom{5h}{4}=146475945
$$
there are at most $Ct$ crossings.

If an edge has $a$ crossings, replace it by a path of $3a+1$ edges,
using $a$ successive length-four replacements. Put two private
subdivision vertices immediately around each crossing, and
distribute the remaining vertices along the edge. This isolates
the crossings, using at most $2Ct$ suspensions and $6Ct$ new
vertices and edges. Replace the two crossing edges at each
crossing by the centre and four neighbours from
[the planarization proof](universality.md#4-three-elementary-suspension-operations).
Each step adds five vertices, increases the edge count by ten,
and suspends once. Split high degrees into consecutive groups in
the plane. The number of splittings is at most the current degree
sum, hence at most $Lt$ with $L=2(B+16C)$. Each adds three vertices
and three edges, and costs one suspension. The resulting plane
subcubic graph $H$ therefore satisfies
$$
  n=|V(H)|\le(h+11C+3L)t,\qquad
  m=|E(H)|\le(B+16C+3L)t .
$$
Its independence complex is $\Sigma^\ell K$ up to homotopy with
$\ell\le (1+3C+L)t$.

Apply the [pentagon transfer](universality.md#2-replacing-the-vertices-of-a-graph)
and then replace every graph edge by a path of length four.
This last operation makes the graph bipartite. The number of
vertices and the degree of the desired Moore summand are
$$
   |V(G)|=38n+11m,\qquad
   d_0=1+\ell+12n+4m .
$$
Indeed the pentagon graph has $8n+2m$ vertices and $10n+3m$ edges.
The two suspension counts after $\ell$ are $2n+m$ and $10n+3m$.
The displayed bounds give $|V(G)|\le776031755387t$ and
$d_0\le258823730111t$, proving (1). These constants are coarse.

### Uniformity of the plane drawings

Here is why the drawing can be made with a fixed scale and width,
independent of $t$. Reserve $h$ rational positions in each unit
vertical slab and repeat the positions horizontally with period
ten in the slab index. The finitely many windows of five slabs
can simultaneously be put in the general position required above.
Indeed each window uses distinct slots in the period. The finitely
many prohibited incidences of triples of points or concurrent
crossings of three lines through disjoint pairs exclude proper
algebraic subsets. Rational choices exist off their union.

There are only finitely many straight segment types up to this
translation. All crossings along a segment and the separations
from unrelated vertices and segments are determined in a bounded
neighbourhood. Thus one can choose uniform small disjoint discs
at vertices and crossings, and disjoint thin corridors for the
remaining segments. The operations above, including vertex
splitting and replacement by pentagons, need only finitely many
local plane templates. They can be made polygonal and rational
inside these neighbourhoods. At final vertices of degree at most
three begin along distinct cardinal directions in the cyclic
order specified by the drawing. On a sufficiently fine common
mesh the remaining arcs can be followed in their disjoint corridors
by lattice paths. For example follow the edges of the small grid
cells met by each arc, then remove loops. Reserve a short straight
initial piece at each end in doing so. Only finitely many templates
occur, so a single mesh works for all $t$. Scaling gives the
asserted constant-width square-grid drawing with internal vertices
of the drawing paths allowed. A bounded number of vertices per
slab with bounded edge span also gives bounded pathwidth by sliding
a window of slabs.

## 4. The growth rate and near-optimality

For an integer $i$ put $Q=\lfloor 2^{i/2^{39}}\rfloor$. Every
integer $2\le q\le Q$ divides $b_i^{\rm pl}$ by (1) with degree
padding. The same is true for the least annihilator restricted
to the smaller graph class in Theorem 2. Their common divisor
$\operatorname{lcm}(1,\ldots,Q)$ is at least $2^{Q-1}/Q$.
Indeed every binomial coefficient in row $Q-1$ divides that lcm.
For a prime $p$, the factorial valuation formula gives at most
one per power $p^a\le Q-1$ in the valuation of any such coefficient.
The largest entry is at least the row average. This proves the
lower bound in (2). The [planar upper bound](annihilator-upper.md)
proves the reverse estimate.

**Corollary.** For a set of primes $p$ of relative density one, the
least degree in which planar matching homology has an element of
order $p$ is $\Theta(\log p)$. This holds both for the full planar
class with arbitrary capacities and for the smaller class above.
In ordinary matching complexes on the smaller class the minimum
number of graph vertices is also $\Theta(\log p)$ for these primes.

To prove it let $R$ grow. Primes $p\le R$ occurring at a degree
$i\le(\log p)/2800$ divide the product of $b_i^{\rm pl}$ up to
$(\log R)/2800$. The number of these primes is at most the
logarithm of the product, which is $O(\sqrt R)$ by the explicit
upper bound. There are $\Omega(R/\log R)$ primes up to $R$, even
by the preceding lcm estimate since each maximal prime power
contributes at most $\log R$. The exceptional proportion tends
to zero. Theorem 1 gives the opposite bound for every prime.
Finally an ordinary matching of size $i+1$ needs $2i+2$ vertices.
$\square$

The construction in this note gives separate realizations for
different groups. The [simultaneous theorem](simultaneous.md)
places all of them up to a specified order in a single graph.
Other summands need not be Moore spaces.

## Reproduction

The [optional verifier](../../experiments/verification/check_layered.py)
reconstructs the binary flag complexes from their attaching walks,
tests the clique and width conditions and runs every bipartite
replacement before drawing, for 42 sample orders. It also checks
the integer bounds in Section 3. It does not expand the large planar
graph or check homotopy equivalences. Run
`python3 experiments/verification/check_layered.py` with Python 3.9+.
